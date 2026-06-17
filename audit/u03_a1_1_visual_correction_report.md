# U03-A1.1 Visual Correction + Excel Read-only Fix

## 1. 패치 개요
- 계산 모델과 Excel exporter 본체는 변경하지 않고 Streamlit 화면 렌더, CSS, read-only Excel 조회 경로만 보정했다.
- Home 첫 화면은 chart-first 구조로 압축했고, projection chart의 선/밴드/마커/라벨을 강화했다.
- Scenario 페이지는 P1/P2/P3, O1/O2/O3, ON_TARGET / Neutral 영역을 항상 카드로 표시한다.
- Excel 공유 페이지는 기본 렌더에서 outputs/latest 파일 목록과 mtime만 읽고, 생성/재생성은 명시적 버튼 조건 아래로 이동했다.

## 2. 실패 원인별 수정 내역
- Home chart body below fold: quick links를 가로형으로 되돌리고 header, status bar, chart card padding을 줄였다.
- Projection chart weak marks: area opacity, line stroke, point size, current/next close label을 강화했다.
- Nav rail link look: sidebar nav anchor underline/visited 색을 제거하고 active border-left와 제품형 row styling을 추가했다.
- Scenario strategy visibility: UNDER_TARGET, OVER_TARGET, ON_TARGET / Neutral 전략 섹션과 compact arrival bar를 추가했다.
- Excel side-effect: `_render_excel_detail_page` 기본 경로에서 `build_excel_report_bytes()` 호출을 제거했다.
- Audit stale labels: U03-A1.1 로그 경로와 Auth Gate "보안 복원 예정" 문구로 갱신했다.

## 3. Home first viewport 수정 결과
- 1366x768: chart title, chart body 상단, actual/target/projection 일부, decision panel이 보인다.
- 1440x900: target line, actual line, projection mid line, forecast band, current marker, next close marker, decision KPI가 보인다.

## 4. Projection chart 가독성 수정 결과
- forecast band는 F1/F2/F3 min~max를 사용하며 색과 opacity를 강화했다.
- target cumulative line은 dashed muted gray, actual line은 muted teal, projection mid line은 dashed teal로 분리했다.
- current marker는 "현재 위치", next close marker는 "다음 마감" 라벨을 표시한다.
- tooltip에는 영업일차, 날짜, 누적 목표, 누적 실적, 예측 중심, 예상 도착 구간 하단/상단, is_close_day가 포함된다.

## 5. Nav rail 수정 결과
- `.nav-rail a.nav-item` underline과 visited link 색을 제거했다.
- active page는 배경색과 왼쪽 accent bar로 구분된다.
- mini-nav는 가로형 chip으로 정리해 본문을 아래로 밀지 않도록 했다.

## 6. Scenario 페이지 수정 결과
- P1_ALL_REMAINING, P2_CLOSE_DAY_FOCUSED, P3_NON_CLOSE_DAY_FOCUSED는 현재 OVER_TARGET 상태에서도 참고 카드로 표시된다.
- O1_TARGET_HOLD_BUFFER, O2_STRETCH_TARGET_CAPTURE, O3_QUALITY_GUARD_RELIEF는 현재 적용 후보 카드와 compact bar로 표시된다.
- compact arrival chart는 HTML bar fallback을 먼저 표시해 캡처에서 blank로 보이지 않는다.
- Scenario 페이지에도 다음 액션 패널을 추가했다.

## 7. Excel read-only side-effect 수정 결과
- 기본 렌더는 `list_latest_excel_outputs()`로 파일명, 경로, 수정시각, 크기만 조회한다.
- 기존 다운로드 버튼은 기존 파일 bytes만 읽는다.
- `build_excel_report_bytes()`는 "최신 리포트 재생성" 버튼 클릭 조건 안에서만 호출된다.
- 캡처 중 생성 버튼은 누르지 않았다.

## 8. Audit 페이지 수정 결과
- U02 고정 로그 경로를 U03-A1.1 검증 로그로 교체했다.
- Auth Gate는 "로컬 운영 기준이며, 외부 배포 전 보안 복원 예정"으로 표시했다.
- Public 배포 주의 및 secrets.toml 제외 문구를 유지했다.
- 다음 액션 패널을 추가했다.

## 9. outputs mtime 전후 비교
- 기록 파일: `audit/logs/u03_a1_1_output_mtime_check.txt`
- Excel 페이지 포함 최종 캡처 전후 `outputs/latest` 파일명, 크기, LastWriteTimeUtc 변화 없음.
- `mtime_unchanged_after_excel_capture: PASS`
- `output_artifacts_created_or_modified: none observed`

## 10. 테스트 결과
- `tests/test_u03_ui_static.py -q`: 5 passed
- `tests/test_visualization_builder.py -q`: 7 passed
- `tests/test_app_no_output_side_effects.py -q`: 3 passed
- `tests/test_app_smoke.py -q`: 41 passed
- full pytest: 292 passed
- 로그: `audit/logs/u03_a1_1_pytest.txt`

## 11. Gate Runner 결과
- `tools/gate_runner.py ALL`: PASS
- 로그: `audit/logs/u03_a1_1_gate_runner_all.json`

## 12. forbidden pattern scan 결과
- app.py/src production hit: 0
- 테스트 카탈로그의 test-only forbidden pattern hit는 기존 Gate 검증용으로 유지된다.
- 로그: `audit/logs/u03_a1_1_forbidden_pattern_scan.txt`

## 13. screenshot 목록
- `audit/screenshots/u03_a1_1/home_1366.png`
- `audit/screenshots/u03_a1_1/home_1440.png`
- `audit/screenshots/u03_a1_1/kpi_forecast_1366.png`
- `audit/screenshots/u03_a1_1/scenarios_1366.png`
- `audit/screenshots/u03_a1_1/report_1366.png`
- `audit/screenshots/u03_a1_1/history_1366.png`
- `audit/screenshots/u03_a1_1/excel_1366.png`
- `audit/screenshots/u03_a1_1/audit_1366.png`

## 14. 남은 리스크
- 실제 운영 데이터 입력 시 chart scale과 label 밀도는 추가 확인이 필요하다.
- 1366px 이하 해상도는 별도 확인이 필요하다.
- 최신 Excel 리포트 재생성은 이번 단계에서 실행하지 않았다.
- R01 Auth Gate 복원은 별도 후속이다.

## 15. 다음 권장 단계
- U03-A1.1 화면 재감리 PASS 시 최신 Excel 리포트를 명시적 버튼 또는 별도 운영 절차로 재생성한다.
