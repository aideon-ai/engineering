import assert from 'node:assert/strict';
import { readFile, readdir } from 'node:fs/promises';
import { createServer } from 'node:http';
import { extname, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { after, before, test } from 'node:test';
import { chromium } from 'playwright';
import AxeBuilder from '@axe-core/playwright';

const base = '/engineering/';
const dist = fileURLToPath(new URL('../dist', import.meta.url));
const types = {
  '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript',
  '.svg': 'image/svg+xml', '.wasm': 'application/wasm', '.json': 'application/json',
  '.woff2': 'font/woff2',
};
const loadJSON = async (path) => JSON.parse(await readFile(new URL(path, import.meta.url), 'utf8'));
let server;
let browser;
let origin;

before(async () => {
  await readFile(resolve(dist, 'index.html'));
  server = createServer(async (request, response) => {
    const path = new URL(request.url, 'http://localhost').pathname;
    const target = resolve(dist, path.slice(base.length), path.endsWith('/') ? 'index.html' : '');
    if (!path.startsWith(base) || !target.startsWith(dist + sep)) {
      response.writeHead(404).end();
      return;
    }
    try {
      const content = await readFile(target);
      response.writeHead(200, { 'content-type': types[extname(target)] ?? 'application/octet-stream' });
      response.end(content);
    } catch (error) {
      response.writeHead(error.code === 'ENOENT' ? 404 : 500).end();
    }
  });
  await new Promise((done) => server.listen(0, '127.0.0.1', done));
  origin = `http://127.0.0.1:${server.address().port}`;
  browser = await chromium.launch();
});

after(async () => {
  await browser?.close();
  await new Promise((done) => server ? server.close(done) : done());
});

test('every built page is reachable under the Pages base path, with valid internal links', async () => {
  const generated = (await readdir(dist, { recursive: true })).filter((name) => name.endsWith('index.html'));
  const routes = generated.map((name) => base + name.replace(/index\.html$/, ''));
  const page = await browser.newPage();
  const links = [];
  const anchors = new Map();
  for (const route of routes) {
    assert.equal((await page.goto(origin + route)).status(), 200, route);
    assert.equal(await page.locator('html').getAttribute('lang'), 'en-AU');
    const result = await page.evaluate(() => ({
      anchors: [...document.querySelectorAll('[id]')].map((elem) => elem.id),
      urls: [...document.querySelectorAll('a[href]')].map((elem) => elem.href),
    }));
    anchors.set(route, new Set(result.anchors));
    links.push(...result.urls.map((href) => [route, href]));
  }
  for (const [source, href] of links) {
    const target = new URL(href);
    if (target.origin !== origin) continue;
    assert.ok(anchors.has(target.pathname), `${source} links to missing ${target.pathname}`);
    if (target.hash) {
      assert.ok(anchors.get(target.pathname).has(decodeURIComponent(target.hash.slice(1))), `${source} links to missing ${target.pathname}${target.hash}`);
    }
  }
  await page.close();
});

test('the catalogue and commands agree with the marketplace', async () => {
  const inventory = await loadJSON('../../skills.json');
  const marketplace = await loadJSON('../../.claude-plugin/marketplace.json');
  const available = new Set(marketplace.plugins.map(({ name }) => name));
  const page = await browser.newPage();
  await page.goto(origin + base + 'skills/');
  assert.equal(await page.locator('main a[href^="/engineering/skills/"]').count(), 28);
  for (const [plugin, { skills }] of Object.entries(inventory)) {
    const installed = available.has(plugin) ? plugin : 'engineering';
    for (const skill of skills) {
      await page.goto(origin + base + `skills/${skill}/`);
      assert.equal(await page.getByText(`/${installed}:${skill}`, { exact: true }).count(), 1);
      assert.equal(await page.getByRole('link', { name: 'Add the marketplace' }).getAttribute('href'),
        base + 'plugins/#complete-installation');
      const packaged = page.getByRole('link', { name: 'Packaged agent instructions' });
      if (installed === plugin) {
        assert.ok((await packaged.getAttribute('href')).endsWith(`/dist/plugins/${plugin}/skills/${skill}/SKILL.md`));
      } else {
        assert.equal(await packaged.count(), 0);
      }
      for (const name of ['When to skip', 'Inputs', 'Outputs', 'Provenance']) {
        assert.equal(await page.getByRole('heading', { name, exact: true }).count(), 1);
      }
    }
  }
  await page.close();
});

test('the homepage leads to installation and setup for the current package layout', async () => {
  const marketplace = await loadJSON('../../.claude-plugin/marketplace.json');
  const modular = marketplace.plugins.length > 1;
  const page = await browser.newPage();
  await page.goto(origin + base);
  assert.equal(await page.locator('.delivery-example li').count(), 3);
  assert.equal(await page.getByRole('link', { name: 'Choose a workflow', exact: true }).getAttribute('href'),
    base + 'workflows/');
  await page.getByRole('link', { name: 'Install Engineering', exact: true }).click();
  const guidance = modular ? 'use the specialist package' : 'use the complete Engineering package';
  assert.equal(await page.getByText(guidance, { exact: false }).count(), 1);
  await page.getByRole('link', { name: 'configure the repository' }).click();
  assert.equal(new URL(page.url()).pathname, base + 'getting-started/');
  assert.equal(await page.getByRole('link', { name: 'setup-engineering' }).getAttribute('href'),
    base + 'skills/setup-engineering/');
  await page.close();
});

test('the homepage menu is usable on desktop and by keyboard on mobile', async () => {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto(origin + base);
  const navigation = page.getByRole('navigation', { name: 'Main', exact: true });
  assert.equal(await navigation.getByRole('link', { name: 'Workflows', exact: true }).isVisible(), true);
  assert.ok(await page.locator('.retry-plate img').evaluate(async (image) => {
    await image.decode();
    return image.naturalWidth > 0;
  }));

  await page.setViewportSize({ width: 320, height: 800 });
  const menu = page.locator('summary').filter({ hasText: /^Menu$/ });
  assert.equal(await navigation.count(), 0);
  await menu.focus();
  await page.keyboard.press('Enter');
  const methodology = navigation.getByRole('link', { name: 'Methodology' });
  assert.equal(await methodology.isVisible(), true);
  await methodology.focus();
  await page.keyboard.press('Escape');
  assert.equal(await navigation.count(), 0);
  assert.equal(await menu.evaluate((summary) => summary === document.activeElement), true);
  await page.keyboard.press('Enter');
  await methodology.click();
  assert.equal(new URL(page.url()).pathname, base + 'methodology/');
  await page.close();
});

test('Pagefind finds skills and workflows under the Pages base path', async () => {
  const page = await browser.newPage();
  for (const [query, route] of [
    ['Diagnosing bugs', 'skills/diagnosing-bugs/'],
    ['Migrate a system', 'workflows/migrate-a-system/'],
  ]) {
    await page.goto(origin + base);
    await page.getByRole('button', { name: 'Search', exact: true }).click();
    await page.locator('input[type="text"], input[type="search"]').fill(query);
    const result = page.locator('dialog').locator(`a[href="${base + route}"]`).first();
    await result.click({ timeout: 10_000 });
    assert.equal(new URL(page.url()).pathname, base + route);
  }
  await page.close();
});

test('representative pages meet automated accessibility checks', async () => {
  const context = await browser.newContext();
  const page = await context.newPage();
  for (const [route, width] of [['', 1280], ['', 320], ['workflows/migrate-a-system/', 390], ['skills/design-domains/', 1280], ['templates/work/work-item/', 390]]) {
    await page.setViewportSize({ width, height: 900 });
    await page.emulateMedia({ colorScheme: width < 500 ? 'dark' : 'light' });
    await page.goto(origin + base + route);
    assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), route);
    // Expressive Code sets keyboard focus after measuring actual overflow.
    await page.waitForFunction(() => [...document.querySelectorAll('.expressive-code pre')].every(
      (block) => block.scrollWidth <= block.clientWidth || block.tabIndex === 0,
    ), null, { timeout: 5_000 });
    const { violations } = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa']).analyze();
    assert.deepEqual(violations.map(({ id, nodes }) => [id, nodes.map(({ target }) => target)]), [], route);
  }
  await context.close();
});
