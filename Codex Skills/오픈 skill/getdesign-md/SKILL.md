---
name: getdesign-md
description: >
  getdesign.md에서 유명 브랜드의 DESIGN.md 디자인 시스템을 가져와 UI, PPT, 프로토타입 제작에 활용하는 스킬.
  사용자가 특정 브랜드 스타일로 디자인을 요청할 때 (예: "Notion 스타일로", "Apple처럼", "Stripe 느낌으로"),
  PPT나 슬라이드를 만들 때 디자인 레퍼런스가 필요할 때,
  Claude 디자인이나 Stitch에서 UI를 만들 때,
  또는 "getdesign.md 써줘", "디자인 시스템 참고해서" 등의 표현이 나올 때 반드시 이 스킬을 사용.
---

# getdesign.md 스킬

## 개요

[getdesign.md](https://getdesign.md)는 유명 브랜드(Apple, Notion, Stripe 등 73개+)의 디자인 시스템을 분석해
AI가 읽을 수 있는 DESIGN.md 파일로 정리한 레퍼런스 사이트입니다.

이 스킬은 사용자가 브랜드 스타일 기반으로 결과물을 만들 때 자동으로 DESIGN.md를 가져와 적용합니다.

---

## 브랜드 → URL 매핑표

| 브랜드 | URL slug | 스타일 한 줄 요약 |
|--------|----------|-----------------|
| Apple | `apple` | 넓은 여백, 프리미엄 흰 배경, SF Pro |
| Notion | `notion` | 따뜻한 미니멀, 세리프 헤딩, 소프트 카드 |
| Stripe | `stripe` | 보라색 그라디언트, weight-300 얇은 폰트 |
| Linear | `linear.app` | 초미니멀, 자주색 포인트, 정밀한 간격 |
| Vercel | `vercel` | 흑백 정밀함, Geist 폰트, 개발자 감성 |
| Figma | `figma` | 다채로운 색상, 놀이적이지만 전문적 |
| Framer | `framer` | 볼드 블랙+블루, 모션 중심 |
| Tesla | `tesla` | 극도 미니멀, 풀스크린 사진, UI 최소화 |
| Nike | `nike` | 모노크롬, 거대 대문자, 풀블리드 사진 |
| Spotify | `spotify` | 어두운 배경, 초록 강조, 앨범아트 중심 |
| Airbnb | `airbnb` | 따뜻한 코랄, 사진 중심, 라운드 UI |
| Shopify | `shopify` | 다크 시네마틱, 형광 초록 |
| IBM | `ibm` | 엔터프라이즈, Carbon 디자인, 구조적 블루 |
| PostHog | `posthog` | 고슴도치 브랜딩, 개발자 친화적 다크 |
| Raycast | `raycast` | 슬릭 다크 크롬, 그라디언트 강조 |
| Supabase | `supabase` | 다크 에메랄드, 코드 중심 |
| Cursor | `cursor` | AI 코드 에디터, 슬릭 다크 |
| Claude | `claude` | 따뜻한 테라코타, 클린 에디토리얼 |
| BMW | `bmw` | 다크 프리미엄, 정밀 독일 감성 |
| Ferrari | `ferrari` | 키아로스쿠로 에디토리얼, 페라리 레드 |
| SpaceX | `spacex` | 흑백, 풀블리드 이미지, 미래적 |
| Binance | `binance` | 볼드 옐로우 on 모노크롬, 트레이딩 긴박감 |
| Coinbase | `coinbase` | 클린 블루, 신뢰 중심, 기관 느낌 |
| Uber | `uber` | 볼드 흑백, 타이트 타입, 도시 에너지 |
| Revolut | `revolut` | 슬릭 다크, 그라디언트 카드, 핀테크 |

전체 목록: https://getdesign.md/design-md

---

## 워크플로우

### Step 1: 브랜드 감지

사용자 요청에서 브랜드 또는 스타일 키워드를 파악:
- 명시적: "Notion 스타일", "Apple처럼", "Stripe 느낌"
- 암묵적: "미니멀하게", "다크하고 프리미엄하게", "핀테크 느낌"

암묵적일 경우 위 표를 참고해 가장 적합한 브랜드를 선택하고 사용자에게 알림.

### Step 2: DESIGN.md 가져오기

```
URL 패턴: https://getdesign.md/{slug}/design-md
```

`web_fetch` 도구로 해당 URL을 가져옵니다.

### Step 3: 적용

가져온 DESIGN.md 내용을 컨텍스트에 포함해 작업 진행:
- **PPT**: 색상 팔레트, 폰트, 레이아웃 패턴 적용
- **UI/HTML/React**: 색상 토큰, 타이포그래피, 컴포넌트 스타일 적용
- **Stitch**: 디자인 토큰을 프롬프트에 포함

---

## 사용 예시

### PPT 제작 시

> 사용자: "Stripe 스타일로 마케팅 전략 PPT 10장 만들어줘"

1. `web_fetch("https://getdesign.md/stripe/design-md")` 실행
2. DESIGN.md에서 색상(`#635BFF` 보라), 폰트(얇은 웨이트), 레이아웃 패턴 추출
3. pptxgenjs로 해당 스타일 적용해 슬라이드 생성

### UI/React 제작 시

> 사용자: "Linear 스타일로 대시보드 만들어줘"

1. `web_fetch("https://getdesign.md/linear.app/design-md")` 실행
2. 색상 토큰, 보더 스타일, 타이포 스케일 추출
3. React/HTML에 CSS 변수로 적용

### 스타일 불명확 시

> 사용자: "깔끔하고 개발자스러운 느낌으로 랜딩 페이지 만들어줘"

→ Vercel 또는 Linear 추천 후 확인, DESIGN.md 가져와 적용

---

## 자주 쓰는 조합 추천

| 용도 | 추천 브랜드 |
|------|-----------|
| 기업 발표 / 피치덱 | Stripe, Vercel, IBM |
| SaaS 제품 UI | Linear, Notion, Supabase |
| 마케팅 랜딩 페이지 | Framer, Airbnb, Shopify |
| 개발자 도구 | Vercel, PostHog, Resend |
| 프리미엄 브랜드 | Apple, Tesla, BMW |
| 크리에이티브 | Figma, Clay, Raycast |
| 핀테크 / 암호화폐 | Stripe, Revolut, Coinbase |

---

## 참고

- DESIGN.md는 해당 브랜드의 공식 파일이 아닌 **독립적인 분석본**입니다
- npx로 프로젝트에 직접 설치도 가능: `npx getdesign@latest add {slug}`
- 전체 브랜드 목록: https://getdesign.md/design-md
