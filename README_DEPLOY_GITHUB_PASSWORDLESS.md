# U06.3 GitHub Passwordless Deploy Candidate

## GitHub repo

- Repository URL: `https://github.com/<GITHUB_USERNAME>/sales-closing-forecast-u06`
- Branch: `deploy/u06_3_passwordless`
- Main file path: `app.py`

## Streamlit Cloud deploy steps

1. Streamlit Cloud에서 새 앱 생성을 선택합니다.
2. GitHub repository로 `sales-closing-forecast-u06`를 선택합니다.
3. Branch는 `deploy/u06_3_passwordless`를 선택합니다. 필요하면 `main`으로 병합 후 `main`을 선택할 수 있습니다.
4. Main file path는 `app.py`로 입력합니다.
5. Python version은 `3.12`를 권장합니다.
6. Secrets는 비워두면 passwordless mode로 실행됩니다.
7. 비밀번호 모드가 필요하면 Streamlit Cloud Secrets 또는 환경변수에 `APP_ACCESS_PASSWORD`를 설정합니다.
8. 배포 후 문제가 있으면 Streamlit Cloud의 Reboot 또는 Redeploy를 실행합니다. 이후 재배포는 GitHub push로 자동 반영됩니다.

## Passwordless mode

`APP_ACCESS_PASSWORD`가 없으면 앱은 비밀번호 없이 열립니다. 이 모드는 외부 배포 테스트를 위한 U06.3 후보 정책입니다.

민감정보가 포함된 원본 파일은 업로드하지 마세요. 실제 고객명, 전화번호, 주소, 주민번호, 계좌번호, 계약번호 등 직접식별자가 포함된 파일은 GitHub와 Streamlit Cloud에 올리지 않습니다.

## Password mode

나중에 비밀번호가 필요하면 아래 중 하나를 설정합니다.

```toml
APP_ACCESS_PASSWORD = "shared-password"
```

또는:

```toml
[general]
APP_ACCESS_PASSWORD = "shared-password"
```

값을 설정하면 앱 진입 전에 비밀번호 입력이 필요합니다.

## 공유 대상 output

- `outputs/latest/`만 운영 공유 대상으로 둡니다.
- `outputs/archive_invalid/`와 `outputs/archive_old_format/`은 GitHub에 포함하지 않습니다.
- `.streamlit/secrets.toml`, `.env`, `*.key`, ZIP, runtime backup, `.venv`는 포함하지 않습니다.

## 문제 확인

검증 결과는 로컬 후보 폴더의 `audit/logs/`에 남깁니다. 해당 로그 폴더는 GitHub 커밋 대상이 아닙니다.
