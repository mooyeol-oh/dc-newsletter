export type LanguageCode = 'ko' | 'en' | 'zh';

export type SourceType =
  | 'official_announcement'
  | 'industry_media'
  | 'government_or_association'
  | 'global_contractor_case'
  | 'general_news'
  | 'trusted_personal_article'
  | 'unknown';

export type IssueIndexItem = {
  issue_id: string;
  period_label: string;
  title: string;
  newsletter_name?: string;
  featured_title: string;
  published_at: string;
  url: string;
};

export type IssueIndex = {
  issues: IssueIndexItem[];
};

export type Article = {
  id: string;
  section: string;
  title_ko: string;
  title_original: string;
  source_name: string;
  source_type: SourceType;
  language: LanguageCode;
  published_at: string;
  url: string;
  thumbnail: string | null;
  summary_ko: string;
  gsenc_view: string;
  tags: string[];
  needs_review: boolean;
};

export type NewsletterSection = {
  id: string;
  number: string;
  name: string;
  summary: string;
  articles: Article[];
};

export type NewsletterIssue = {
  issue_id: string;
  newsletter_name: string;
  issue_title?: string;
  publisher: string;
  author_label: string;
  slogan: string;
  period: {
    start: string;
    end: string;
    label: string;
  };
  published_at: string;
  status: 'draft' | 'approved' | string;
  review: {
    reviewer: string | null;
    reviewed_at: string | null;
    approved: boolean;
    notes: string;
  };
  featured_issue: {
    article_id: string;
    title_ko: string;
    source_name: string;
    published_at: string;
    language: LanguageCode;
    url: string;
    thumbnail: string | null;
    summary_ko: string;
    dc_team_view: string;
    gsenc_application_view: string;
    research_potential: string;
  };
  sections: NewsletterSection[];
  research_insight: {
    weekly_observation: string;
    gsenc_application: string;
    research_topics: Array<{
      title: string;
      description: string;
      related_sections?: string[];
    }>;
  };
};

function publicDataPath(path: string): string {
  return `${import.meta.env.BASE_URL}${path}`.replace(/\/{2,}/g, '/');
}

export async function loadIssueIndex(): Promise<IssueIndex> {
  const response = await fetch(publicDataPath('data/index.json'));
  if (!response.ok) {
    throw new Error(`Failed to load issue index: ${response.status}`);
  }
  return response.json() as Promise<IssueIndex>;
}

export async function loadNewsletterIssue(issueId: string): Promise<NewsletterIssue> {
  const response = await fetch(publicDataPath(`data/newsletters/${issueId}.json`));
  if (!response.ok) {
    throw new Error(`Failed to load issue ${issueId}: ${response.status}`);
  }
  return response.json() as Promise<NewsletterIssue>;
}

export function languageLabel(language: LanguageCode): string {
  const labels: Record<LanguageCode, string> = {
    ko: '한국어',
    en: '영어',
    zh: '중국어',
  };
  return labels[language];
}

export function sourceTypeLabel(sourceType: SourceType): string {
  const labels: Record<SourceType, string> = {
    official_announcement: '공식 발표',
    industry_media: '전문 매체',
    government_or_association: '정부·협회',
    global_contractor_case: '건설사 사례',
    general_news: '일반 뉴스',
    trusted_personal_article: '전문가 글',
    unknown: '검토 필요',
  };
  return labels[sourceType];
}
