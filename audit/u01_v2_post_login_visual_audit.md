# U01-V2 Post-login 화면 증빙 감리

- 작성일시: 2026-06-15 10:37:48 +09:00
- 대상 URL: http://127.0.0.1:8501/
- 판정: CONDITIONAL_PASS

## 1. 시각 감리 판정

사용자가 저장한 post-login 수동 증빙 `audit/screenshots/u01_v2_full_page.pdf`를 기준으로 감리했다.
해당 PDF는 11페이지이며, post-login 화면의 입력, 기준 설정, KPI, 시나리오 체크, 시각화, 예측 이력/Backtest, 보고 메모, Excel 공유 영역을 포함한다.

브라우저 직접 접근은 여전히 비밀번호 화면에서 반복 차단되었다. 비밀번호를 추측하거나 입력하지 않았고, `.streamlit/secrets.toml`은 읽거나 출력하지 않았다.
섹션별 PNG 파일은 제공되지 않았고, 로컬 PDF 렌더러가 없어 새로 생성하지 않았다. 따라서 전체 판정은 `CONDITIONAL_PASS`로 둔다.

## 2. 접근/증빙 상태

- server_url: http://127.0.0.1:8501/
- password_screen_detected: Yes, browser repeat check
- post_login_accessible: No via browser; Yes via manual PDF evidence
- manual_screenshots_used: Yes, audit/screenshots/u01_v2_full_page.pdf
- browser_screenshots_used: No

## 3. 캡처 파일

- KPI: NOT_AVAILABLE_AS_PNG; verified in full PDF pages 3-4
- Scenario Matrix: NOT_AVAILABLE_AS_PNG; verified in full PDF pages 4-5 and 8-9
- O1/O2/O3: NOT_AVAILABLE_AS_PNG; verified in full PDF pages 4-5 and 10
- Report Memo: NOT_AVAILABLE_AS_PNG; verified in full PDF pages 9-10
- Backtest/History: NOT_AVAILABLE_AS_PNG; verified in full PDF pages 6-8
- Excel Share: NOT_AVAILABLE_AS_PNG; verified in full PDF page 11
- Full Page: audit/screenshots/u01_v2_full_page.pdf

## 4. 디자인 체크

- app_name: PASS; `마감 페이스 체크` present in PDF pages 1 and 3
- english_name: PASS; `Daily Close Review` and `MONTH-END PACE CHECK` present
- old_control_room_terms_visible: PASS; no `월마감 실적 관제실`, `Control Room`, `Command Center`, or `관제실` in extracted PDF text or runtime scan
- background_gradient_removed: CONDITIONAL; cannot machine-render PDF to inspect color/gradient, but runtime CSS scan found no forbidden gradient patterns
- flat_card_style: CONDITIONAL; PDF evidence contains the intended section/card structure, but image-level card border/shadow inspection was not possible
- shadow_policy_ok: CONDITIONAL; image-level shadow inspection was not possible from available tooling
- o1_o2_o3_differentiated: PASS; O1 buffer, O2 Stretch, O3 quality defense text present
- report_memo_wording: PASS; `보고 메모` present, `Executive Report` and `Executive Summary` absent
- next_close_label: PASS; `다음 마감 누적선 필요실적` and explanation that it is not monthly shortage are present

## 5. 주요 화면 항목 확인

- KPI: PASS; current cumulative actual, month-end forecast, monthly target, target gap, target status, excess estimate, next close cumulative-line need are present
- operating_mode_card: PASS; current sample flow shows `초과달성 관리`
- scenario_check: PASS; P1/P2/P3 and O1/O2/O3 are present, O1/O2/O3 are not collapsed into NO_GAP
- report_memo: PASS; report memo appears as an operational summary area
- backtest_history: PASS; Backtest and historical comparison sections are present
- excel_share: PASS; Excel share section and outputs/latest guidance are present

## 6. 테스트/Gate

- test_ui_theme: PASS, 5 passed
- test_ui_components: PASS, 6 passed
- test_app_smoke: PASS, 40 passed
- full_pytest: PASS, 273 passed
- gate_runner_ALL: PASS

## 7. 정적 스캔

- ui_old_terms_runtime_hits: 0 in app.py/src runtime files
- css_forbidden_runtime_hits: 0 in app.py/src runtime files
- close_day_forbidden_source_hits: 0 in app.py/src runtime files
- test_only_hits: Yes; tests/test_ui_theme.py negative assertions and gate-runner/test fixtures only

## 8. 보안

- secrets_toml_read_or_printed: No
- password_attempted_or_guessed: No
- sensitive_data_exposed: No

## 9. 변경 범위

- Created/updated by this step:
  - audit/u01_v2_post_login_visual_audit.md
  - audit/logs/u01_v2_post_login_visual_check.txt
- Existing manual evidence used:
  - audit/screenshots/u01_v2_full_page.pdf
- Not intentionally changed:
  - app.py
  - src/
  - tests/
  - config/
  - tools/
  - data/sample/
  - outputs/
  - requirements.txt
  - AGENTS.md
  - .streamlit/secrets.toml
  - docs/ui_design_notes.md
  - audit/u01_flat_ui_rollback_summary.md

## 10. 남은 리스크

- Browser direct access remains blocked by the password screen.
- Section-level PNG screenshots were not available; full-page PDF was used instead.
- Image-level inspection for exact background color, gradient absence, border thickness, and shadow strength remains conditional.
- Streamlit CSS selector stability and actual user browser resolution should be checked in a logged-in live session.

## 11. 다음 권장 단계

사용자가 로그인된 브라우저 세션에서 섹션별 PNG를 저장하거나, 같은 세션 접근을 허용한 상태에서 `u01_v2_kpi.png`, `u01_v2_scenario_matrix.png`, `u01_v2_o1_o2_o3.png`, `u01_v2_report_memo.png`, `u01_v2_backtest_history.png`, `u01_v2_excel_share.png`를 추가 확보한다.
