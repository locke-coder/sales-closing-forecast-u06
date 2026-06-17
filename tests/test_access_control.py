import app


class _MissingSecrets:
    def get(self, key: str, default=None):  # noqa: ANN001
        raise RuntimeError("secrets are not configured")


class _FakeStreamlit:
    def __init__(
        self,
        *,
        secrets=None,  # noqa: ANN001
        submitted: bool = False,
        password_input: str = "",
    ) -> None:
        self.secrets = secrets if secrets is not None else _MissingSecrets()
        self.session_state: dict[str, object] = {}
        self.sidebar = self
        self.submitted = submitted
        self.password_input = password_input
        self.captions: list[str] = []
        self.errors: list[str] = []
        self.forms: list[str] = []

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, traceback) -> bool:  # noqa: ANN001
        return False

    def caption(self, text: str) -> None:
        self.captions.append(text)

    def title(self, text: str) -> None:
        self.title_text = text

    def warning(self, text: str) -> None:
        self.warning_text = text

    def code(self, text: str, *, language: str = "text") -> None:
        self.code_text = (text, language)

    def form(self, key: str, *, clear_on_submit: bool = False):
        self.forms.append(key)
        self.clear_on_submit = clear_on_submit
        return self

    def text_input(self, label: str, *, type: str = "default") -> str:  # noqa: A002
        self.text_input_label = label
        self.text_input_type = type
        return self.password_input

    def form_submit_button(self, label: str) -> bool:
        self.submit_label = label
        return self.submitted

    def error(self, text: str) -> None:
        self.errors.append(text)

    def button(self, label: str) -> bool:
        self.button_label = label
        return False


def test_access_credentials_absent_allows_passwordless_without_secrets(monkeypatch) -> None:
    monkeypatch.delenv("APP_ACCESS_PASSWORD", raising=False)
    monkeypatch.delenv("APP_ACCESS_PASSWORD_SHA256", raising=False)
    fake_st = _FakeStreamlit()
    monkeypatch.setattr(app, "st", fake_st)

    assert app._configured_access_credentials() == (None, None)
    assert app._allow_app_entry()
    assert fake_st.forms == []
    assert fake_st.captions


def test_access_credentials_env_password_requires_gate(monkeypatch) -> None:
    monkeypatch.setenv("APP_ACCESS_PASSWORD", "invite-only")
    fake_st = _FakeStreamlit(submitted=False)
    monkeypatch.setattr(app, "st", fake_st)

    assert app._configured_access_credentials() == ("invite-only", None)
    assert not app._allow_app_entry()
    assert fake_st.forms == ["access_password_form"]


def test_access_credentials_general_secrets_password_is_supported(monkeypatch) -> None:
    monkeypatch.delenv("APP_ACCESS_PASSWORD", raising=False)
    monkeypatch.delenv("APP_ACCESS_PASSWORD_SHA256", raising=False)
    fake_st = _FakeStreamlit(secrets={"general": {"APP_ACCESS_PASSWORD": "from-secrets"}})
    monkeypatch.setattr(app, "st", fake_st)

    assert app._configured_access_credentials() == ("from-secrets", None)


def test_access_gate_rejects_wrong_password(monkeypatch) -> None:
    monkeypatch.setenv("APP_ACCESS_PASSWORD", "invite-only")
    fake_st = _FakeStreamlit(submitted=True, password_input="wrong")
    monkeypatch.setattr(app, "st", fake_st)

    assert not app._allow_app_entry()
    assert fake_st.errors
    assert app.ACCESS_SESSION_STATE_KEY not in fake_st.session_state


def test_access_gate_accepts_correct_password(monkeypatch) -> None:
    monkeypatch.setenv("APP_ACCESS_PASSWORD", "invite-only")
    fake_st = _FakeStreamlit(submitted=True, password_input="invite-only")
    monkeypatch.setattr(app, "st", fake_st)
    monkeypatch.setattr(app, "_rerun_app", lambda: None)

    assert not app._allow_app_entry()
    assert fake_st.session_state[app.ACCESS_SESSION_STATE_KEY] is True

    assert app._allow_app_entry()
