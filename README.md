# 쓰레드 말레이시아 조간

매일 아침 저장한 쓰레드 계정들의 전날 글을 모아 실제 포스트 임베드 카드로 보여주는 페이지.

- `data/accounts.json` — 계정 목록 (h: 핸들, c: 사업/생활, d: 설명)
- `data/days/YYYY-MM-DD.json` — 날짜별 수집 결과
- `python3 build.py` — `template.html`과 데이터로 `index.html`을 다시 만든다 (최근 30일)
