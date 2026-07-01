import type { PropsWithChildren } from 'react';
import type { AppRoute } from '../lib/routes';

type LayoutProps = PropsWithChildren<{
  route: AppRoute;
}>;

export function Layout({ children, route }: LayoutProps) {
  return (
    <div className="app-shell">
      <header className="site-header">
        <a className="brand" href="#/">
          <span className="brand-mark">DC</span>
          <span>
            <strong>Weekly Digital Construction Hot Topics</strong>
            <small>Smart Construction · BIM · Reality Capture · GIS</small>
          </span>
        </a>
        <nav className="site-nav" aria-label="Main navigation">
          <a className={route.name === 'home' ? 'active' : ''} href="#/">
            최신호
          </a>
          <a className={route.name === 'issues' ? 'active' : ''} href="#/issues">
            전체 이슈
          </a>
        </nav>
      </header>
      <main>{children}</main>
    </div>
  );
}
