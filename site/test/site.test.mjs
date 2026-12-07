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
  '.woff2': 'font/woff2', '.png': 'image/png', '.webp': 'image/webp',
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

test('the catalogue and commands agree with the plugin directories', async () => {
  const marketplace = await loadJSON('../../.claude-plugin/marketplace.json');
  const root = fileURLToPath(new URL('../../', import.meta.url));
  const page = await browser.newPage();
  await page.goto(origin + base + 'skills/');
  assert.equal(await page.locator('main a[href^="/engineering/skills/"]').count(), 28);
  for (const { name: plugin, source } of marketplace.plugins) {
    const skills = (await readdir(resolve(root, source, 'skills'), { withFileTypes: true }).catch(() => []))
      .filter((entry) => entry.isDirectory()).map((entry) => entry.name);
    if (plugin === 'engineering') {
      assert.equal(skills.length, 0);
      continue;
    }
    for (const skill of skills) {
      await page.goto(origin + base + `skills/${skill}/`);
      for (const command of [`/${plugin}:${skill}`, `$${plugin}:${skill}`,
        `claude plugin install ${plugin}@aideon-engineering`, `codex plugin add ${plugin}@aideon-engineering`]) {
        assert.equal(await page.getByText(command, { exact: true }).count(), 1, command);
      }
      assert.ok((await page.getByRole('link', { name: 'Skill directory' }).getAttribute('href'))
        .endsWith(`/tree/main/plugins/${plugin}/skills/${skill}`));
      for (const name of ['When to skip', 'Inputs', 'Outputs', 'Provenance']) {
        assert.equal(await page.getByRole('heading', { name, exact: true }).count(), 1);
      }
    }
  }
  await page.close();
});

test('visitors can adopt Engineering, evaluate it or find a workflow from the homepage', async () => {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto(origin + base);
  const main = page.getByRole('main');
  assert.equal(await main.locator('.delivery-example li').count(), 3);
  assert.equal(await main.getByRole('link', { name: 'Explore the approach' }).getAttribute('href'),
    base + '#from-uncertainty-to-accepted-software');
  await main.getByRole('link', { name: 'See all workflows' }).click();
  assert.equal(new URL(page.url()).pathname, base + 'workflows/');
  const routes = ['fix-a-defect', 'build-a-feature', 'shape-an-idea', 'migrate-a-system',
    'improve-an-existing-architecture', 'review-an-existing-change',
    'coordinate-multiple-agent-sessions', 'resume-interrupted-work'];
  for (const route of routes) {
    const href = base + 'workflows/' + route + '/';
    assert.equal(await main.locator(`.sl-markdown-content a[href="${href}"]`).count(), 1);
    await page.goto(origin + href);
    for (const name of ['When to use it', 'What you need', 'Workflow', 'Session boundaries',
      'Information produced', 'Completion', 'Worked example', 'Related skills']) {
      assert.equal(await main.getByRole('heading', { name, exact: true }).count(), 1, route);
    }
    await page.goBack();
  }

  const nav = page.getByRole('banner').getByRole('navigation', { name: 'Main', exact: true });
  assert.deepEqual(await nav.getByRole('link').allTextContents(),
    ['Overview', 'Workflows', 'Methodology', 'Reference', 'Evaluation', 'Get started']);
  await nav.getByRole('link', { name: 'Evaluation' }).click();
  assert.equal(new URL(page.url()).pathname, base + 'evaluation/');
  await nav.getByRole('link', { name: 'Overview' }).click();
  await main.getByRole('link', { name: 'Get started', exact: true }).click();
  assert.equal(new URL(page.url()).pathname, base + 'getting-started/');
  for (const harness of ['Claude Code', 'Codex', 'OpenCode', 'Other coding agents']) {
    assert.equal(await main.getByRole('link', { name: harness, exact: true }).count(), 1);
  }
  assert.match(await main.locator('pre').first().innerText(), /claude plugin install engineering@aideon-engineering/);
  const copy = main.getByRole('button', { name: /copy/i }).first();
  await page.context().grantPermissions(['clipboard-read', 'clipboard-write']);
  await copy.click();
  assert.match(await page.evaluate(() => navigator.clipboard.readText()),
    /claude plugin marketplace add aideon-ai\/engineering/);
  const commands = await main.locator('pre').allInnerTexts();
  assert.ok(commands.some((text) => text.includes('codex plugin add engineering-assurance@aideon-engineering')));
  assert.ok(commands.some((text) => text.includes('npx skills add aideon-ai/engineering --skill verify')));
  assert.equal(await main.getByRole('link', { name: 'setup-engineering' }).getAttribute('href'),
    base + 'skills/setup-engineering/');
  await main.getByRole('link', { name: 'Follow the defect workflow' }).click();
  assert.equal(new URL(page.url()).pathname, base + 'workflows/fix-a-defect/');
  await page.close();
});

test('site navigation is usable on desktop and by keyboard on mobile', async () => {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto(origin + base);
  const navigation = page.getByRole('navigation', { name: 'Main', exact: true });
  assert.equal(await navigation.getByRole('link', { name: 'Workflows', exact: true }).isVisible(), true);
  const brand = page.getByRole('link', { name: /Aideon AI\s*Engineering/ });
  assert.equal(await brand.getAttribute('href'), base);
  assert.ok(await brand.locator('img').evaluate(async (image) => {
    await image.decode();
    return image.naturalWidth > 0;
  }));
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
  // A page with a sidebar has one menu button, and its menu lists the sections and the section's pages.
  assert.equal(await menu.isVisible(), false);
  const docsMenu = page.locator('.sl-menu-button');
  assert.equal(await docsMenu.isVisible(), true);
  await docsMenu.click();
  const sidebar = page.locator('#starlight__sidebar');
  assert.equal(await sidebar.evaluate((element) => element.matches(':popover-open')), true);
  const sections = sidebar.getByRole('navigation', { name: 'Sections' });
  assert.equal(await sections.getByRole('link', { name: 'Get started' }).isVisible(), true);
  assert.equal(await sections.getByRole('link', { name: 'Methodology' }).getAttribute('aria-current'), 'page');
  assert.equal(await sidebar.getByRole('link', { name: 'Plan work for independent sessions' }).isVisible(), true);
  await page.setViewportSize({ width: 1000, height: 800 });
  assert.equal(await menu.isVisible(), true);
  assert.equal(await sections.isVisible(), false);
  await page.close();
});

test('the sidebar lists only the pages of the current section', async () => {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const sidebar = page.locator('#starlight__sidebar');
  await page.goto(origin + base + 'workflows/fix-a-defect/');
  assert.equal(await sidebar.getByRole('link', { name: 'Build a feature' }).isVisible(), true);
  assert.equal(await sidebar.getByRole('link', { name: 'Methodology' }).count(), 0);
  const main = page.getByRole('navigation', { name: 'Main', exact: true });
  assert.equal(await main.getByRole('link', { name: 'Workflows' }).getAttribute('aria-current'), 'location');
  await page.goto(origin + base + 'skills/tdd/');
  assert.equal(await sidebar.getByRole('link', { name: 'Skills' }).isVisible(), true);
  assert.equal(await sidebar.getByRole('link', { name: 'Fix a defect' }).count(), 0);
  await page.close();
});

test('every docs page has one menu, with the current page\'s headings in it', async () => {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const sidebar = page.locator('#starlight__sidebar');
  for (const route of ['workflows/', 'workflows/fix-a-defect/', 'evaluation/', 'getting-started/']) {
    await page.goto(origin + base + route);
    assert.equal(await sidebar.isVisible(), true, route);
    assert.equal(await page.getByRole('heading', { name: 'On this page' }).count(), 0, route);
  }
  await page.goto(origin + base + 'evaluation/');
  const heading = sidebar.getByRole('link', { name: 'Concurrent delivery' });
  assert.equal(await heading.getAttribute('href'), '#concurrent-delivery');
  assert.equal(await sidebar.getByRole('link', { name: 'Evaluation' }).getAttribute('aria-current'), 'page');
  await page.goto(origin + base + 'workflows/fix-a-defect/');
  assert.equal(await sidebar.getByRole('link', { name: 'When to use it' }).isVisible(), true);
  assert.equal(await sidebar.getByRole('link', { name: 'When to use it' }).count(), 1);
  await page.close();
});

test('page titles keep the shared type scale', async () => {
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const size = async (route) => {
    await page.goto(origin + base + route);
    return page.locator('main h1').first().evaluate((heading) => parseFloat(getComputedStyle(heading).fontSize));
  };
  // The homepage hero is larger than a page title, and both use the serif face.
  assert.ok(await size('') >= 80);
  assert.ok(await size('workflows/fix-a-defect/') <= 52);
  assert.match(await page.locator('main h1').first().evaluate((heading) => getComputedStyle(heading).fontFamily), /Newsreader/);
  await page.goto(origin + base + '404.html');
  assert.equal(await page.getByRole('heading', { name: 'On this page' }).count(), 0);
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
  for (const [route, width] of [['', 1280], ['', 320], ['getting-started/', 320], ['workflows/migrate-a-system/', 390], ['skills/design-domains/', 1280], ['templates/work/work-item/', 390], ['templates/examples/small-defect/', 1280], ['404.html', 1280]]) {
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
