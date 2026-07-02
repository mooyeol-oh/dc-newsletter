import { useEffect, useState } from 'react';
import { FeaturedIssue } from '../components/FeaturedIssue';
import { ResearchInsight } from '../components/ResearchInsight';
import { SectionBlock } from '../components/SectionBlock';
import type { NewsletterIssue } from '../lib/newsletter';
import { loadNewsletterIssue } from '../lib/newsletter';

type IssueDetailPageProps = {
  issueId: string;
};

export function IssueDetailPage({ issueId }: IssueDetailPageProps) {
  const [issue, setIssue] = useState<NewsletterIssue | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    setIssue(null);
    setError(null);
    loadNewsletterIssue(issueId).then(setIssue).catch((err: Error) => setError(err.message));
  }, [issueId]);

  if (error) {
    return (
      <div className="page compact">
        <p className="error-state">{error}</p>
      </div>
    );
  }

  if (!issue) {
    return (
      <div className="page compact">
        <p className="loading-state">뉴스레터 데이터를 불러오는 중입니다.</p>
      </div>
    );
  }

  return (
    <div className="page">
      <section className="issue-header">
        <div>
          <span className="eyebrow">{issue.period.label}</span>
          <h1>{issue.issue_title ?? issue.newsletter_name}</h1>
          <p>
            {issue.newsletter_name} · {issue.slogan}
          </p>
        </div>
        <dl>
          <div>
            <dt>작성</dt>
            <dd>{issue.author_label}</dd>
          </div>
          <div>
            <dt>상태</dt>
            <dd>{issue.review.approved ? '승인 완료' : '초안'}</dd>
          </div>
        </dl>
      </section>
      <FeaturedIssue issue={issue} />
      {issue.sections.map((section) => (
        <SectionBlock key={section.id} section={section} />
      ))}
      <ResearchInsight issue={issue} />
    </div>
  );
}
