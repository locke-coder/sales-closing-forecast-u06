# U03-A1 Visual Projection Implementation Report

## 1. 구현 개요

U03-A1 단계에서 A안 Workbench Compact를 홈 화면에 반영하고, 첫 화면의 중심을 KPI 카드 묶음에서 **달성 추이 및 월말 예측 구간** 차트로 재구성했다. 변경은 `app.py`와 `src/visualization_builder.py`의 표시 계층에 한정했다.

계산 로직, Forecast/Provision/Overachievement 모델, ScenarioGrid 산식, Excel export, 인증 로직, 샘플 데이터, outputs 산출물은 수정하지 않았다.

## 2. A안 Workbench Compact 반영 항목

- 홈 화면 제목을 **오늘의 마감 보드** 흐름으로 재구성했다.
- 상단 상태 요약에 `target_status`, `target_variance`, `surplus_to_target`, 다음 마감 누적선 필요실적, 현재 누적 실적을 압축 표시했다.
- 좌측 nav rail과 상단 status bar는 기존 Streamlit 라우터/네비게이션을 유지했다.
- 중앙은 projection chart, 우측은 decision panel 구조로 배치했다.
- 하단에는 시나리오 요약 3개, 보고 메모 preview, Excel 공유 readiness를 배치했다.

## 3. 시각화 강화 반영 항목

- Home: 누적 목표선, 현재 누적 실적선, 잔여기간 예측 중심선, 예상 도착 구간 band, 현재 위치 marker, 다음 마감일 marker를 표시한다.
- Scenario: 전략별 월말 도착점 비교 compact chart를 추가했다.
- KPI/Forecast: F1/F2/F3 비교 mini chart를 추가했다.

## 4. 달성 추이 및 월말 예측 구간 차트 설명

차트는 입력표에 있는 영업일 row만 사용한다. x축은 `business_day_no`, tooltip에는 날짜, 누적 목표, 누적 실적, 예측 중심선, 예측 하단/상단, 마감일 여부, 구간 해석을 표시한다.

차트 라벨은 **예상 도착 구간**을 사용한다. 달성 확률, 성공 확률, 신뢰구간 표현은 사용하지 않았다.

## 5. Projection Band 산출 방식

- `sales_target_daily` 또는 선택 metric의 일별 목표 누적합으로 누적 목표선을 만든다.
- `sales_actual_cum` 또는 선택 metric의 누적 실적 입력값으로 현재 누적 실적선을 만든다.
- F1/F2/F3 기존 forecast 결과의 `forecast_amount`를 모아 `forecast_low=min(F1,F2,F3)`, `forecast_high=max(F1,F2,F3)`로 사용한다.
- `forecast_mid`는 기존 대표 forecast 값(`forecast_result.forecast_amount`, fallback은 선택 row의 forecast 값)을 사용한다.
- 현재 actual point에서 월말 forecast_low/mid/high까지 이어지는 선형 보간은 시각화용 projection이다. Forecast 산식을 대체하지 않는다.

## 6. is_close_day 원칙 준수 확인

- close day marker는 `is_close_day` 값이 True/Y/1/yes 계열인 row만 사용한다.
- `day_name`은 chart data에 복사되지만 판단에는 쓰지 않는다.
- 입력표에 없는 날짜를 생성하지 않는다.
- 별도 소스 스캔에서 `app.py`, `src/visualization_builder.py` 금지 패턴 hit는 없었다.

## 7. 페이지별 변경 요약

- Home: `_render_home_workbench_page`, `_render_projection_chart_card`, `_render_home_decision_panel` 추가.
- Forecast: `_render_forecast_model_mini_chart` 추가.
- Scenario: `_render_strategy_arrival_compact_chart` 추가.
- Visualization builder: `build_projection_band_data`, `build_pace_projection_chart_data`, `build_close_day_markers` 추가.

## 8. CSS/레이아웃 요약

- `app.py`에 Workbench 전용 CSS class를 추가했다.
- 주요 class: `.workbench-shell`, `.top-status-bar`, `.nav-rail`, `.nav-item`, `.nav-item-active`, `.workbench-main`, `.page-header-compact`, `.projection-chart-card`, `.chart-legend-row`, `.metric-card-compact`, `.decision-panel`, `.strategy-card`, `.strategy-card-under`, `.strategy-card-over`, `.strategy-card-neutral`, `.report-card`, `.excel-card`, `.empty-state`.
- 밝은 웜 그레이/오프화이트 배경, muted teal accent, 제한된 shadow를 사용했다.
- 외부 CDN, 외부 폰트 import, gradient는 추가하지 않았다.

## 9. 계산 로직 미수정 확인

수정하지 않은 파일:

- `src/forecast_models.py`
- `src/provision_models.py`
- `src/overachievement_models.py`
- `src/scenario_runner.py`
- `src/report_builder.py`
- `src/excel_exporter.py`
- `src/history_store.py`
- `src/final_actual_store.py`
- `src/backtest_engine.py`
- `src/model_weight_engine.py`
- `src/confidence_band.py`
- `src/insight_engine.py`
- `src/loader.py`
- `config/`
- `data/sample/`
- `outputs/`
- `.streamlit/secrets.toml`

## 10. 테스트 결과

로그: `audit/logs/u03_a1_pytest.txt`

- `tests/test_visualization_builder.py -q`: 6 passed
- `tests/test_u03_ui_static.py -q`: 5 passed
- `tests/test_app_smoke.py -q`: 41 passed
- full pytest: 288 passed
- Local Streamlit DOM smoke: `http://127.0.0.1:8501/?page=home`에서 오늘의 마감 보드, 달성 추이 및 월말 예측 구간, 예상 도착 구간, 오늘 판단 카드, 다음 마감 누적선 필요실적 문구 확인.

## 11. Gate Runner 결과

로그: `audit/logs/u03_a1_gate_runner_all.json`

- Gate Runner ALL: PASS
- `forbidden_patterns_found`: []
- test-only catalog warnings는 기존 gate 테스트 파일의 금지 패턴 샘플 문자열에서만 발생했다.

## 12. Forbidden Pattern Scan 결과

로그: `audit/logs/u03_a1_forbidden_pattern_scan.txt`

- 요청된 전체 Select-String 명령은 기존 테스트 카탈로그 파일에서 test-only hit를 출력했다.
- 변경 소스 범위(`app.py`, `src/visualization_builder.py`) 별도 확인 결과 hit 없음.
- 신규 `tests/test_u03_ui_static.py`에는 금지 패턴 literal을 추가하지 않았다.

## 13. 남은 리스크

- 실제 Streamlit 브라우저 캡처 감리가 필요하다.
- 예측 구간은 확률이 아니라 시각화용 예상 도착 구간이다.
- 최신 Excel 리포트 재생성은 별도 후속 단계다.
- R01 Auth Gate 복원은 별도 후속 단계다.
- 현재 `sales-closing-forecast` 하위 폴더는 git 저장소로 인식되지 않아 `git status`, `git diff --name-only`는 실패했다. 결과는 `audit/logs/u03_a1_changed_files.txt`에 기록했다.

## 14. 다음 권장 단계

1. U03-A1 화면 캡처 감리
2. 최신 Excel 재생성
3. 감리패키지 재생성
4. R01 Auth Gate 복원
