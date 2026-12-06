import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// Task-list checkboxes are read-only and have no visible label, so name them by state.
const labelTaskCheckboxes = () => (tree) => {
  const visit = (node) => {
    if (node.tagName === 'input' && node.properties?.type === 'checkbox') {
      node.properties['aria-label'] = node.properties.checked ? 'Done' : 'Not done';
    }
    node.children?.forEach(visit);
  };
  visit(tree);
};

export default defineConfig({
  site: 'https://aideon-ai.github.io',
  base: '/engineering',
  trailingSlash: 'always',
  markdown: { rehypePlugins: [labelTaskCheckboxes] },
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
      Sidebar: './src/components/Sidebar.astro',
    },
    routeMiddleware: './src/routeData.ts',
    social: [{ icon: 'github', label: 'GitHub', href: 'https://github.com/aideon-ai/engineering' }],
    sidebar: [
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
      { label: 'Methodology', items: [
        { slug: 'methodology' },
        { slug: 'methodology/architecture-and-requirements' },
        { slug: 'methodology/parallel-delivery' },
        { slug: 'methodology/quality-and-acceptance' },
        { label: 'Methodology reference', items: [{ autogenerate: { directory: 'methodology/reference' } }] },
      ] },
      { label: 'Reference', items: [
        { label: 'Reference', slug: 'reference' },
        { label: 'Plugins', slug: 'plugins' },
        { label: 'Skills', slug: 'skills' },
        { label: 'Templates and examples', slug: 'templates' },
        { label: 'History and sources', slug: 'about' },
      ] },
    ],
  })],
});
