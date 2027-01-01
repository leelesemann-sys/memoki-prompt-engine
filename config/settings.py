"""Zentrale Konfiguration für llm-semantic-memory.

Lädt API-Keys und Modell-Einstellungen aus .env-Datei oder Streamlit Secrets.
"""

import os
from dotenv import load_dotenv

load_dotenv()


def _get_secret(key: str, default: str = "") -> str:
    """Liest Secret aus Streamlit Secrets (Cloud) oder .env (lokal)."""
    try:
        import streamlit as st
        return st.secrets.get(key, os.getenv(key, default))
    except Exception:
        return os.getenv(key, default)


# Google AI Studio (Gemini)
GOOGLE_API_KEY = _get_secret("GOOGLE_API_KEY")
GOOGLE_CHAT_MODEL = "gemini-3.5-flash-lite"  # Text-Chat für MEMOKI Agent
GOOGLE_IMAGE_MODEL = "gemini-nano-banana-3"
GOOGLE_IMAGE_MODEL_FAST = "gemini-3.1-flash-lite-image"  # Fallback, falls das Hauptmodell fehlschlägt

# Spielfeld-Defaults
DEFAULT_PAIR_COUNT = 6  # Anzahl Kartenpaare
IMAGE_SIZE = "1024x1024"
IMAGE_WORKERS = 10  # Gleichzeitig erzeugte Bilder pro Kartenset
FLIP_BACK_SECONDS = 2.0  # So lange bleiben zwei nicht passende Karten offen
