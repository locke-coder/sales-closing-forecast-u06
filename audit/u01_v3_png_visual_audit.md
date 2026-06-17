# U01-V3 Section PNG Visual Audit

- 작성일시: 2026-06-15 11:43:14 +09:00
- server_url: http://127.0.0.1:8501/
- result: CONDITIONAL_PASS_REMAINS

## 1. 시각 감리 판정

U01-V3의 목표는 섹션별 PNG 증빙으로 U01-V2의 `CONDITIONAL_PASS`를 `PASS`로 승격할 수 있는지 판단하는 것이다.

이번 확인에서 로컬 서버는 HTTP 200으로 응답했으나, 브라우저 접근은 다시 비밀번호 화면에서 차단되었다. 비밀번호를 추측하거나 입력하지 않았고, `.streamlit/secrets.toml`을 읽거나 출력하지 않았다.

기대 파일명 기준의 수동 PNG는 제공되어 있지 않았다. 기존 PDF 증빙인 `audit/screenshots/u01_v2_full_page.pdf`는 존재하지만, 현재 로컬 Python 환경에는 PDF 렌더링 라이브러리(`fitz`, `pdf2image`, `pypdfium2` 등)가 설치되어 있지 않았다. 인앱 브라우저의 로컬 PDF 직접 열기는 보안 정책으로 차단되어 우회하지 않았다.

따라서 U01-V2에서 확인된 텍스트/구조 증빙과 정적 검증, 테스트/Gate는 유지되지만, 섹션별 PNG 및 이미지 레벨 색상/보더/shadow 증빙이 없어 `PASS` 승격은 보류한다.

## 2. 접근/증빙 상태

- server_url: http://127.0.0.1:8501/
- http_status: 200
- password_screen_detected: Yes
- post_login_accessible: No via browser
- manual_png_used: No
- browser_screenshots_used: No
- pdf_converted_to_png: No
- prior_pdf_evidence_available: Yes, `audit/screenshots/u01_v2_full_page.pdf`

## 3. 캡처 파일

- KPI: NOT_AVAILABLE, `audit/screenshots/u01_v3_kpi.png` missing
- Scenario Matrix: NOT_AVAILABLE, `audit/screenshots/u01_v3_scenario_matrix.png` missing
- O1/O2/O3: NOT_AVAILABLE, `audit/screenshots/u01_v3_o1_o2_o3.png` missing
- Report Memo: NOT_AVAILABLE, `audit/screenshots/u01_v3_report_memo.png` missing
- Backtest/History: NOT_AVAILABLE, `audit/screenshots/u01_v3_backtest_history.png` missing
- Excel Share: NOT_AVAILABLE, `audit/screenshots/u01_v3_excel_share.png` missing
- Full Page: NOT_AVAILABLE, `audit/screenshots/u01_v3_full_page.png` missing

## 4. 디자인 체크

- app_name_visible: PASS_BY_U01_V2_PDF, NOT_VERIFIED_AS_V3_PNG
- english_name_visible: PASS_BY_U01_V2_PDF, NOT_VERIFIED_AS_V3_PNG
- old_control_room_terms_visible: PASS, not observed in runtime source scan; U01-V2 PDF also reported absent
- background_gradient_removed: CONDITIONAL, runtime CSS scan found no forbidden gradient patterns but PNG-level inspection unavailable
- flat_card_style: CONDITIONAL, U01-V2 PDF evidence supports intended structure but V3 PNG unavailable
- shadow_policy_ok: CONDITIONAL, PNG-level shadow inspection unavailable
- kpi_readability: PASS_BY_U01_V2_PDF, NOT_VERIFIED_AS_V3_PNG
- scenario_cards_readability: PASS_BY_U01_V2_PDF, NOT_VERIFIED_AS_V3_PNG
- o1_o2_o3_differentiated: PASS_BY_U01_V2_PDF
- report_memo_wording: PASS_BY_U01_V2_PDF_AND_SCAN
- next_close_label: PASS_BY_U01_V2_PDF

## 5. 테스트/Gate

- test_ui_theme: PASS, 5 passed
- test_ui_components: PASS, 6 passed
- test_app_smoke: PASS, 40 passed
- full_pytest: PASS, 273 passed
- gate_runner_ALL: PASS

## 6. 정적 스캔

- ui_old_terms_runtime_hits: 0
- css_forbidden_runtime_hits: 0
- close_day_forbidden_source_hits: 0
- test_only_hits: Yes, negative assertion fixtures and gate-runner test fixtures only

## 7. 보안

- secrets_toml_read_or_printed: No
- password_attempted_or_guessed: No
- sensitive_data_exposed: No
- external_upload_used: No
- pip_install_used: No

## 8. 변경 범위

- Created/updated by this step:
  - `audit/u01_v3_png_visual_audit.md`
  - `audit/logs/u01_v3_png_visual_check.txt`
- Not created:
  - `audit/screenshots/u01_v3_kpi.png`
  - `audit/screenshots/u01_v3_scenario_matrix.png`
  - `audit/screenshots/u01_v3_o1_o2_o3.png`
  - `audit/screenshots/u01_v3_report_memo.png`
  - `audit/screenshots/u01_v3_backtest_history.png`
  - `audit/screenshots/u01_v3_excel_share.png`
  - `audit/screenshots/u01_v3_full_page.png`
- Not intentionally changed:
  - `app.py`
  - `src/`
  - `tests/`
  - `config/`
  - `tools/`
  - `data/sample/`
  - `outputs/`
  - `requirements.txt`
  - `AGENTS.md`
  - `.streamlit/secrets.toml`
  - `docs/ui_design_notes.md`
  - `audit/u01_flat_ui_rollback_summary.md`
  - `audit/u01_v2_post_login_visual_audit.md`

## 9. 남은 리스크

- password screen 반복: Yes, live browser post-login capture still blocked
- Streamlit CSS selector stability: remains conditional without logged-in live PNG capture
- 실제 사용자 브라우저 해상도별 확인: still required
- PNG-level background/border/shadow audit: still required

## 10. 다음 권장 단계

로그인된 사용자 브라우저에서 아래 파일명을 그대로 사용해 PNG를 저장한 뒤 U01-V3를 재실행한다.

- `audit/screenshots/u01_v3_kpi.png`
- `audit/screenshots/u01_v3_scenario_matrix.png`
- `audit/screenshots/u01_v3_o1_o2_o3.png`
- `audit/screenshots/u01_v3_report_memo.png`
- `audit/screenshots/u01_v3_backtest_history.png`
- `audit/screenshots/u01_v3_excel_share.png`
- `audit/screenshots/u01_v3_full_page.png`
