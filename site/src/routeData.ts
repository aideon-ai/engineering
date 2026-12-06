import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
import { sectionOf } from './sections';

// The header links to each section, so the sidebar lists only the pages of the current section.
export const onRequest = defineRouteMiddleware(({ locals }) => {
  const route = locals.starlightRoute;
  // The not-found page has no headings to list.
  if (route.entry.id === '404') route.toc = undefined;
  const label = sectionOf(route.entry.id)?.label;
  const group = route.sidebar.find((entry) => entry.type === 'group' && entry.label === label);
  if (group?.type === 'group') route.sidebar = group.entries;
  else route.hasSidebar = false;
});
