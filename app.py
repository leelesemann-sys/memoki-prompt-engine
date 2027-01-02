"""MEMOKI – AI Memory Game Maker.

Die Oberfläche ist eine eigene Streamlit-Komponente (frontend/memoki.js).
Dieses Skript liefert ihr Texte, Auswahlmöglichkeiten und den Stand des
Kartensets und reagiert auf ihre Ereignisse. Die Bilder entstehen im
Hintergrund (game/generation.py), das Spiel selbst läuft im Browser.
"""

import base64
import json
from pathlib import Path

import streamlit as st

from frontend.docs import documentation
from game.generation import CardSet, SetRequest
from i18n import LANGUAGES, get_lang, set_lang, t
from tools.content import load_pairs_themes

FRONTEND = Path(__file__).parent / "frontend"
POLL_SECONDS = 0.7  # so oft wird nach fertigen Bildern gesehen
MAX_WISH = 200

STYLES = ["cartoon", "photorealistic", "watercolor"]
AUDIENCES = ["children", "teenagers", "adults"]
PAIR_COUNTS = [6, 8, 10]
SHAPES = ["circles", "stars", "hearts", "dice", "fingers", "surprise"]

st.set_page_config(
    page_title="MEMOKI",
    page_icon="🎴",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Die Komponente füllt die ganze Seite, Streamlits eigener Rahmen entfällt.
# Der ZIP-Knopf bleibt unsichtbar im Dokument, die Komponente klickt ihn an.
st.html("""
<style>
    [data-testid="stHeader"], [data-testid="stSidebar"],
    [data-testid="stSidebarCollapsedControl"], [data-testid="stExpandSidebarButton"] { display: none !important; }
    [data-testid="stMainBlockContainer"] { padding: 0 !important; max-width: none !important; }
    [data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap: 0 !important; }
    .stApp { background: #edf3f3; }
    .st-key-zip { position: absolute; width: 1px; height: 1px; overflow: hidden; opacity: 0; }
</style>
""")


@st.cache_resource
def _component():
    """Registriert die Oberfläche einmal pro Serverstart."""
    pictures = {
        path.stem: f"data:image/webp;base64,{base64.b64encode(path.read_bytes()).decode()}"
        for path in (FRONTEND / "pictures").glob("*.webp")
    }
    js = (FRONTEND / "memoki.js").read_text(encoding="utf-8")
    return st.components.v2.component(
        "memoki",
        html='<div class="root"></div>',
        css=(FRONTEND / "memoki.css").read_text(encoding="utf-8"),
        js=js.replace("'__PICTURES__'", json.dumps(pictures))
        .replace("'__DOCS__'", json.dumps({lang: documentation(lang) for lang in LANGUAGES})),
    )


def _options(prefix: str, ids: list[str]) -> list[dict]:
    return [{"id": i, "label": t(f"ui.{prefix}.{i}")} for i in ids]


def _modes() -> list[dict]:
    """Spielarten mit ihren Themen in der aktuellen Sprache."""
    def mode(mode_id, theme_title, themes, free_theme=False, **look):
        return {
            "id": mode_id,
            "name": t(f"ui.mode.{mode_id}"),
            "desc": t(f"ui.mode.{mode_id}.desc"),
            "themeTitle": t(f"ui.{theme_title}"),
            "themes": themes,
            "freeTheme": free_theme,
            **look,
        }

    # Die Reihenfolge ist in beiden Sprachen gleich, der deutsche Name dient als ID
    pair_themes = [
        {"id": de, "label": label}
        for de, label in zip(load_pairs_themes("de"), load_pairs_themes(get_lang()))
    ]
    return [
        mode("classic", "theme", _options("theme", ["beach", "animals", "food", "music", "tech"]),
             free_theme=True, a="ball", b="ball"),
        mode("paare", "theme", pair_themes, a="trommel", b="stock"),
        mode("teekesselchen", "words", [], a="chip1", b="chip2"),
        mode("mathe_abstrakt", "symbol", _options("shape", SHAPES), a="kreise", digit="11"),
        mode("mathe_konkret", "theme", _options("theme", ["food", "sports", "toys"]),
             free_theme=True, a="aepfel", digit="7"),
    ]


def _build_request(event: dict) -> SetRequest | None:
    """Prüft die Auswahl aus dem Browser. Nur angebotene Werte sind erlaubt."""
    mode = next((m for m in _modes() if m["id"] == event.get("mode")), None)
    if (
        mode is None
        or event.get("style") not in STYLES
        or event.get("audience") not in AUDIENCES
        or event.get("pairs") not in PAIR_COUNTS
    ):
        return None
    theme = next((x for x in mode["themes"] if x["id"] == event.get("theme")), None)
    if mode["themes"] and theme is None:
        return None
    wish = str(event.get("wish") or "").strip()[:MAX_WISH]
    label = theme["label"] if theme else ""
    return SetRequest(
        mode=mode["id"],
        # Freie Themen gehen als Wort an das Chat-Modell, feste als ID an die Wissensbasis
        theme=label if mode["freeTheme"] else (theme["id"] if theme else ""),
        style=event["style"],
        audience=event["audience"],
        pairs=event["pairs"],
        lang=get_lang(),
        title=wish or label or mode["name"],
        wish=wish,
    )


def _on_event():
    """Callback: Ereignis aus der Oberfläche verarbeiten."""
    event = st.session_state.memoki.get("event")
    if not isinstance(event, dict):
        return
    card_set: CardSet | None = st.session_state.get("card_set")
    kind = event.get("type")

    if kind == "generate":
        request = _build_request(event)
        if request:
            if card_set:
                card_set.cancel()
            st.session_state.card_set = CardSet(request).start()
    elif kind == "cancel" and card_set:
        card_set.cancel()
        st.session_state.card_set = None
    elif kind == "renew" and card_set and isinstance(event.get("index"), int):
        card_set.renew(event["index"])
    elif kind == "lang" and event.get("lang") in LANGUAGES:
        set_lang(event["lang"])


card_set: CardSet | None = st.session_state.get("card_set")
# Vor dem Zeichnen merken: Was danach fertig wird, holt die nächste Abfrage
working = card_set is not None and card_set.working
revision = card_set.revision if card_set else 0

_component()(
    key="memoki",
    data={
        "lang": get_lang(),
        "texts": {
            key.removeprefix("ui."): text
            for key, text in LANGUAGES[get_lang()].items() if key.startswith("ui.")
        },
        "modes": _modes(),
        "styles": _options("style", STYLES),
        "audiences": _options("audience", AUDIENCES),
        "pairs": PAIR_COUNTS,
        "start": st.session_state.get("start_view"),  # "help" beim Direktlink auf die Hilfe
        "set": card_set.snapshot() if card_set else None,
    },
    on_event_change=_on_event,
)

if card_set and card_set.slots and not card_set.error:
    st.download_button(
        "ZIP",
        data=lambda: card_set.deck().to_zip(),  # wird erst beim Klick erzeugt
        file_name=t("btn.download_filename"),
        mime="application/zip",
        on_click="ignore",
        key="zip",
    )


@st.fragment(run_every=POLL_SECONDS)
def _watch():
    """Lädt die Seite nur neu, wenn wirklich ein Bild dazugekommen ist."""
    if card_set.revision != revision:
        st.rerun()


if working:
    _watch()
