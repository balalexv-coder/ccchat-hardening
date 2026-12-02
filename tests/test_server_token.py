"""One subscription for every user, chosen in .env (settings_store.server_oauth_token)."""
from backend import settings_store


def test_server_token_comes_before_the_users_own(tmp_path, monkeypatch):
    f = tmp_path / "token"
    f.write_text("sk-ant-oat01-main\n")
    monkeypatch.setattr(settings_store, "SERVER_TOKEN_FILE", str(f))
    monkeypatch.setattr(settings_store, "get", lambda slug: {"oauth_token": "sk-ant-oat01-own"})
    assert settings_store.get_oauth_token("natalia") == "sk-ant-oat01-main"
    assert settings_store.has_auth("nobody")


def test_without_it_the_users_own_token(tmp_path, monkeypatch):
    monkeypatch.setattr(settings_store, "get", lambda slug: {"oauth_token": "sk-ant-oat01-own"})
    monkeypatch.setattr(settings_store, "SERVER_TOKEN_FILE", "")
    assert settings_store.get_oauth_token("natalia") == "sk-ant-oat01-own"
    monkeypatch.setattr(settings_store, "SERVER_TOKEN_FILE", str(tmp_path / "missing"))
    assert settings_store.get_oauth_token("natalia") == "sk-ant-oat01-own"
    bad = tmp_path / "bad"
    bad.write_text("not a token")
    monkeypatch.setattr(settings_store, "SERVER_TOKEN_FILE", str(bad))
    assert settings_store.get_oauth_token("natalia") == "sk-ant-oat01-own"
