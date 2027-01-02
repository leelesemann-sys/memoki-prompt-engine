"""Kartenset-Erzeugung im Hintergrund, unabhängig von der Oberfläche.

Ein CardSet erzeugt seine Bilder in eigenen Threads. Die Oberfläche fragt nur
den Stand ab (revision) und zeigt jedes Bild, sobald es fertig ist.

Wichtig: In den Threads darf nichts von Streamlit aufgerufen werden, deshalb
wird die Sprache übergeben statt über i18n.t() gelesen.
"""

import logging
import threading
import uuid
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from config.settings import IMAGE_WORKERS
from game.card import Card
from game.deck import Deck
from i18n import LANGUAGES
from prompts.math_memory import build_number_prompt, build_real_objects_prompt, build_shapes_prompt
from prompts.pairs_memory import build_pair_object_prompt
from tools import content, image

log = logging.getLogger(__name__)

WAIT, OK, FAILED = "wait", "ok", "failed"


@dataclass(frozen=True)
class SetRequest:
    """Auswahl des Nutzers für ein neues Kartenset."""

    mode: str
    theme: str  # Thema, bei Mathe I die Shape-ID, bei Teekesselchen leer
    style: str
    audience: str
    pairs: int
    lang: str
    title: str  # Anzeigename, z.B. "Strand"
    wish: str = ""


@dataclass
class Slot:
    """Ein zu erzeugendes Bild mit seiner Karte."""

    card: Card
    prompt: str
    state: str = WAIT


def error_key(error: Exception) -> str:
    """Ordnet einen Google-Fehler einem verständlichen Text zu (ui.error.*)."""
    text = str(error).lower()
    if "402" in text:
        return "credit"
    if "spending cap" in text:
        return "limit"
    if "free_tier" in text:
        return "billing"
    if "429" in text:
        return "busy"
    if "404" in text:
        return "model"
    return "general"


def _generate(prompt: str):
    """Erzeugt ein Bild, bei Fehlern mit dem Fallback-Modell."""
    try:
        return image.generate_card_image(prompt)
    except Exception as error:
        log.warning("Hauptmodell fehlgeschlagen, nutze Fallback: %s", error)
        return image.generate_card_image(prompt, use_fast=True)


def plan_cards(req: SetRequest) -> list[tuple[int, str, str]]:
    """Legt alle Motive fest: Liste aus (Paar-Nr., Beschriftung, Bild-Prompt)."""
    theme, style = req.theme, req.style
    if req.wish:
        theme, style = content.interpret_wish(req.wish, req.mode, theme, style)
    text = LANGUAGES[req.lang]
    count, audience = req.pairs, req.audience
    plan = []

    if req.mode == "classic":
        for i, obj in enumerate(content.generate_objects(theme, count, audience, style)):
            plan.append((i, obj, image.build_image_prompt(obj, style, audience)))

    elif req.mode == "paare":
        for i, pair in enumerate(content.load_pairs(theme, count, lang=req.lang)):
            for side in "ab":
                prompt = build_pair_object_prompt(pair[f"{side}_en"], style, audience)
                plan.append((i, pair[f"{side}_label"], prompt))

    elif req.mode == "teekesselchen":
        for i, tk in enumerate(content.load_teekesselchen(count, lang=req.lang)):
            for side in "ab":
                prompt = image.build_image_prompt(tk[f"meaning_{side}"], style, audience)
                plan.append((i, f"{tk['word']} ({tk[f'label_{side}']})", prompt))

    elif req.mode == "mathe_abstrakt":
        shape = content.load_math_shape(theme)
        name = shape.get(f"name_{req.lang}", shape["name_de"])
        for i in range(count):
            num = i + 1
            plan.append((i, text["card.number"].format(num=num),
                         build_number_prompt(num, style, audience, theme=shape["name_en"])))
            plan.append((i, text["card.number_x"].format(num=num, name=name),
                         build_shapes_prompt(num, shape, style, audience)))

    elif req.mode == "mathe_konkret":
        for i, obj in enumerate(content.generate_countable_objects(theme, count, audience)):
            num = i + 1
            plan.append((i, text["card.number"].format(num=num),
                         build_number_prompt(num, style, audience, theme=theme)))
            plan.append((i, text["card.number_x"].format(num=num, name=obj),
                         build_real_objects_prompt(num, obj, style, audience, theme=theme)))

    else:
        raise ValueError(f"Unbekannte Spielart: {req.mode}")

    return plan


class CardSet:
    """Ein Kartenset, das sich im Hintergrund füllt."""

    def __init__(self, req: SetRequest):
        self.id = uuid.uuid4().hex
        self.req = req
        self.total = req.pairs if req.mode == "classic" else req.pairs * 2
        self.slots: list[Slot] = []
        self.revision = 0  # steigt bei jeder sichtbaren Änderung
        self.error: str | None = None  # Fehler, der das ganze Set verhindert
        self.notice: dict | None = None  # Hinweis zu einem einzelnen Bild
        self._cancelled = False
        self._lock = threading.Lock()
        self._deck: Deck | None = None

    # --- Start und Abbruch ---

    def start(self) -> "CardSet":
        threading.Thread(target=self._run, daemon=True).start()
        return self

    def cancel(self) -> None:
        """Startet keine weiteren Bilder. Bereits laufende Aufrufe enden von selbst."""
        self._cancelled = True

    def _run(self) -> None:
        try:
            plan = plan_cards(self.req)
        except Exception as error:
            log.exception("Motive konnten nicht festgelegt werden")
            self._change(error=error_key(error))
            return
        with self._lock:
            self.slots = [Slot(Card(pair, label), prompt) for pair, label, prompt in plan]
            self.total = len(self.slots)
            self.revision += 1

        errors: list[Exception] = []
        with ThreadPoolExecutor(max_workers=IMAGE_WORKERS) as pool:
            if self.req.mode in ("classic", "mathe_konkret") and self.req.lang != "en":
                pool.submit(self._translate)
            for slot in self.slots:
                pool.submit(self._fill, slot, errors)
        if errors and not any(slot.state == OK for slot in self.slots):
            self._change(error=error_key(errors[0]))

    def _fill(self, slot: Slot, errors: list[Exception]) -> None:
        if self._cancelled:
            return
        try:
            slot.card.image = _generate(slot.prompt)
            slot.card.thumbnail_uri  # schon hier verkleinern, nicht beim Anzeigen
            state = OK
        except Exception as error:
            log.warning("Bild fehlgeschlagen (%s): %s", slot.card.label, error)
            errors.append(error)
            state = FAILED
        with self._lock:
            slot.state = state
            self._deck = None
            self.revision += 1

    def _translate(self) -> None:
        """Übersetzt die englischen Motivnamen. Klappt das nicht, bleiben sie englisch."""
        slots = [s for s in self.slots if self.req.mode == "classic" or not s.card.label.startswith("Zahl ")]
        try:
            labels = content.translate_labels([s.card.label for s in slots], self.req.lang)
        except Exception as error:
            log.warning("Motivnamen nicht übersetzt: %s", error)
            return
        with self._lock:
            for slot, label in zip(slots, labels):
                slot.card.label = label
            self._deck = None
            self.revision += 1

    # --- Einzelnes Bild erneuern ---

    def renew(self, index: int) -> None:
        """Erzeugt genau ein Bild neu. Bei einem Fehler bleibt das alte erhalten."""
        with self._lock:
            if not 0 <= index < len(self.slots) or self.slots[index].state == WAIT:
                return
            self.slots[index].state = WAIT
            self.revision += 1
        threading.Thread(target=self._renew, args=(self.slots[index],), daemon=True).start()

    def _renew(self, slot: Slot) -> None:
        old = slot.card
        card, notice = old, None
        try:
            card = Card(old.pair_id, old.label, _generate(slot.prompt))
            card.thumbnail_uri
        except Exception as error:
            log.warning("Bild nicht erneuert (%s): %s", old.label, error)
            card, notice = old, {"id": uuid.uuid4().hex, "error": error_key(error)}
        with self._lock:
            slot.card = card
            slot.state = OK if card.image is not None else FAILED
            self.notice = notice or self.notice
            self._deck = None
            self.revision += 1

    # --- Stand abfragen ---

    def _change(self, error: str) -> None:
        with self._lock:
            self.error = error
            self.revision += 1

    @property
    def working(self) -> bool:
        """Ob sich am Set noch etwas ändern kann."""
        if self._cancelled or self.error:
            return False
        return not self.slots or any(slot.state == WAIT for slot in self.slots)

    def deck(self) -> Deck:
        """Kartendeck für den Download. Beim klassischen Memory jede Karte doppelt."""
        with self._lock:
            if self._deck is None:
                copies = 2 if self.req.mode == "classic" else 1
                self._deck = Deck([slot.card for slot in self.slots for _ in range(copies)])
            return self._deck

    def snapshot(self) -> dict:
        """Stand für die Oberfläche, als JSON-taugliches Dict."""
        with self._lock:
            return {
                "id": self.id,
                "mode": self.req.mode,
                "title": self.req.title,
                "pairs": self.req.pairs,
                "total": self.total,
                "error": self.error,
                "notice": self.notice,
                "cards": [
                    {
                        "pair": slot.card.pair_id,
                        "label": slot.card.label,
                        "state": slot.state,
                        "src": slot.card.thumbnail_uri if slot.card.image is not None else None,
                    }
                    for slot in self.slots
                ],
            }
