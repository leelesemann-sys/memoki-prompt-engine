"""Baut den Technik-Teil der Hilfe aus den Sprachdateien (i18n).

Das Ergebnis wird beim Serverstart in memoki.js eingesetzt. Die Texte stammen
nur aus dem Projekt und dürfen deshalb einfaches HTML enthalten.
"""

import re

from i18n import LANGUAGES, MODE_DATA
from tools.image import AUDIENCE_MAP, STYLE_MAP

PIPELINE = ["options", "content", "prompt_building", "image_gen", "deck_assembly"]
BOXES = ["frontend", "agent", "generators", "prompts", "game_engine", "knowledge"]
MODELS = ["chat", "image", "fallback"]
MODES = ["classic", "paare", "teekesselchen", "mathe_abstrakt", "mathe_konkret"]
FREE_STYLES = [
    ("van Gogh", "van Gogh post-impressionist style, thick swirling brushstrokes, bold vivid colors"),
    ("Bauhaus", "Bauhaus geometric style, primary colors, functional minimalism"),
    ("Jugendstil", "Art Nouveau ornamental style, flowing organic lines, floral patterns"),
]


def _text(source: str) -> str:
    """Absätze, **fett** und *kursiv* in HTML."""
    source = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", source)
    source = re.sub(r"\*(.+?)\*", r"<em>\1</em>", source)
    return "".join(f"<p>{part}</p>" for part in source.split("\n\n"))


def _steps(items) -> str:
    rows = "".join(f"<li><b>{re.sub(r'^[0-9]+[.] ', '', title)}</b> {text}</li>" for title, text in items)
    return f"<ol>{rows}</ol>"


def _terms(items) -> str:
    """Liste aus Begriff und Erklärung. Nimmt Paare oder "<b>Begriff</b> &mdash; Text"."""
    rows = ""
    for item in items:
        term, text = item.split(" &mdash; ", 1) if isinstance(item, str) else item
        rows += f"<div><dt>{term.replace('<b>', '').replace('</b>', '')}</dt><dd>{text}</dd></div>"
    return f"<dl>{rows}</dl>"


def _section(title: str, body: str) -> str:
    return f"<section><h3>{title}</h3>{body}</section>"


def topics(lang: str) -> list[dict]:
    """Alle Technik-Themen einer Sprache: id, label, html."""
    texts = LANGUAGES[lang]

    def tx(key):
        return texts[f"hiw.{key}"]

    architecture = (
        _text(tx("arch.intro"))
        + _section(tx("arch.pipeline_title"), _steps(
            (tx(f"arch.pipeline.{k}"), tx(f"arch.pipeline.{k}_desc")) for k in PIPELINE))
        + _section(tx("arch.models_title"), _terms(
            (tx(f"arch.model.{k}"), tx(f"arch.model.{k}_desc")) for k in MODELS))
        + _section(tx("arch.structure_title"), _terms(
            (tx(f"arch.box.{k}"), tx(f"arch.box.{k}_desc")) for k in BOXES))
    )
    styles = (
        _text(tx("style.hybrid_desc"))
        + _text(tx("style.how_it_works"))
        + _section(tx("style.predefined_title"), _terms(
            (f"<code>{k}</code>", v) for k, v in STYLE_MAP.items()))
        + _section(tx("style.freetext_title"), _text(tx("style.freetext_desc")) + _terms(
            (wish, f"<code>{prompt}</code>") for wish, prompt in FREE_STYLES))
        + _section(tx("style.audience_title"), _text(tx("style.audience_desc")) + _terms(
            (texts[f"ui.audience.{k}"], f"<code>{v}</code>") for k, v in AUDIENCE_MAP.items()))
        + _section(tx("mode.learnings_title"), _terms(tx("style.learnings")))
    )

    def doc(key):
        data = MODE_DATA[lang][key]
        return (
            _text(data["what"])
            + _section(tx("mode.how_title"), _steps(data["how"]))
            + _section(tx(f"mode.details_{'i18n' if key == 'i18n' else 'prompts'}"), _terms(data["prompt_engineering"]))
            + _section(tx("mode.challenges_title"), _terms(data["challenges"]))
            + _section(tx("mode.learnings_title"), _terms(data["learnings"]))
        )

    return [
        {"id": "architecture", "label": tx("arch.header"), "html": architecture},
        *({"id": m, "label": texts[f"ui.mode.{m}"], "html": doc(m)} for m in MODES),
        {"id": "style", "label": tx("style.header"), "html": styles},
        {"id": "i18n", "label": tx("i18n.header"), "html": doc("i18n")},
    ]
