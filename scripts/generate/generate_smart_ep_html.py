"""Generate SMART EP paste-ready HTML from a newsletter JSON issue."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.append(str(Path(__file__).resolve().parents[2]))

from scripts.generate.renderers import (
    article_url,
    html,
    is_draft,
    language_label,
    load_issue,
    output_path,
    source_type_label,
    write_output,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate SMART EP HTML output.")
    parser.add_argument("--issue", required=True)
    return parser.parse_args()


def render_badge(label: str, background: str = "#e8f3ef", color: str = "#0f4a43") -> str:
    return (
        f'<span style="display:inline-block;background:{background};color:{color};'
        'border-radius:999px;padding:4px 9px;font-size:12px;font-weight:700;margin-right:5px;">'
        f"{html(label)}</span>"
    )


def render_article(article: dict) -> str:
    needs_review = article.get("needs_review")
    review_badge = render_badge("검토 필요", "#fff1d6", "#815100") if needs_review else ""
    tags = "".join(render_badge(tag, "#edf1f5", "#334155") for tag in article.get("tags", [])[:4])
    return f"""
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #d8e2dd;border-radius:8px;margin:12px 0;background:#ffffff;">
  <tr>
    <td style="padding:18px;">
      <div style="margin-bottom:10px;">
        {render_badge(language_label(article.get("language")))}
        {render_badge(source_type_label(article.get("source_type")), "#eaf0ff", "#25407a")}
        {review_badge}
      </div>
      <div style="font-size:18px;line-height:1.4;font-weight:800;color:#172026;margin-bottom:6px;">{html(article.get("title_ko"))}</div>
      <div style="font-size:13px;color:#64736d;margin-bottom:10px;">{html(article.get("source_name"))} · {html(article.get("published_at"))}</div>
      <div style="font-size:14px;line-height:1.7;color:#26332f;margin-bottom:12px;">
        <strong>핵심 요약</strong><br>{html(article.get("summary_ko"))}
      </div>
      <div style="font-size:14px;line-height:1.7;color:#26332f;margin-bottom:12px;">
        <strong>GS건설 적용 관점에서는</strong><br>{html(article.get("gsenc_view"))}
      </div>
      <div style="margin-bottom:12px;">{tags}</div>
      <a href="{html(article_url(article))}" target="_blank" rel="noopener noreferrer" style="color:#0f6658;font-weight:800;text-decoration:none;">원문 보기</a>
    </td>
  </tr>
</table>
"""


def render_section(section: dict) -> str:
    articles = section.get("articles", [])
    if articles:
        article_html = "\n".join(render_article(article) for article in articles)
    else:
        article_html = (
            '<div style="background:#f3f6f4;border:1px solid #d8e2dd;border-radius:8px;'
            'padding:14px;color:#5f6f68;font-size:14px;">추천 후보 없음. 추가 수집 또는 수동 검토가 필요하다.</div>'
        )
    return f"""
<tr>
  <td style="padding:26px 28px 4px;">
    <div style="font-size:13px;font-weight:800;color:#0f6658;">{html(section.get("number"))}</div>
    <div style="font-size:23px;line-height:1.3;font-weight:900;color:#12313c;margin:3px 0 6px;">{html(section.get("name"))}</div>
    <div style="font-size:14px;line-height:1.7;color:#52625b;margin-bottom:12px;">{html(section.get("summary"))}</div>
    {article_html}
  </td>
</tr>
"""


def render_smart_ep(issue: dict) -> str:
    draft_notice = ""
    if is_draft(issue):
        draft_notice = """
<tr>
  <td style="background:#fff4df;color:#7a4a00;padding:12px 28px;font-size:14px;font-weight:800;">
    검토용 초안입니다. 공개 전 원문 확인과 사람 승인이 필요합니다.
  </td>
</tr>
"""
    featured = issue["featured_issue"]
    sections = "\n".join(render_section(section) for section in issue.get("sections", []))
    research = issue.get("research_insight", {})
    return f"""<!doctype html>
<html lang="ko">
<body style="margin:0;padding:0;background:#f5f7f5;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-family:Arial,'Malgun Gothic',sans-serif;background:#f5f7f5;color:#172026;">
  <tr>
    <td align="center" style="padding:24px 12px;">
      <table role="presentation" width="760" cellpadding="0" cellspacing="0" style="width:760px;max-width:100%;background:#ffffff;border:1px solid #d8e2dd;">
        <tr>
          <td style="background:#12313c;color:#ffffff;padding:30px 28px;">
            <div style="font-size:13px;font-weight:800;color:#9ee6c1;">{html(issue.get("publisher"))}</div>
            <div style="font-size:30px;line-height:1.2;font-weight:900;margin:8px 0;">{html(issue.get("newsletter_name"))}</div>
            <div style="font-size:15px;color:#dcebe6;">{html(issue.get("period", {}).get("label"))} · {html(issue.get("slogan"))}</div>
          </td>
        </tr>
        {draft_notice}
        <tr>
          <td style="padding:24px 28px;background:#edf5f1;border-bottom:1px solid #d8e2dd;">
            <div style="font-size:13px;font-weight:800;color:#0f6658;">01. Featured Issue</div>
            <div style="font-size:24px;line-height:1.35;font-weight:900;color:#12313c;margin:5px 0 8px;">{html(featured.get("title_ko"))}</div>
            <div style="font-size:13px;color:#64736d;margin-bottom:14px;">{html(featured.get("source_name"))} · {html(featured.get("published_at"))} · {html(language_label(featured.get("language")))}</div>
            <div style="font-size:14px;line-height:1.7;color:#26332f;margin-bottom:12px;"><strong>핵심 요약</strong><br>{html(featured.get("summary_ko"))}</div>
            <div style="font-size:14px;line-height:1.7;color:#26332f;margin-bottom:12px;"><strong>디지털건설팀 관점</strong><br>{html(featured.get("dc_team_view"))}</div>
            <div style="font-size:14px;line-height:1.7;color:#26332f;margin-bottom:12px;"><strong>GS건설 적용 관점에서는</strong><br>{html(featured.get("gsenc_application_view"))}</div>
            <div style="font-size:14px;line-height:1.7;color:#26332f;margin-bottom:12px;"><strong>후속 연구과제 후보</strong><br>{html(featured.get("research_potential"))}</div>
            <a href="{html(featured.get("url"))}" target="_blank" rel="noopener noreferrer" style="color:#0f6658;font-weight:800;text-decoration:none;">원문 보기</a>
          </td>
        </tr>
        {sections}
        <tr>
          <td style="padding:28px;background:#12313c;color:#ffffff;">
            <div style="font-size:13px;font-weight:800;color:#9ee6c1;">08. Research Insight</div>
            <div style="font-size:18px;line-height:1.5;font-weight:900;margin:8px 0;">이번 주 관찰 포인트</div>
            <div style="font-size:14px;line-height:1.7;color:#e6f0ec;margin-bottom:14px;">{html(research.get("weekly_observation"))}</div>
            <div style="font-size:18px;line-height:1.5;font-weight:900;margin:8px 0;">GS건설 적용 가능성</div>
            <div style="font-size:14px;line-height:1.7;color:#e6f0ec;">{html(research.get("gsenc_application"))}</div>
          </td>
        </tr>
        <tr>
          <td style="padding:18px 28px;color:#64736d;font-size:12px;line-height:1.6;">
            작성: {html(issue.get("author_label"))} · 원문 전문은 공개 출력물에 포함하지 않습니다.
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
</body>
</html>
"""


def main() -> None:
    args = parse_args()
    issue = load_issue(args.issue)
    path = output_path("smart-ep", f"{args.issue}.html")
    write_output(path, render_smart_ep(issue))
    print(f"Wrote SMART EP HTML to {path}")


if __name__ == "__main__":
    main()
