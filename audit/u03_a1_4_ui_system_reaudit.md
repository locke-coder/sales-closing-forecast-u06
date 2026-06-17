# U03-A1.4 UI System 화면 재감리 보고서

## 1. 재감리 개요

- status: FAIL
- evidence: `audit/logs/u03_a1_4_capture_notes.txt`, `audit/logs/u03_a1_4_output_mtime_check.txt`
- issues:
  - U03-A1.3 보정 화면은 실제 브라우저 기준으로 대부분 의도대로 유지되었다.
  - `outputs/latest`는 전후 동일했으나, `outputs/saved_actuals.csv`의 수정시각이 U03-A1.4 브라우저 감리 시간대에 갱신된 것으로 관찰되었다.
  - 900px Home 화면에서 사이드바가 메인 영역을 크게 압축해 chart marker label이 가까워지는 미세 반응형 이슈가 있다.
- recommendation:
  - 화면 품질은 조건부 통과 수준이나, outputs 루트 파일 변경 관찰 때문에 이번 게이트는 FAIL로 기록한다.

## 2. 실행 환경

- status: PASS
- evidence: `http://127.0.0.1:8501/?page=home`
- issues:
  - `AGENTS.md`와 `audit/u03_a1_3_ui_polish_report.md`를 확인했다.
  - 기존 Streamlit 프로세스가 8501에서 응답했다.
  - 캡처는 Codex in-app browser와 viewport override를 사용했다.
- recommendation:
  - 후속 감리에서도 동일 URL과 동일 브라우저 캡처 방식을 사용한다.

## 3. 테스트 결과

- status: PASS
- evidence: `audit/logs/u03_a1_4_pytest.txt`
- issues:
  - `299 passed in 19.57s`
  - `EXIT_CODE=0`
- recommendation:
  - 테스트 실패는 없다.

## 4. Gate Runner 결과

- status: PASS
- evidence: `audit/logs/u03_a1_4_gate_runner_all.json`
- issues:
  - `status: PASS`
  - `tests_passed: true`
  - `errors: []`
  - test-only forbidden pattern warnings는 gate catalog 검증 문자열이다.
- recommendation:
  - Gate Runner 기준 실패는 없다.

## 5. forbidden pattern scan 결과

- status: PASS
- evidence: `audit/logs/u03_a1_4_forbidden_pattern_scan.txt`
- issues:
  - production scan: `app.py`, `src/*.py` 금지 패턴 0건
  - test scan: 37건, 모두 기존 test-only catalog 및 gate 검증 문자열
  - production `target="_blank"` / `window.open`: 0건
  - 런타임 DOM에는 Streamlit/Vega chart export용 `target="_blank"` 링크가 관찰되나, 앱 production source 또는 내부 navigation 구현에는 존재하지 않는다.
- recommendation:
  - production source 기준은 PASS로 유지한다.

## 6. 캡처 방식

- status: PASS
- evidence: `audit/logs/u03_a1_4_capture_notes.txt`
- issues:
  - Codex in-app browser로 자동 캡처했다.
  - detail page는 요구 영역을 한 파일에 담기 위해 1366 폭에서 taller viewport로 재캡처했다.
  - 외부 Chrome/Edge headless는 GPU process crash로 사용하지 않았다.
- recommendation:
  - 캡처 재현 시 in-app browser 방식을 우선 사용한다.

## 7. 캡처 파일 목록

- status: PASS
- evidence:
  - `audit/screenshots/u03_a1_4/home_1366.png` 1366x768
  - `audit/screenshots/u03_a1_4/home_1440.png` 1440x900
  - `audit/screenshots/u03_a1_4/home_1180.png` 1180x820
  - `audit/screenshots/u03_a1_4/home_900.png` 900x820
  - `audit/screenshots/u03_a1_4/kpi_forecast_1366.png` 1366x1600
  - `audit/screenshots/u03_a1_4/scenarios_1366.png` 1366x1800
  - `audit/screenshots/u03_a1_4/report_1366.png` 1366x1800
  - `audit/screenshots/u03_a1_4/history_1366.png` 1366x1800
  - `audit/screenshots/u03_a1_4/excel_1366.png` 1366x1600
  - `audit/screenshots/u03_a1_4/audit_1366.png` 1366x1600
- issues:
  - Home 캡처는 요청 viewport 그대로 저장했다.
  - detail 캡처는 요구 섹션 가시성을 위해 높이를 확장했다.
- recommendation:
  - 제출 시 위 10개 파일을 기준 증적으로 사용한다.

## 8. typography 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_4/home_1366.png`, `audit/logs/u03_a1_4_capture_notes.txt`
- issues:
  - body/root font stack이 `-apple-system`, `BlinkMacSystemFont`, `Segoe UI`, `Apple SD Gothic Neo`, `Malgun Gothic`, `Noto Sans KR`, `sans-serif`로 일관된다.
  - nav, top status, cards, chart label, metric, report text가 같은 system 계열로 보인다.
  - 외부 폰트 CDN 사용 흔적은 없다.
- recommendation:
  - 현재 typography system을 유지한다.

## 9. text overflow 재감리 결과

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1_4/home_900.png`, `audit/screenshots/u03_a1_4/excel_1366.png`
- issues:
  - 1366/1440/1180 및 detail pages에서는 카드 밖 overflow가 보이지 않는다.
  - 900px Home에서 chart 영역이 좁아져 marker label 간격이 빡빡하고 `다음 마감` 라벨이 축 근처에서 답답하다.
  - 긴 파일명은 Excel 표 안에서 잘림 없이 표시되나, 표 밀도는 높다.
- recommendation:
  - 900px 이하에서 sidebar compact 또는 chart label hide/offset rule을 후속 검토한다.

## 10. same-window navigation 재감리 결과

- status: PASS
- evidence: `audit/logs/u03_a1_4_navigation_check.txt`
- issues:
  - Home -> KPI -> 시나리오 -> 보고 메모 -> 예측 이력 -> Excel 공유 -> 검증 운영관리 클릭 후 browser tab count는 1로 유지되었다.
  - 각 클릭 후 `?page=` query target이 기대 page와 일치했다.
  - active button text가 갱신되었다.
  - production source에 `target="_blank"` / `window.open`은 없다.
- recommendation:
  - same-window navigation 구조를 유지한다.

## 11. top safe area 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_4/home_1366.png`, `audit/screenshots/u03_a1_4/report_1366.png`
- issues:
  - 모든 캡처에서 top status bar와 page title clipping은 보이지 않는다.
  - Streamlit toolbar와 custom header가 겹치지 않는다.
- recommendation:
  - 현재 top padding/safe area를 유지한다.

## 12. Home chart embedding 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_4/home_1366.png`, `audit/screenshots/u03_a1_4/home_1440.png`, `audit/screenshots/u03_a1_4/home_1180.png`
- issues:
  - "오늘의 마감 보드"와 "달성 추이 및 월말 예측 구간" chart가 Home 중심에 배치되어 있다.
  - chart/card background와 border container가 자연스럽게 맞는다.
  - 1366/1440에서 chart body가 above fold에 보인다.
- recommendation:
  - 900px 대응만 후속으로 보완한다.

## 13. chart label / visual encoding 재감리 결과

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1_4/home_1366.png`, `audit/screenshots/u03_a1_4/home_900.png`
- issues:
  - 확정 누적 실적선은 solid teal, 향후 예측 중심선은 dashed amber, 누적 목표선은 gray dashed로 구분된다.
  - 예상 도착 구간 band가 낮은 opacity로 유지된다.
  - 1366/1440/1180에서는 current/next close marker label이 판독 가능하다.
  - 900px에서는 chart 폭 축소로 `현재 위치`와 `다음 마감` label이 가까워져 충돌 위험이 있다.
  - "달성 확률", "성공 확률", "95% 신뢰구간" 표현은 보이지 않고 "예상 도착 구간" 표현이 유지된다.
- recommendation:
  - 900px 이하에서 marker label을 숨기거나 tooltip/legend 중심으로 전환한다.

## 14. responsive layout 재감리 결과

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1_4/home_1180.png`, `audit/screenshots/u03_a1_4/home_900.png`
- issues:
  - 1366/1440 desktop density는 실무 워크벤치 톤으로 안정적이다.
  - 1180에서는 chart와 decision panel이 stack되어 무너지지 않는다.
  - 900에서는 sidebar가 화면 폭을 크게 차지하여 main content가 과도하게 좁아진다.
- recommendation:
  - 900px 이하에서 sidebar collapse 기본값 또는 nav width 축소를 검토한다.

## 15. report tab IA 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_4/report_1366.png`
- issues:
  - "판단 메모 · 내부 검토용"과 "복사용 보고문 · 공유용"이 분리되어 보인다.
  - 기능 차이 설명, 보고 기준일, Excel 포함 여부, copy 안내가 보인다.
  - report_builder 로직 변경 없이 UI 표현만 분리된 구조로 보인다.
- recommendation:
  - 현재 IA를 유지한다.

## 16. history tab IA 재감리 결과

- status: PASS
- evidence: `audit/screenshots/u03_a1_4/history_1366.png`, `audit/logs/u03_a1_4_capture_notes.txt`
- issues:
  - 목적 문구와 확인 질문 3개가 보인다.
  - 완료월 비교, 같은 영업일차 Benchmark, Backtest Summary, ModelWeights, ConfidenceBand, Insights 문구가 DOM text에서 확인된다.
  - final_actuals 부족 empty state가 자연스럽고 next action이 보인다.
- recommendation:
  - 데이터가 충분해졌을 때 하단 섹션의 시각적 밀도만 다시 점검한다.

## 17. Excel read-only mtime 전후 비교

- status: FAIL
- evidence: `audit/logs/u03_a1_4_output_mtime_check.txt`, `audit/screenshots/u03_a1_4/excel_1366.png`
- issues:
  - Excel page에서 생성/재생성 버튼은 클릭하지 않았다.
  - `outputs/latest` 파일 목록, size, mtime은 전후 동일하다.
  - 그러나 `outputs/saved_actuals.csv`의 현재 수정시각이 `2026-06-16T02:21:37.1468154Z`로 U03-A1.4 브라우저 감리 시간대에 관찰되었다.
  - 요청의 outputs 원본 수정 금지 기준에 따라 전체 결과는 FAIL로 기록한다.
- recommendation:
  - 후속에서 단순 화면 렌더링이 `outputs/saved_actuals.csv`를 쓰는 경로를 분리하거나 read-only 감리 모드를 둔다.

## 18. 디자인 품질 판정

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1_4/home_1366.png`, `audit/screenshots/u03_a1_4/scenarios_1366.png`
- issues:
  - warm gray background, offwhite cards, muted teal accent가 유지된다.
  - chart-first dashboard 구조와 daily operation workbench density가 유지된다.
  - O1/O2/O3는 P1/P2/P3, Neutral과 분리되어 표시된다.
  - gradient, purple SaaS tone, control-room tone, giant hero는 보이지 않는다.
  - 900px responsive density는 후속 미세보정이 필요하다.
- recommendation:
  - desktop 디자인은 유지하고, narrow breakpoint만 별도 보정한다.

## 19. 남은 리스크

- status: CONDITIONAL_PASS
- evidence: `audit/screenshots/u03_a1_4/home_900.png`, `audit/logs/u03_a1_4_output_mtime_check.txt`
- issues:
  - 실제 운영 데이터 입력 시 chart scale과 marker 위치가 변동될 수 있다.
  - 900px 이하에서는 sidebar/main 비율과 chart marker label 개선 여지가 있다.
  - 최신 Excel 리포트 재생성은 이번 단계에서 수행하지 않았다.
  - R01 Auth Gate 복원은 별도 후속이다.
  - 브라우저 렌더만으로 `outputs/saved_actuals.csv`가 갱신되는 경로가 있다.
- recommendation:
  - outputs 쓰기 경로를 read-only audit mode와 분리한 뒤 재감리한다.

## 20. 다음 권장 단계

- status: FAIL
- evidence: `audit/logs/u03_a1_4_output_mtime_check.txt`
- issues:
  - 이번 단계는 UI 품질만 보면 CONDITIONAL_PASS에 가깝지만, outputs root artifact 변경 관찰 때문에 FAIL이다.
- recommendation:
  - 1순위: 화면 렌더링 중 `outputs/saved_actuals.csv`를 쓰지 않도록 read-only 경로를 분리한다.
  - 2순위: 900px 이하에서 sidebar collapse/chart marker label rule을 보완한다.
  - 3순위: 수정 후 U03-A1.4 재감리를 다시 실행한다.

## 전체 판정 요약

- result: FAIL
- local_url: `http://127.0.0.1:8501/?page=home`
- full_pytest: PASS, 299 passed
- gate_runner_ALL: PASS
- production forbidden hit: 0
- same-window navigation: PASS
- top safe area: PASS
- Home chart embedding: PASS
- report/history IA: PASS
- Excel outputs/latest read-only: PASS
- outputs root original artifact unchanged: FAIL, `outputs/saved_actuals.csv` mtime changed/observed during audit window
- responsive 900px: CONDITIONAL_PASS
