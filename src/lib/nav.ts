// The main menu. The sitemap is built from this list too.
export const nav: { l: string; h: string; kids?: string[][]; also?: string[] }[] = [
  { l: 'Home', h: '/' },
  { l: 'Research', h: '/projects/', kids: [['Phage display', '/projects/phage-display/'], ['Enzyme technology', '/projects/enzyme-tech/'], ['Anti-inflammation', '/projects/anti-inflammation/']] },
  { l: 'Publications', h: '/publications/' },
  { l: 'People', h: '/people/', kids: [['Current members', '/people/'], ['Alumni', '/people/alumni/'], ['Collaboration', '/people/collaboration/']] },
  { l: 'News', h: '/news/', kids: [['All news', '/news/'], ['Awards', '/news/category/awards/'], ['Celebrations', '/news/category/celebrations/'], ['Participations', '/news/category/participations/'], ['Papers', '/news/category/papers/']] },
  { l: 'Galleries', h: '/galleries/' },
  { l: 'Resources', h: '/protocols/', kids: [['Protocols', '/protocols/'], ['Blog', '/blog/'], ['Inspirations', '/inspirations/'], ['Useful Links', '/links/']], also: ['/blog/', '/inspirations/', '/links/'] },
  { l: 'Contact', h: '/contact/', kids: [['Contact', '/contact/'], ['Join us', '/join/']], also: ['/join/'] },
];
