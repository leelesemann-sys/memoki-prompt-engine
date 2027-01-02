"""Baut die Dokumentation in der Hilfe aus den Sprachdateien (i18n).

Das Ergebnis wird beim Serverstart in memoki.js eingesetzt. Die Texte stammen
nur aus dem Projekt und dürfen deshalb einfaches HTML enthalten.
"""

import re

from i18n import LANGUAGES, MODE_DATA

TECH = ["Streamlit", "Gemini 3.5 Flash-Lite", "Nano Banana 3", "Python 3.11+", "Prompt Engineering"]
FACTS = [("5", "modes"), ("10+", "styles"), ("3", "models"), ("3", "knowledge")]
PIPELINE = ["chat_agent", "content", "prompt_building", "image_gen", "deck_assembly"]
BOXES = ["frontend", "agent", "generators", "prompts", "game_engine", "knowledge"]
MODES = ["classic", "paare", "teekesselchen", "mathe_abstrakt", "mathe_konkret"]
STYLES = {
    "cartoon": "Bold outlines, vibrant colors, Disney-Pixar inspired",
    "photorealistic": "High detail, professional photography, soft studio lighting",
    "watercolor": "Soft edges, pastel colors, artistic",
    "minimalist": "Simple shapes, flat design, limited color palette",
    "artistic": "Painterly, impressionist style, soft brushstrokes",
    "black-and-white": "Grayscale, monochrome, pencil sketch style",
    "pencil": "Hand-sketched, graphite on paper",
    "retro": "Vintage style, muted warm tones, 1970s aesthetic",
    "pixel": "8-bit retro game aesthetic, blocky shapes",
    "comic": "Bold ink outlines, halftone dots, dynamic",
}
AUDIENCES = {
    "children": "cute, friendly, rounded shapes, bright cheerful colors",
    "teenagers": "cool, modern, dynamic, trendy aesthetic",
    "adults": "sophisticated, elegant, refined details",
}
FREE_STYLES = [
    ("van Gogh", "van Gogh post-impressionist style, thick swirling brushstrokes, bold vivid colors"),
    ("Bauhaus", "Bauhaus geometric style, primary colors, functional minimalism"),
    ("Jugendstil", "Art Nouveau ornamental style, flowing organic lines, floral patterns"),
]
STYLE_LEARNINGS = {
    "de": [
        "<b>Hybrides System ist optimal</b> &mdash; Vordefinierte Stile garantieren Qualität, "
        "Freitext ermöglicht Kreativität.",
        "<b>Stil-Konsistenz über Karten</b> &mdash; Der Stil-Prompt muss stark genug sein, "
        "um über 10-20 verschiedene Motive hinweg einen einheitlichen Look zu erzeugen.",
        "<b>Zielgruppe beeinflusst alles</b> &mdash; Nicht nur Farben ändern sich, "
        "sondern auch Formen (runder für Kinder) und Details (feiner für Erwachsene).",
    ],
    "en": [
        "<b>Hybrid system is optimal</b> &mdash; Predefined styles guarantee quality, "
        "free text enables creativity.",
        "<b>Style consistency across cards</b> &mdash; The style prompt must be strong enough "
        "to maintain a consistent look across 10-20 different subjects.",
        "<b>Audience affects everything</b> &mdash; Not just colors change, "
        "but also shapes (rounder for kids) and details (finer for adults).",
    ],
}


def _title(text: str) -> str:
    """Überschrift ohne Symbol am Anfang und ohne Markdown-Sternchen."""
    return re.sub(r"^\W+", "", text).rstrip("*:")


def _text(source: str) -> str:
    """Absätze, **fett** und *kursiv* in HTML."""
    source = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", source)
    source = re.sub(r"\*(.+?)\*", r"<em>\1</em>", source)
    return "".join(f"<p>{part}</p>" for part in source.split("\n\n"))


def _steps(items) -> str:
    """Nummerierte Schritte. Die Nummer setzt die Liste, nicht der Text."""
    rows = "".join(f"<li><b>{re.sub(r'^[0-9]+[.] ', '', title)}</b> {text}</li>" for title, text in items)
    return f"<ol>{rows}</ol>"


def _terms(items) -> str:
    """Begriff und Erklärung. Nimmt Paare oder "<b>Begriff</b> &mdash; Text"."""
    rows = ""
    for item in items:
        term, text = item.split(" &mdash; ", 1) if isinstance(item, str) else item
        rows += f"<div><dt>{re.sub('</?b>', '', term)}</dt><dd>{text}</dd></div>"
    return f"<dl>{rows}</dl>"


def _table(markdown: str) -> str:
    head, _, *rows = [
        [cell.strip() for cell in line.strip("|").split("|")] for line in markdown.strip().splitlines()
    ]
    header = "".join(f"<th>{cell}</th>" for cell in head)
    body = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows)
    return f'<div class="scroll"><table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table></div>'


def _section(title: str, body: str) -> str:
    return f"<section><h3>{_title(title)}</h3>{body}</section>"


def _page(title: str, lead: str, body: str) -> str:
    return f'<h2>{_title(title)}</h2><p class="lead">{lead}</p>{body}'


def documentation(lang: str) -> dict:
    """Die ganze Dokumentation einer Sprache: Themen (id, label, html) und Fußzeile."""
    texts = LANGUAGES[lang]

    def tx(key, **values):
        return texts[f"hiw.{key}"].format(**values) if values else texts[f"hiw.{key}"]

    facts = "".join(f"<div><b>{n}</b>{tx(f'arch.kpi.{key}')}</div>" for n, key in FACTS)
    architecture = _page(
        tx("arch.header"),
        tx("arch.subheader"),
        '<ul class="tags">' + "".join(f"<li>{name}</li>" for name in TECH) + "</ul>"
        + _section(tx("arch.kpi_title"), f'<div class="facts">{facts}</div>')
        + _section(tx("arch.pipeline_title"), _steps(
            (_title(tx(f"arch.pipeline.{k}")), tx(f"arch.pipeline.{k}_desc")) for k in PIPELINE))
        + _section(tx("arch.structure_title"), _terms(
            (_title(tx(f"arch.box.{k}")), tx(f"arch.box.{k}_desc")) for k in BOXES))
        + _section(tx("arch.models_title"), _table(tx("arch.models_table"))),
    )

    free_styles = [
        (tx("style.user_says", input=wish), tx("style.prompt_becomes", output=prompt))
        for wish, prompt in FREE_STYLES
    ]
    style = _page(
        tx("style.header"),
        tx("style.subheader"),
        _section(tx("style.hybrid_title"), _text(tx("style.hybrid_desc")) + _text(tx("style.how_it_works")))
        + _section(tx("style.predefined_title"), _terms((f"<code>{k}</code>", v) for k, v in STYLES.items()))
        + _section(tx("style.audience_title"), _text(tx("style.audience_desc")) + _terms(
            (f"{tx(f'style.audience.{k}')} (<code>{k}</code>)", f"<em>{v}</em>") for k, v in AUDIENCES.items()))
        + _section(tx("style.freetext_title"), _text(tx("style.freetext_desc")) + _terms(free_styles))
        + _section(tx("style.learnings_title"), _terms(STYLE_LEARNINGS[lang])),
    )

    def mode(key):
        data = MODE_DATA[lang][key]
        return _page(
            data["title"],
            tx("mode.subheader"),
            _section(tx("mode.what_title"), _text(data["what"]))
            + _section(tx("mode.how_title"), _steps(data["how"]))
            + _section(tx("mode.pe_title"), _terms(data["prompt_engineering"]))
            + _section(tx("mode.challenges_title"), _terms(data["challenges"]))
            + _section(tx("mode.learnings_title"), _terms(data["learnings"])),
        )

    pages = {"architecture": architecture, **{m: mode(m) for m in MODES}, "style": style, "i18n": mode("i18n")}
    return {
        "topics": [{"id": k, "label": _title(tx(f"nav.{k}")), "html": html} for k, html in pages.items()],
        "footer": tx("footer"),
    }
