export type AppRoute =
  | { name: 'home' }
  | { name: 'issues' }
  | { name: 'issue-detail'; issueId: string };

export function parseHashRoute(hash: string): AppRoute {
  const path = hash.replace(/^#/, '') || '/';
  const normalized = path.startsWith('/') ? path : `/${path}`;

  if (normalized === '/' || normalized === '') {
    return { name: 'home' };
  }

  if (normalized === '/issues') {
    return { name: 'issues' };
  }

  const issueMatch = normalized.match(/^\/issues\/([^/]+)$/);
  if (issueMatch) {
    return { name: 'issue-detail', issueId: decodeURIComponent(issueMatch[1]) };
  }

  return { name: 'home' };
}
