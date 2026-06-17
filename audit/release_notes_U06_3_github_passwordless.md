# U06.3 Release Notes

- release_id: `U06.3`
- release_type: `GITHUB_PASSWORDLESS_DEPLOY_CANDIDATE`
- source_baseline: `U06.2`
- source_baseline_sha256: `35233be5402c71bc1b4ccc34bba31a839ad01368029ce2fa6ab2715ea2ba390b`

## Changes

- Passwordless deploy mode added for GitHub and Streamlit Cloud testing.
- Password mode remains available when `APP_ACCESS_PASSWORD` is configured.
- GitHub packaging rules were hardened through `.gitignore`.
- Streamlit Cloud deploy documentation was added.

## Not Changed

- `src` calculation logic
- F1/F2/F3
- P1/P2/P3
- O1/O2/O3
- `is_close_day` principle
- Existing test expectations
- `data/sample`

## Validation

- pytest
- Gate Runner ALL
- sensitive staged check
- forbidden pattern scan
- passwordless smoke
