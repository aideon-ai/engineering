import { defineRouteMiddleware, type StarlightRouteData } from '@astrojs/starlight/route-data';
import { sectionOf } from './sections';

type Entry = StarlightRouteData['sidebar'][number];

// One menu on every docs page. The header links to each section, and the sidebar lists the
// pages of the current section, with the current page's headings nested under it.
export const onRequest = defineRouteMiddleware(({ locals }) => {
  const route = locals.starlightRoute;
  route.toc = undefined;
  if (route.entry.id === '404' || route.entry.data.template === 'splash' || route.entry.data.hero) {
    route.hasSidebar = false;
    return;
  }
  const label = sectionOf(route.entry.id)?.label;
  const group = route.sidebar.find((entry) => entry.type === 'group' && entry.label === label);
  const headings: Entry[] = route.headings
    .filter(({ depth }) => depth === 2)
    .map(({ slug, text }) => ({
      type: 'link', label: text, href: `#${slug}`, isCurrent: false, badge: undefined,
      attrs: { class: 'page-heading' },
    }));
  // A section with one page gets a menu of that page, so every docs page has the same layout.
  const pages: Entry[] = group?.type === 'group' ? group.entries : [{
    type: 'link', label: route.entry.data.title, href: route.id ? `${import.meta.env.BASE_URL}${route.id}/` : import.meta.env.BASE_URL,
    isCurrent: true, badge: undefined, attrs: {},
  }];
  route.sidebar = withHeadings(pages, headings);
  route.hasSidebar = true;
});

const withHeadings = (entries: Entry[], headings: Entry[]): Entry[] =>
  entries.flatMap((entry) => {
    if (entry.type === 'group') return [{ ...entry, entries: withHeadings(entry.entries, headings) }];
    return entry.isCurrent ? [entry, ...headings] : [entry];
  });
