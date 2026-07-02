import type { Article } from '../lib/newsletter';
import { languageLabel, sourceTypeLabel } from '../lib/newsletter';

type ArticleCardProps = {
  article: Article;
};

export function ArticleCard({ article }: ArticleCardProps) {
  return (
    <article className="article-card">
      <div className="badge-row">
        <span>{languageLabel(article.language)}</span>
        <span>{sourceTypeLabel(article.source_type)}</span>
        {article.needs_review && <span className="warning">검토 필요</span>}
      </div>
      <h3>{article.title_ko}</h3>
      <p className="original-title">{article.title_original}</p>
      <p className="meta">
        {article.source_name} · {article.published_at}
      </p>
      <div className="article-body">
        <strong>핵심 요약</strong>
        <p>{article.summary_ko}</p>
        <strong>종합건설사 적용 관점에서는</strong>
        <p>{article.gsenc_view}</p>
      </div>
      <div className="tag-row">
        {article.tags.map((tag) => (
          <span key={tag}>{tag}</span>
        ))}
      </div>
      <a className="text-link" href={article.url} target="_blank" rel="noreferrer">
        원문 보기
      </a>
    </article>
  );
}
