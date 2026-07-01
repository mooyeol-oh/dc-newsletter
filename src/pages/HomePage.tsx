import { useEffect, useState } from 'react';
import { IssueCard } from '../components/IssueCard';
import type { IssueIndex } from '../lib/newsletter';
import { loadIssueIndex } from '../lib/newsletter';

export function HomePage() {
  const [index, setIndex] = useState<IssueIndex | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadIssueIndex().then(setIndex).catch((err: Error) => setError(err.message));
  }, []);

  const latest = index?.issues[0];

  return (
    <div className="page">
      <section className="hero">
        <div>
          <span className="eyebrow">디지털건설팀 주간 뉴스레터</span>
          <h1>Weekly Digital Construction Hot Topics</h1>
          <p>
            디지털건설·스마트건설 분야의 기술 동향과 글로벌 실무 적용 사례를
            GitHub Pages 기반으로 축적하고 공유한다.
          </p>
        </div>
        <div className="hero-panel">
          <strong>고정 섹션</strong>
          <p>BIM, Reality Capture, CDE/GIS, Smart Site, Robotics, AI Workflow</p>
        </div>
      </section>

      {error && <p className="error-state">{error}</p>}
      {!index && !error && <p className="loading-state">이슈 목록을 불러오는 중입니다.</p>}
      {latest && (
        <section className="content-band">
          <div className="band-heading">
            <span className="eyebrow">Latest Issue</span>
            <h2>최신호</h2>
          </div>
          <IssueCard issue={latest} />
        </section>
      )}
    </div>
  );
}
