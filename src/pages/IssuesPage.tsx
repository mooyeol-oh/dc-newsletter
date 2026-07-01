import { useEffect, useState } from 'react';
import { IssueCard } from '../components/IssueCard';
import type { IssueIndex } from '../lib/newsletter';
import { loadIssueIndex } from '../lib/newsletter';

export function IssuesPage() {
  const [index, setIndex] = useState<IssueIndex | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadIssueIndex().then(setIndex).catch((err: Error) => setError(err.message));
  }, []);

  return (
    <div className="page compact">
      <div className="page-heading">
        <span className="eyebrow">Archive</span>
        <h1>전체 이슈</h1>
      </div>
      {error && <p className="error-state">{error}</p>}
      {!index && !error && <p className="loading-state">이슈 목록을 불러오는 중입니다.</p>}
      {index && (
        <div className="issue-list">
          {index.issues.map((issue) => (
            <IssueCard key={issue.issue_id} issue={issue} />
          ))}
        </div>
      )}
    </div>
  );
}
