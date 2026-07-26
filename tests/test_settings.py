from app.core.config import Settings


def test_cors_accepts_comma_separated_origins() -> None:
    settings = Settings(
        _env_file=None,
        cors_allow_origins="http://localhost:3000,http://localhost:5173",
    )
    assert settings.cors_allow_origins == [
        "http://localhost:3000",
        "http://localhost:5173",
    ]


def test_cors_accepts_json_array() -> None:
    settings = Settings(
        _env_file=None,
        cors_allow_origins='["http://localhost:3000","http://localhost:5173"]',
    )
    assert settings.cors_allow_origins == [
        "http://localhost:3000",
        "http://localhost:5173",
    ]


def test_cors_accepts_wildcard() -> None:
    settings = Settings(_env_file=None, cors_allow_origins="*")
    assert settings.cors_allow_origins == ["*"]
