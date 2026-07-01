import { useEffect, useMemo, useState } from 'react';
import { Layout } from './components/Layout';
import { HomePage } from './pages/HomePage';
import { IssueDetailPage } from './pages/IssueDetailPage';
import { IssuesPage } from './pages/IssuesPage';
import type { AppRoute } from './lib/routes';
import { parseHashRoute } from './lib/routes';

export default function App() {
  const [hash, setHash] = useState(() => window.location.hash);

  useEffect(() => {
    const handleHashChange = () => setHash(window.location.hash);
    window.addEventListener('hashchange', handleHashChange);
    return () => window.removeEventListener('hashchange', handleHashChange);
  }, []);

  const route = useMemo<AppRoute>(() => parseHashRoute(hash), [hash]);

  return (
    <Layout route={route}>
      {route.name === 'home' && <HomePage />}
      {route.name === 'issues' && <IssuesPage />}
      {route.name === 'issue-detail' && <IssueDetailPage issueId={route.issueId} />}
    </Layout>
  );
}
