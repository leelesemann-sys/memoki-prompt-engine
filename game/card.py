"""Card Datenmodell für Memory-Karten."""

import base64
import io
from dataclasses import dataclass
from functools import cached_property

from PIL import Image

THUMBNAIL_SIZE = 400  # Pixel, angezeigt werden die Karten mit max. 140 px Höhe


@dataclass
class Card:
    """Eine einzelne Memory-Karte.

    Attributes:
        pair_id: ID des Kartenpaares (beide Karten eines Paares teilen diese ID).
        label: Beschriftung/Text der Karte (z.B. "5" oder "Katze").
        image: Das generierte Bild (oder None, wenn noch nicht generiert).
        is_revealed: Ob die Karte aktuell aufgedeckt ist.
    """

    pair_id: int
    label: str
    image: Image.Image | None = None
    is_revealed: bool = False

    @cached_property
    def thumbnail_uri(self) -> str:
        """Verkleinertes Bild als data-URI, wird pro Karte nur einmal berechnet.

        Streamlit führt das Skript bei jedem Klick neu aus. Ohne Cache würden
        alle Bilder jedes Mal in voller Größe neu kodiert und übertragen.
        """
        thumb = self.image.convert("RGBA")
        thumb.thumbnail((THUMBNAIL_SIZE, THUMBNAIL_SIZE))
        canvas = Image.new("RGB", thumb.size, "white")
        canvas.paste(thumb, mask=thumb.getchannel("A"))
        buf = io.BytesIO()
        canvas.save(buf, format="JPEG", quality=85)
        return f"data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}"
