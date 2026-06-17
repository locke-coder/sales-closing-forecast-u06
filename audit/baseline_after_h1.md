# baseline_after_h1

## 1. Baseline

- 기준선명: `baseline_after_h1`
- 기준선 생성 일시: `2026-06-08 13:17:43 +09:00`
- Python: `Python 3.12.13`
- AGENTS.md: `sales-closing-forecast/AGENTS.md` 확인 완료

## 2. Patch H1 Summary

- `historical_input_sample.csv` fixture mismatch 복구 상태를 기준선으로 재고정한다.
- 이번 기준선 작업에서는 계산 로직, 테스트 기대값, 샘플 데이터, 설정 파일을 수정하지 않았다.
- 생성/수정 범위는 `audit/` 기준선 문서와 `audit/logs/` 실행 로그로 제한했다.

## 3. Test Results

| 항목 | 결과 | 로그 |
|---|---:|---|
| pytest | PASS, `228 passed in 15.58s` | `audit/logs/pytest_after_h1.txt` |
| G09 | PASS | `audit/logs/gate_runner_G09_after_h1.json` |
| G10 | PASS | `audit/logs/gate_runner_G10_after_h1.json` |
| G12 | PASS | `audit/logs/gate_runner_G12_after_h1.json` |
| G13 | PASS | `audit/logs/gate_runner_G13_after_h1.json` |
| G15 | PASS | `audit/logs/gate_runner_G15_after_h1.json` |
| G18 | PASS | `audit/logs/gate_runner_G18_after_h1.json` |
| G21 | PASS | `audit/logs/gate_runner_G21_after_h1.json` |
| G22 | PASS | `audit/logs/gate_runner_G22_after_h1.json` |
| ALL | PASS | `audit/logs/gate_runner_all_after_h1.json` |

## 4. Core Feature Status

- F1/F2/F3: PASS 상태 유지
- P1/P2/P3: PASS 상태 유지
- O1/O2/O3: PASS 상태 유지
- history/backtest: PASS 상태 유지
- Streamlit smoke: full pytest 통과 기준 PASS 상태 유지
- Gate Runner: 지정 게이트 및 ALL PASS

## 5. Historical Fixture Status

- 대상 파일: `data/sample/historical_input_sample.csv`
- months: `2026-03`, `2026-04`, `2026-05`
- total imported rows: `30`
- complete blank rows: `0`
- trailing blank rows: `0`

| month | row_count | business_day_no_min | business_day_no_max | sales_actual_cum | recognized_actual_cum |
|---|---:|---:|---:|---:|---:|
| 2026-03 | 10 | 1 | 10 | 10/10 | 10/10 |
| 2026-04 | 10 | 1 | 10 | 10/10 | 10/10 |
| 2026-05 | 10 | 1 | 10 | 10/10 | 10/10 |

## 6. Forbidden Pattern Scan

- 실행 로그: `audit/logs/forbidden_pattern_scan_after_h1.txt`
- source hit 여부: 없음 (`0`)
- test-only hit 여부: 있음 (`37`)
- 해석: 금지 패턴은 테스트 카탈로그와 금지 패턴 검증 테스트에서만 탐지되었다. `src/*.py` 및 `app.py`에는 탐지되지 않았다.

## 7. Git Status

- `git status` 로그: `audit/logs/git_status_after_h1.txt`
- `git rev-parse HEAD` 로그: `audit/logs/git_commit_after_h1.txt`
- git_available: `false`
- commit hash: 확보 불가
- 사유: PowerShell PATH에서 `git` 명령을 찾을 수 없음. 지시에 따라 설치, PATH 보정, 오류 수정은 수행하지 않았다.

## 8. Remaining Risks

- git 기준버전 미확보: `git` 명령 사용 불가로 커밋 해시 및 working tree 상태를 확정하지 못했다.
- 실제 Streamlit 화면 실측: 이번 단계는 pytest 및 Gate Runner 기준선 재고정이며, 브라우저 기반 화면 실측은 별도로 수행하지 않았다.
- 외부 배포 금지/보안 주의: 원본 운영 입력 파일 수정 금지와 민감정보 미포함 원칙을 계속 유지해야 한다.

## 9. Next Recommended Step

- D01 운영 품질 패치 진행
- 또는 D07~D10 고도화 진행
- 또는 L3 파일럿 준비
