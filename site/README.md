# Documentation site

The site uses Astro Starlight and publishes under `/engineering/` on GitHub Pages. The marketplace manifest in the checked-out revision determines the installation commands. The catalogue uses the canonical skill map and separate human-facing descriptions.

## Build and test

From this directory, use Node.js 26.14.0 and Python 3.10 or later.

```sh
npm ci
npx playwright install chromium
npm run build
npm test
```

Edit `content/` for site-specific pages and `skill-guidance.tsv` for catalogue guidance. Edit shared methodology, templates and guides in the canonical Engineering source. The build writes generated Markdown to `src/content/docs/` and HTML to `dist/`.

After accepting the site changes, set the repository's Pages source to GitHub Actions. The documentation workflow deploys the successful default-branch build. Pull requests build and test the site without deploying it.
