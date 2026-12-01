"""Konfigurasi akun admin untuk SIMULATOR HARDWARE 3D V 1.0.

Prioritas konfigurasi:
1. Environment variables SIM_ADMIN_USER / SIM_ADMIN_PASSWORD (disarankan untuk hosting).
2. File lokal admin_credentials.json (disertakan dalam paket ZIP dan diabaikan Git).
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Optional, Tuple

BASE_DIR = Path(__file__).resolve().parent.parent


def get_admin_credentials() -> Tuple[Optional[str], Optional[str]]:
    username = os.environ.get("SIM_ADMIN_USER")
    password = os.environ.get("SIM_ADMIN_PASSWORD")

    config_path = BASE_DIR / "admin_credentials.json"
    if (not username or not password) and config_path.exists():
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
            username = username or config.get("username")
            password = password or config.get("password")
        except (OSError, json.JSONDecodeError, AttributeError):
            pass

    return username, password


def get_session_secret() -> str:
    secret = os.environ.get("SIM_SESSION_SECRET")
    if secret:
        return secret
    config_path = BASE_DIR / "admin_credentials.json"
    try:
        config = json.loads(config_path.read_text(encoding="utf-8"))
        secret = config.get("session_secret")
        if secret:
            return str(secret)
    except (OSError, json.JSONDecodeError, AttributeError):
        pass
    # Fallback aman untuk proses lokal; untuk hosting isi SIM_SESSION_SECRET.
    import secrets
    return secrets.token_urlsafe(48)
