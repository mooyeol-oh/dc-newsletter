import type { NewsletterIssue } from '../lib/newsletter';

type ResearchInsightProps = {
  issue: NewsletterIssue;
};

export function ResearchInsight({ issue }: ResearchInsightProps) {
  const insight = issue.research_insight;

  return (
    <section className="research-section">
      <span className="eyebrow">08. Research Insight</span>
      <div className="research-grid">
        <div>
          <h2>이번 주 관찰 포인트</h2>
          <p>{insight.weekly_observation}</p>
        </div>
        <div>
          <h2>GS건설 적용 가능성</h2>
          <p>{insight.gsenc_application}</p>
        </div>
      </div>
      <div className="topic-list">
        {insight.research_topics.map((topic) => {
          const relatedSections = topic.related_sections ?? [];

          return (
            <article key={topic.title}>
              <h3>{topic.title}</h3>
              <p>{topic.description}</p>
              {relatedSections.length > 0 && (
                <div className="tag-row">
                  {relatedSections.map((section) => (
                    <span key={section}>{section}</span>
                  ))}
                </div>
              )}
            </article>
          );
        })}
      </div>
    </section>
  );
}
