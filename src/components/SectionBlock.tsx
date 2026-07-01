import type { NewsletterSection } from '../lib/newsletter';
import { ArticleCard } from './ArticleCard';

type SectionBlockProps = {
  section: NewsletterSection;
};

export function SectionBlock({ section }: SectionBlockProps) {
  return (
    <section className="section-block">
      <div className="section-heading">
        <span>{section.number}</span>
        <div>
          <h2>{section.name}</h2>
          <p>{section.summary}</p>
        </div>
      </div>
      {section.articles.length > 0 ? (
        <div className="article-grid">
          {section.articles.map((article) => (
            <ArticleCard key={article.id} article={article} />
          ))}
        </div>
      ) : (
        <p className="empty-state">이번 샘플 데이터에는 선택된 기사가 없습니다.</p>
      )}
    </section>
  );
}
