// Site sections in the header. A page belongs to the first section whose pattern matches its id.
export const sections = [
  { label: 'Overview', route: '', match: /^$/ },
  { label: 'Workflows', route: 'workflows/', match: /^workflows(\/|$)/ },
  { label: 'Methodology', route: 'methodology/', match: /^methodology(\/|$)/ },
  { label: 'Reference', route: 'reference/', match: /^(reference|plugins|skills|templates|about)(\/|$)/ },
  { label: 'Evaluation', route: 'evaluation/', match: /^evaluation(\/|$)/ },
  { label: 'Get started', route: 'getting-started/', match: /^getting-started(\/|$)/ },
];

export const sectionOf = (id: string) => sections.find(({ match }) => match.test(id));

// Header and mobile-sidebar links, with the current page or section marked.
export const destinations = (current: string, base: string) => {
  const section = sectionOf(current);
  return sections.map(({ label, route }) => ({
    label,
    href: base + route,
    active: current === route.replace(/\/$/, '') ? 'page' : section?.route === route ? 'location' : undefined,
  }));
};
