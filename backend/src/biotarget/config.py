from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def _positive_int(name: str, default: int) -> int:
    try:
        value = int(os.getenv(name, str(default)))
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer") from exc
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


def _positive_float(name: str, default: float) -> float:
    try:
        value = float(os.getenv(name, str(default)))
    except ValueError as exc:
        raise ValueError(f"{name} must be numeric") from exc
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value


@dataclass(frozen=True, slots=True)
class Settings:
    database_url: str
    opentargets_graphql_url: str
    chembl_base_url: str
    request_timeout_seconds: float
    default_page_size: int
    max_page_size: int
    cors_origins: tuple[str, ...]
    log_level: str

    @classmethod
    def from_env(cls) -> "Settings":
        try:
            from dotenv import load_dotenv
            load_dotenv()
        except ImportError:
            pass
        origins = tuple(x.strip() for x in os.getenv("BIOTARGET_CORS_ORIGINS", "http://localhost:5173").split(",") if x.strip())
        max_page = _positive_int("BIOTARGET_MAX_PAGE_SIZE", 100)
        default_page = _positive_int("BIOTARGET_DEFAULT_PAGE_SIZE", 20)
        if default_page > max_page:
            raise ValueError("BIOTARGET_DEFAULT_PAGE_SIZE cannot exceed BIOTARGET_MAX_PAGE_SIZE")
        return cls(
            database_url=os.getenv("BIOTARGET_DATABASE_URL", "sqlite:///./data/biotarget.db"),
            opentargets_graphql_url=os.getenv("BIOTARGET_OPENTARGETS_GRAPHQL_URL", "https://api.platform.opentargets.org/graphql"),
            chembl_base_url=os.getenv("BIOTARGET_CHEMBL_BASE_URL", "https://www.ebi.ac.uk/chembl/api/data").rstrip("/"),
            request_timeout_seconds=_positive_float("BIOTARGET_REQUEST_TIMEOUT_SECONDS", 20.0),
            default_page_size=default_page,
            max_page_size=max_page,
            cors_origins=origins,
            log_level=os.getenv("BIOTARGET_LOG_LEVEL", "INFO").upper(),
        )

    @property
    def sqlite_path(self) -> Path:
        prefix = "sqlite:///"
        if not self.database_url.startswith(prefix):
            raise ValueError("This release supports SQLite database URLs only")
        return Path(self.database_url[len(prefix):]).expanduser()
