# U03-A1.3 UI System / Navigation / IA Polish Report

## 1. 패치 개요

- 계산 로직, F1/F2/F3, P1/P2/P3, O1/O2/O3, Excel export 로직은 수정하지 않았다.
- `app.py` 중심으로 visual system, same-window navigation, Home projection chart embedding, report/history IA를 보정했다.
- 테스트는 UI 정적 검증과 visualization data contract를 보강했다.
- Excel 페이지는 읽기 전용 조회 상태만 캡처했고, `outputs/latest` 파일 mtime 변경은 없었다.

## 2. 사용자 지적 사항별 수정 내역

- 서로 다른 서체 혼합: 전역 system font stack과 Altair chart font를 통일했다.
- 텍스트 오버플로우: `min-width: 0`, `word-break: keep-all`, `overflow-wrap: anywhere`, truncate/clamp 유틸을 추가했다.
- 폰트 위계 불안정: app title, page title, section title, card title, body, caption, overline, metric, nav, chart type scale을 CSS 변수로 정리했다.
- 새 창처럼 느껴지는 탭 이동: sidebar navigation을 `st.button` + `st.query_params["page"]` 기반 same-window 구조로 변경했다.
- 상단 잘림: `.block-container`와 `.page-shell` 상단 safe area를 확보하고 sticky link nav를 앱 호출부에서 제거했다.
- Home chart card 안착: Streamlit border container 안에 chart header, chart, legend, caption이 들어가도록 정리했다.
- chart label/line 충돌: inline label을 현재 위치와 다음 마감만 남기고 dx/dy를 조정했다.
- 실제/예측선 구분: 확정 실적은 teal solid, 향후 예측은 amber dashed, 목표선은 gray dashed로 구분했다.
- 반응형 box fit: chart-first grid rule과 1180px/900px 이하 stack/compact 처리를 추가했다.
- 보고 메모 중복: 내부 검토용 판단 메모와 공유용 복사용 보고문으로 분리했다.
- 예측 이력 목적 불명확: 완료월 비교와 모델 편향 점검 화면으로 설명과 섹션을 재정의했다.

## 3. Typography System

- font stack: `-apple-system, BlinkMacSystemFont, "Segoe UI", "Apple SD Gothic Neo", "Malgun Gothic", "Noto Sans KR", sans-serif`
- app title: 16px / 700
- page title: 20px / 700
- section title: 16px / 700
- card title: 14px / 700
- body: 13px 또는 14px
- caption/help: 12px
- overline/label: 11px / 700
- metric value: 17px / 700
- chart axis: 11px, legend: 12px, title: 14px

## 4. Text Overflow

- Streamlit columns, cards, metric cards, nav buttons, dataframes, report/history cards에 `min-width: 0`를 적용했다.
- 한국어는 `word-break: keep-all`, 긴 파일명/숫자/영문은 `overflow-wrap: anywhere`로 처리했다.
- `.text-truncate`, `.line-clamp-2` 유틸을 추가했다.
- 카드 높이는 내용 기반 fit을 기본으로 유지했다.

## 5. Same-Window Navigation

- `render_side_nav`, `render_top_nav`, `render_quick_links` 호출을 제거했다.
- `_render_same_window_side_nav`와 `_navigate_same_window`를 추가했다.
- 내부 이동은 `st.button` 클릭 시 `st.query_params["page"]`만 갱신하고 `st.rerun`으로 같은 창에서 이동한다.
- `target="_blank"`와 `window.open`은 `app.py`에 없다.

## 6. Top Safe Area

- `.block-container` padding-top을 1.5rem으로 보정했다.
- `.page-shell`에 12px top padding을 부여했다.
- 새 top status bar는 normal flow 안에 둬 Streamlit toolbar와 충돌하지 않게 했다.
- 캡처 기준 1366x768, 1440x900에서 상단 제목과 배지가 잘리지 않았다.

## 7. Projection Chart Card

- chart header, chart, legend, caption을 하나의 bordered container 안에 배치했다.
- Altair chart background를 transparent로 설정하고 view stroke를 제거했다.
- `st.altair_chart(..., use_container_width=True)`를 유지했다.
- chart height는 320px로 조정하고 caption은 전용 block으로 분리했다.

## 8. Chart Label / Line Collision

- 현재 marker label은 `dx=8`, `dy=-16`으로 선 위 직접 겹침을 줄였다.
- 다음 마감 marker label은 `dx=8`, `dy=16`으로 세로선과 분리했다.
- 세부 값은 tooltip과 legend로 옮기고 inline label은 최소화했다.
- 확률, 달성 확률, 95% 신뢰구간 표현은 추가하지 않았다.

## 9. Actual vs Projection Encoding

- 현재까지 확정 실적: teal solid line, legend `현재까지 확정 실적`
- 향후 예측 중심선: amber dashed line, legend `향후 예측 중심선`
- 누적 목표선: gray dashed line, legend `누적 목표선`
- 예상 도착 구간: amber low-opacity band, legend `예상 도착 구간`

## 10. Responsive Layout

- Home chart-first grid rule: `minmax(0, 1fr) minmax(300px, 340px)`
- 1180px 이하: chart와 decision panel stack
- 900px 이하: top status/nav layout compact
- metric row와 report/history grid는 좁은 폭에서 2열 또는 1열로 전환

## 11. Report Tab IA

- 상단 설명: 판단 메모와 복사용 보고문의 차이를 1줄로 명확화했다.
- `판단 메모 · 내부 검토용`: 요약, 운영 판단, 리스크, 권장 액션, 근거 수치, 공유 전 확인 카드
- `복사용 보고문 · 공유용`: 원문 text area 유지
- report_builder 결과 생성 로직은 변경하지 않았다.
- 보고 기준일과 Excel 포함 여부를 표시했다.

## 12. History Tab IA

- 목적 문구: 과거 완료월의 예측값과 실제 마감 실적 비교를 통해 현재 월 예측 신뢰도와 모델별 편향을 점검하는 화면으로 정의했다.
- 질문 3개를 상단 카드에 표시했다.
- 섹션: 완료월 비교, 같은 영업일차 Benchmark, Backtest Summary, ModelWeights, ConfidenceBand, Insights
- 데이터 부족 empty state와 next action을 추가했다.
- history/backtest 계산 로직은 변경하지 않았다.

## 13. Excel Read-Only Mtime

- Excel page capture before/after `outputs/latest` 파일 수: 11개 / 11개
- 비교 결과: `outputs_latest_mtime_unchanged=true`
- 생성 또는 수정된 output artifact: none
- Excel 재생성 버튼은 누르지 않았다.

## 14. 테스트 결과

- `tests/test_u03_ui_static.py -q`: 7 passed
- `tests/test_app_navigation_static.py -q`: 4 passed
- `tests/test_visualization_builder.py -q`: 8 passed
- `tests/test_app_smoke.py -q`: 41 passed
- `pytest -q`: 299 passed

## 15. Gate Runner

- `tools/gate_runner.py ALL`: PASS
- `forbidden_patterns_found`: []
- test-only warning은 기존 gate catalog 테스트에 있는 감시용 샘플 문자열이다.

## 16. Forbidden Pattern Scan

- 요청된 전체 scan은 기존 `tests/test_gate_runner.py`, `tests/test_gate_audit_catalog.py`, `tests/test_scenario_runner.py`의 test-only catalog 문자열을 찾는다.
- source/app scan 결과: NO_MATCH
- 이번에 수정한 test files scan 결과: NO_MATCH
- source/app hit count: 0
- patched test hit count: 0

## 17. Screenshot 목록

- `audit/screenshots/u03_a1_3/home_1366.png`
- `audit/screenshots/u03_a1_3/home_1440.png`
- `audit/screenshots/u03_a1_3/kpi_forecast_1366.png`
- `audit/screenshots/u03_a1_3/scenarios_1366.png`
- `audit/screenshots/u03_a1_3/report_1366.png`
- `audit/screenshots/u03_a1_3/history_1366.png`
- `audit/screenshots/u03_a1_3/excel_1366.png`
- `audit/screenshots/u03_a1_3/audit_1366.png`

## 18. 남은 리스크

- 실제 운영 데이터 입력 시 chart scale과 label 위치는 데이터 분포에 따라 추가 미세 조정이 필요할 수 있다.
- 1366 이하 해상도는 추가 실사용 확인이 필요하다.
- 최신 Excel 리포트 재생성은 별도 후속 작업이다.
- R01 Auth Gate 복원은 별도 후속 작업이다.

## 19. 다음 권장 단계

- U03-A1.3 화면 재감리 PASS 후 최신 Excel 리포트를 명시적으로 재생성한다.
