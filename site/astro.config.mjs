import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://aideon-ai.github.io',
  base: '/engineering',
  trailingSlash: 'always',
  integrations: [starlight({
    title: 'Engineering by Aideon AI',
    favicon: '/images/aideon-mark.png',
    customCss: [
      '@fontsource-variable/geist/wght.css',
      '@fontsource-variable/geist-mono/wght.css',
      '@fontsource-variable/newsreader/standard.css',
      './src/styles/aideon.css',
    ],
    defaultLocale: 'root',
    locales: { root: { label: 'English', lang: 'en-AU' } },
    components: {
      Header: './src/components/Header.astro',
      Hero: './src/components/Hero.astro',
      Search: './src/components/Search.astro',
    },
    social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/aideon-ai/engineering' }],
    sidebar: [
      { label: 'Getting started', slug: 'getting-started' },
      { label: 'Workflows', items: [
        { label: 'Choose a workflow', slug: 'workflows' },
        { label: 'Fix a defect', slug: 'workflows/fix-a-defect' },
        { label: 'Build a feature', slug: 'workflows/build-a-feature' },
        { label: 'Shape an idea', slug: 'workflows/shape-an-idea' },
        { label: 'Migrate a system', slug: 'workflows/migrate-a-system' },
        { label: 'Improve an existing architecture', slug: 'workflows/improve-an-existing-architecture' },
        { label: 'Review an existing change', slug: 'workflows/review-an-existing-change' },
        { label: 'Coordinate multiple agent sessions', slug: 'workflows/coordinate-multiple-agent-sessions' },
        { label: 'Resume interrupted work', slug: 'workflows/resume-interrupted-work' },
        { label: 'Worked examples', slug: 'workflows/examples' },
      ] },
      { label: 'Methodology', items: [{ slug: 'methodology' }, { autogenerate: { directory: 'methodology' } }] },
      { label: 'Plugins', slug: 'plugins' },
      { label: 'Skills', slug: 'skills' },
      { label: 'Templates and examples', slug: 'templates' },
      { label: 'Evaluation', slug: 'evaluation' },
      { label: 'About', slug: 'about' },
    ],
  })],
});
