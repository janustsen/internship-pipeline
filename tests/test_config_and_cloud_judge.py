from __future__ import annotations

import pytest

from config import Config, ConfigError


def test_missing_required_env_fails_fast(tmp_path, monkeypatch) -> None:
    monkeypatch.delenv("ADZUNA_APP_ID", raising=False)
    monkeypatch.delenv("ADZUNA_APP_KEY", raising=False)

    with pytest.raises(ConfigError, match="ADZUNA_APP_ID"):
        Config.from_env(env_path=tmp_path / ".env", required=("ADZUNA_APP_ID", "ADZUNA_APP_KEY"))
