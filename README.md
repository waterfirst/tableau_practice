# 하루 만에 배우는 Tableau Cloud 실습 가이드

Tableau 온라인판 초보자가 브라우저에서 데이터를 올리고, 기본 전처리와 그래프 제작을 익힌 뒤, 하나의 대시보드까지 완성하도록 만든 GitHub Pages용 정적 가이드북입니다.

## 구성

- `index.html`: 전체 가이드북 페이지
- `assets/tableau-dashboard-hero.svg`: 첫 화면 배경 이미지
- `assets/screenshots/`: Tableau 실습 화면 캡처 이미지
- `data/sample_sales.csv`: 실습용 판매 데이터
- `.nojekyll`: GitHub Pages에서 정적 파일을 그대로 배포하기 위한 설정

## 로컬 확인

브라우저에서 `index.html`을 열면 바로 확인할 수 있습니다. 별도 빌드 도구가 필요 없습니다.
https://prod-kr-a.online.tableau.com/t/waterfirst-14b049a4a3/authoring/_0/sheet6#1

## GitHub Pages 배포

```bash
git init -b main
git add .
git commit -m "Add Tableau beginner guide"
git remote add origin https://github.com/사용자명/저장소명.git
git push -u origin main
```

GitHub 저장소의 `Settings > Pages`에서 Source를 `Deploy from a branch`, Branch를 `main`, Folder를 `/root`로 설정하면 됩니다.

## 학습 목표

1. Tableau Cloud 웹 작성 환경에서 CSV 데이터를 연결한다.
2. 필드 타입, 결측값, 계산 필드, 그룹, 필터를 점검한다.
3. 막대그래프, 선그래프, 지도, 산점도, 하이라이트 테이블, Top 10 그래프를 만든다.
4. 여러 시트를 하나의 대시보드로 구성하고 공유한다.

## 강의자료 이미지 파일명

대화에서 캡처한 Tableau 화면 이미지를 아래 파일명으로 저장하면 `index.html`의 강의자료 섹션에 자동으로 표시됩니다.

- `assets/screenshots/00-first-workbook.png`
- `assets/screenshots/01-category-basic.png`
- `assets/screenshots/01-category-sales.png`
- `assets/screenshots/02-monthly-sales.png`
- `assets/screenshots/03-region-sales.png`
- `assets/screenshots/04-discount-profit.png`
- `assets/screenshots/05-segment-profit.png`
- `assets/screenshots/06-products-before-filter.png`
- `assets/screenshots/06-top-products.png`
- `assets/screenshots/07-dashboard-layout.png`
- `assets/screenshots/08-published-dashboard.png`

## 공식 참고 문서

- Tableau 웹 데이터 연결: https://help.tableau.com/current/online/en-us/creator_connect.htm
- Tableau Web Authoring 시작: https://help.tableau.com/current/pro/desktop/en-us/getstarted_web_authoring.htm
- GitHub Pages 배포 소스: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
