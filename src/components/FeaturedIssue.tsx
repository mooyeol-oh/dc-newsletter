import type { NewsletterIssue } from '../lib/newsletter';
import { languageLabel } from '../lib/newsletter';

type FeaturedIssueProps = {
  issue: NewsletterIssue;
};

export function FeaturedIssue({ issue }: FeaturedIssueProps) {
  const featured = issue.featured_issue;

  return (
    <section className="featured-section">
      <div>
        <span className="eyebrow">01. Featured Issue</span>
        <h1>{featured.title_ko}</h1>
        <p className="meta">
          {featured.source_name} · {featured.published_at} · {languageLabel(featured.language)}
        </p>
      </div>
      <div className="featured-grid">
        <div>
          <strong>핵심 요약</strong>
          <p>{featured.summary_ko}</p>
        </div>
        <div>
          <strong>종합건설사 적용 관점에서는</strong>
          <p>{featured.gsenc_application_view}</p>
        </div>
      </div>
      <a className="button-link" href={featured.url} target="_blank" rel="noreferrer">
        원문 보기
      </a>
    </section>
  );
}
