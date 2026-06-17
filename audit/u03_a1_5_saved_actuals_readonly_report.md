# U03-A1.5 SavedActuals Read-only Side-effect Fix

## 1. 패치 개요

U03-A1.4 브라우저 감리 중 `outputs/saved_actuals.csv`의 mtime이 변경된 문제를 수정했다. 기본 렌더링, 페이지 이동, 브라우저 캡처, History/Excel/Audit 조회는 모두 read-only로 유지하고, `saved_actuals.csv` 쓰기는 명시적 저장 버튼 클릭 경로에만 남겼다.

## 2. U03-A1.4 FAIL 원인

- 직접 원인: 입력 편집기 렌더 후 `save_actual_values(normalized)`가 매번 호출되어 `outputs/saved_actuals.csv`가 갱신될 수 있었다.
- 보조 원인: 업로드 기본값 정책에서 업로드 입력을 자동 저장하는 경로가 UI 렌더 경로와 연결될 수 있었다.
- U03-A1.4의 UI 자체는 대체로 CONDITIONAL_PASS였으나, read-only 감리 창에서 output side-effect가 발생해 FAIL 처리되었다.

## 3. Write Surface Map 요약

상세 로그: `audit/logs/u03_a1_5_write_surface_map.txt`

- `load_saved_actuals`: read-only. 파일 없음은 empty DataFrame 반환, schema 보정은 메모리에서만 수행.
- `normalize_saved_actuals_schema`: read-only. in-memory schema normalization 전용.
- `save_saved_actuals` / `save_actual_values`: explicit_user_action. 입력 페이지의 `완료월 실제 실적 저장` 버튼 클릭 시에만 UI에서 호출.
- `clear_saved_actuals`: explicit_user_action. 입력 페이지의 삭제 버튼 클릭 시에만 호출, audit_readonly에서는 disabled.
- `build_excel_report_bytes`: explicit_user_action. Excel 페이지의 `최신 리포트 재생성` 버튼 클릭 시에만 호출, audit_readonly에서는 disabled.
- `save_forecast_history_snapshot`: explicit_user_action. History 저장 버튼 클릭 시에만 호출, audit_readonly에서는 disabled.
- render_side_effect after patch: 없음.
- migration_or_init_side_effect after patch: 없음.

## 4. SavedActuals Read-only 수정 내용

- `load_saved_actuals`는 파일이 없어도 생성하지 않는다.
- schema가 부족해도 파일을 고쳐 쓰지 않고, `normalize_saved_actuals_schema`에서 메모리상 보정만 수행한다.
- 실제 쓰기는 `save_saved_actuals`를 통해 명시 호출될 때만 수행한다.
- `_render_input_editor`의 렌더 후 자동 저장을 제거했다.
- 업로드 정책은 UI에서 `persist_uploaded_defaults=False`로 호출해 렌더 중 자동 저장하지 않는다.

## 5. audit_readonly Mode

- URL: `?audit_readonly=1`
- query param 처리: `AUDIT_READONLY_QUERY_PARAM = "audit_readonly"`
- 상단 상태바와 안내 배너에 `읽기 전용 감리 모드` 표시.
- audit_readonly=True에서 비활성화되는 버튼:
  - `완료월 실제 실적 저장`
  - `저장된 실적값 삭제`
  - `예측 이력 저장`
  - `최신 리포트 재생성`
- 일반 운영 모드도 버튼 클릭 없이는 outputs write가 발생하지 않는다.

## 6. 명시적 저장 버튼 경로 보존

저장 기능은 삭제하지 않았다. 입력 페이지에서 사용자가 `완료월 실제 실적 저장` 버튼을 누르면 `save_actual_values -> save_saved_actuals` 경로로 `outputs/saved_actuals.csv`가 갱신된다. 이는 운영상 정상 write이다.

## 7. Outputs mtime 전후 비교

상세 로그: `audit/logs/u03_a1_5_output_mtime_check.txt`

- normal route changed count: 0
- audit_readonly route changed count: 0
- result: PASS
- 확인 대상:
  - `outputs/saved_actuals.csv`
  - `outputs/latest/*.xlsx`
  - `outputs/latest/*.csv`
  - `outputs/*.csv`
  - `outputs/*.xlsx`
- 비교 항목: size, mtime, SHA256
- mtime 복구 또는 조작은 사용하지 않았다.

## 8. UI 유지 확인

상세 로그: `audit/logs/u03_a1_5_navigation_check.txt`

- same-window navigation: PASS
- read-only banner visible: PASS
- top status visible: PASS
- audit write buttons disabled: PASS
- Home chart는 카드 안에 유지되고, 확정 실적선/예측선/목표선 구분이 유지된다.
- Report/History IA는 유지된다.

## 9. 900px Chart Label 보정 여부

이번 단계에서는 `src/visualization_builder.py`를 수정하지 않았다. 1366/1440 캡처 기준 chart label tightness는 악화되지 않았고, 기존 legend/tooltip 중심 의미 전달도 유지된다. 900px 이하 추가 미세보정은 후속 선택 작업으로 남긴다.

## 10. 테스트 결과

로그: `audit/logs/u03_a1_5_pytest.txt`

- `tests/test_saved_actuals_readonly.py -q`: 7 passed
- `tests/test_app_no_output_side_effects.py -q`: 7 passed
- `tests/test_u03_ui_static.py -q`: 8 passed
- `tests/test_visualization_builder.py -q`: 8 passed
- `tests/test_app_smoke.py -q`: 41 passed
- full pytest: 311 passed

## 11. Gate Runner 결과

로그: `audit/logs/u03_a1_5_gate_runner_all.json`

- Gate Runner ALL: PASS
- `forbidden_patterns_found`: []
- test-only forbidden-pattern warnings는 기존 금지 패턴 카탈로그/게이트러너 테스트에 한정된다.

## 12. Forbidden Pattern Scan 결과

로그: `audit/logs/u03_a1_5_forbidden_pattern_scan.txt`

- production scope (`src/*.py`, `app.py`): hit 0
- required scope (`src/*.py`, `app.py`, `tests/*.py`): 기존 test-only catalog/self-test hit만 존재
- 마감일 판정 로직에 weekday/day_name 기반 추론 코드를 추가하지 않았다.

## 13. Screenshot 목록

- `audit/screenshots/u03_a1_5/home_1366.png`
- `audit/screenshots/u03_a1_5/home_1440.png`
- `audit/screenshots/u03_a1_5/kpi_forecast_1366.png`
- `audit/screenshots/u03_a1_5/scenarios_1366.png`
- `audit/screenshots/u03_a1_5/report_1366.png`
- `audit/screenshots/u03_a1_5/history_1366.png`
- `audit/screenshots/u03_a1_5/excel_1366.png`
- `audit/screenshots/u03_a1_5/audit_1366.png`

## 14. 남은 리스크

- 실제 운영 데이터 저장 버튼 클릭 시에는 `outputs/saved_actuals.csv`가 변경되는 것이 정상이다.
- 실제 운영 데이터 입력 시 chart scale 변동 가능성이 있다.
- 900px 이하 해상도는 추가 미세보정 가능성이 있다.
- 최신 Excel 리포트 재생성은 별도 후속 단계이다.
- R01 Auth Gate 복원은 별도 후속 단계이다.

## 15. 다음 권장 단계

U03-A1.6 read-only 화면 재감리 / 수정금지.
