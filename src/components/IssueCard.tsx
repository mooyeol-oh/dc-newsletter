import type { IssueIndexItem } from '../lib/newsletter';

type IssueCardProps = {
  issue: IssueIndexItem;
};

export function IssueCard({ issue }: IssueCardProps) {
  const issueHref = `#/issues/${encodeURIComponent(issue.issue_id)}`;

  return (
    <a className="issue-card" href={issueHref}>
      <span className="eyebrow">{issue.period_label}</span>
      <h2>{issue.title}</h2>
      <p>{issue.featured_title}</p>
      <span className="meta">발행일 {issue.published_at}</span>
    </a>
  );
}
