# GitHub Passwordless Deploy Policy

## Release scope

U06.3은 `U06.3_GITHUB_PASSWORDLESS_DEPLOY_CANDIDATE`입니다. GitHub와 Streamlit Cloud에서 passwordless 배포 테스트가 가능하도록 만든 후보이며, U06.2 승인본을 대체하지 않습니다.

## Source baseline

- Source baseline: U06.2 approved baseline ZIP
- Expected SHA256: `35233be5402c71bc1b4ccc34bba31a839ad01368029ce2fa6ab2715ea2ba390b`
- U06.2 ZIP은 수정하거나 재생성하지 않습니다.

## U06.2와 U06.3 차이

U06.2는 승인 기준본입니다. U06.3은 동일 runtime app을 바탕으로 GitHub 배포 포장, passwordless 기본 진입, 강화된 `.gitignore`, Streamlit Cloud 안내 문서를 추가한 테스트 배포 후보입니다.

계산 로직, F1/F2/F3, P1/P2/P3, O1/O2/O3, `is_close_day` 원칙은 변경하지 않습니다.

## Passwordless approval

외부 passwordless 테스트는 사용자 승인에 따라 U06.3 후보에서만 허용합니다. `APP_ACCESS_PASSWORD`가 설정되어 있지 않으면 앱은 비밀번호 없이 열립니다. 단, 민감정보 파일은 업로드하지 않습니다.

`APP_ACCESS_PASSWORD`가 환경변수 또는 Streamlit secrets에 설정되어 있으면 비밀번호 모드로 동작합니다.

## Exclusions

다음 항목은 GitHub에 포함하지 않습니다.

- `.streamlit/secrets.toml`
- `.env`, `*.key`, `*secret*`, `*secrets*`
- `.venv/`, `__pycache__/`, `.pytest_cache/`
- `audit_submit.zip`, `*.zip`, `*.sha256.txt`
- `outputs/archive_invalid/`
- `outputs/archive_old_format/`
- runtime backup, logs, evidence
- 직접식별자가 포함된 파일

## Rollback

문제가 있으면 U06.3 배포를 중단합니다. U06.2 승인 ZIP은 보존되어 있으며, U06.3은 U06.2를 대체하지 않습니다.

비밀번호 모드가 필요하면 Streamlit Cloud Secrets 또는 환경변수에 `APP_ACCESS_PASSWORD`를 설정하고 재배포합니다.
