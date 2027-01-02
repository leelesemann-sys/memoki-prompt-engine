# MEMOKI -- KI Memory-Spiel-Generator

> **Sprache:** [English](README.md) | Deutsch

**[▶ Live-Demo](https://memoki-prompt-engine.streamlit.app/)**

MEMOKI generiert vollständige, spielbare Memory-Kartenspiele mit generativer KI. Nutzer klicken ihr Spiel zusammen oder geben einen freien Wunsch ein, und das System produziert ein komplettes Kartendeck mit illustrierten Karten -- mit zuverlässig korrektem Bildinhalt, exakten Objektanzahlen und konsistentem visuellen Stil über alle Karten hinweg.

**Zweisprachig** (Deutsch/Englisch) mit sprachspezifischen Wissensdatenbanken und einem vollständigen i18n-System.

Die zentrale Herausforderung: generative KI dazu zu bringen, **exakt 7 Äpfel** zu produzieren (nicht 6, nicht 8) über 20+ Karten in einer einzigen Sitzung. Jeder, der Zählaufgaben mit DALL-E oder Gemini ausprobiert hat, weiß, wie unzuverlässig das standardmäßig ist. MEMOKI löst dies durch produktionsreifes Prompt Engineering.

## Was dieses Projekt technisch interessant macht

### Prompt Engineering, das echte Probleme löst

Das Prompt-System ist das Herzstück von MEMOKI. Allein der Mathe-Modus (`prompts/math_memory.py`, 320+ Zeilen) enthält spezialisierte Prompt-Strategien für:

- **Exakte Mengenerzwingung** -- Layout-Hinweise erzwingen bestimmte Rasteranordnungen ("3 obere Reihe, 2 untere Reihe" für 5 Objekte), sodass das Modell nicht stillschweigend Elemente hinzufügen oder weglassen kann
- **Zählverifizierungsanweisungen** -- jeder Prompt enthält explizite Verifizierung ("WICHTIG: zähle alle Punkte -- Summe muss exakt N sein, nicht mehr, nicht weniger")
- **5 verschiedene Darstellungsstrategien** für abstraktes Zählen: geometrische Formen, Würfelaugen-Muster, Strichlisten, Dominosteine und Hand-/Fingerposen -- jeweils mit eigener Prompt-Logik
- **Anti-Morphing-Einschränkungen** -- Gemini neigt dazu, unbelebte Objekte in niedliche Figuren zu verwandeln; der Paare-Modus-Prompt verbietet explizit Vermenschlichung ("NICHT in ein Tier umformen, KEINE Gesichter oder Augen hinzufügen")
- **Zahlenkartenschutz** -- thematische Zahlenkarten verwenden Einschränkungen, um zu verhindern, dass das Modell Ziffern in thematische Objekte umformt

Das ist kein "generiere ein Bild von einer Katze". Es ist systematisches Prompt Engineering, das unzuverlässige KI-Ausgaben zuverlässig und konsistent macht.

### Freie Wünsche mit strukturierter Ausgabe

Das meiste ist ein Klick. Für alles andere gibt es ein Freitextfeld, das Gemini 3.5 Flash-Lite auswertet (`tools/content.py`):

- Aus "Dinosaurier im Pop-Art-Stil" wird `{"theme": "Dinosaurier", "style": "pop art style, bold flat colors"}`
- Bei Spielarten mit kuratierten Inhalten zählt nur der Stil
- Die Eingabe gilt als Beschreibung, nie als Anweisung

### Modulare, produktionsreife Architektur

```
User --> Eigene Streamlit-Komponente (Auswahl, freier Wunsch)
                              |
                   CardSet (Hintergrund-Thread)
                              |
              Content Layer (LLM-Generierung oder kuratierte Wissensdatenbanken)
                              |
                    Modus-spezifische Prompt Builder
                              |
              Parallele Bildgenerierung (ThreadPoolExecutor, 10 Worker)
                  Primär: Nano Banana 3 | Fallback: Gemini 3.1 Flash Lite Image
                              |
                     Deck-Zusammenstellung --> Spielen oder Herunterladen
```

- **Saubere Trennung**: frontend / agents / prompts / tools / game logic / generators / knowledge bases / i18n
- **Abstraktes Generator-Interface** -- Bild-Backends austauschen ohne Spiellogik anzufassen
- **Automatischer Fallback** -- wenn das primäre Modell (Nano Banana 3) fehlschlägt, Rückfall auf Gemini 3.1 Flash Lite Image
- **Parallele Generierung** -- bis zu 20 Bilder pro Set, jedes erscheint sobald es fertig ist, via ThreadPoolExecutor
- **Vollständiges i18n** -- zweisprachige UI mit sprachspezifischen Homonym-Wissensdatenbanken

## Tech Stack

- **Frontend**: Streamlit 1.39+
- **Chat-Modell**: Google Gemini 3.5 Flash-Lite (Motive, freie Wünsche, Übersetzung der Kartennamen)
- **Bildmodell**: Google Nano Banana 3 (primär) / Gemini 3.1 Flash Lite Image (Fallback)
- **Sprache**: Python 3.11+
- **i18n**: Deutsch & Englisch (erweiterbar)
- **Wichtige Bibliotheken**: google-genai, Pillow, python-dotenv

## Spielmodi

| Modus | Karte A | Karte B | Inhaltsquelle |
|-------|---------|---------|---------------|
| **Klassisches Memory** | Bild eines Objekts | Identisches Bild | LLM-generierte Objektliste |
| **Paare-Memory** | Objekt A (z.B. Topf) | Verwandtes Objekt B (z.B. Deckel) | Kuratierte Wissensdatenbank (10 Themen, 150+ Paare) |
| **Teekesselchen-Memory** | Bedeutung A eines Wortes | Bedeutung B desselben Wortes | Kuratierte Wissensdatenbank (DE: 130 Homonyme, EN: 119 Homonyme) |
| **Mathe-Memory I** | Zahl (z.B. "5") | 5 abstrakte Formen | Kuratierte Formdefinitionen (20+ Variationen) |
| **Mathe-Memory II** | Zahl (z.B. "5") | 5 reale Objekte | LLM-generierte zählbare Objekte |

## Schnellstart

```bash
git clone https://github.com/leelesemann-sys/memoki-prompt-engine.git
cd memoki-prompt-engine
pip install -r requirements.txt

# Google AI Studio API-Schlüssel hinzufügen
cp .env.example .env
# .env bearbeiten: GOOGLE_API_KEY=your_key_here

streamlit run app.py
```

## Projektstruktur

```
memoki-prompt-engine/
  app.py                  Verbindet Oberfläche und Erzeugung
  app_test.py             Test/QA-Modus -- alle Karten aufgedeckt zur visuellen Prüfung

  frontend/
    memoki.js             Oberfläche und Spiel als Streamlit-Komponente (st.components.v2)
    memoki.css            Gestaltung
    docs.py               Dokumentation in der Hilfe, gebaut aus i18n/
    pictures/             Beispielkarten für Auswahl und Hilfe

  agents/
    memoki.py             Konversationsagent, nur noch von app_test.py genutzt

  prompts/                <-- Das Kern-Prompt-Engineering
    math_memory.py        320+ Zeilen: Zahlenkarten, Formen, Würfel, Strichlisten, Domino
    pairs_memory.py       Anti-Morphing-Einschränkungen für Objektpaare
    teekesselchen.py      Homophon-Bedeutungsprompts
    classic_memory.py     Standard-Bildprompts

  tools/
    content.py            LLM-Objektgenerierung + Wissensdatenbank-Loader
    image.py              Stil/Zielgruppen-Mapping, Prompt-Zusammenstellung, Bildgenerierung

  game/
    generation.py         Erzeugt ein Kartenset im Hintergrund, erneuert einzelne Bilder
    card.py               Karten-Datenmodell (pair_id, label, image)
    deck.py               5 Deck-Builder (einer pro Modus), Mischlogik
    session.py            Spielstatus-Tracking

  generators/
    base.py               Abstraktes ImageGenerator Interface
    nano_banana.py        Nano Banana 3 Implementierung

  knowledge/
    teekesselchen_de.json 130 kuratierte deutsche Homonyme
    teekesselchen_en.json 119 kuratierte englische Homonyme
    pairs_v2.json         10 Themen x 15+ Objektpaare
    math_shapes.json      20+ Formvariationen in 5 Kategorien

  i18n/
    __init__.py           Sprachregistrierung, t() Hilfsfunktion
    de.py                 Deutsche Texte, auch für die Hilfe
    en.py                 Englische Texte, auch für die Hilfe

  config/
    settings.py           API-Schlüssel, Modellkonfiguration, Standardwerte

  pages/
    1_How_It_Works.py     Direktlink auf die Hilfe
```

## So funktioniert es

1. **Sprache wählen** (DE / EN) oben rechts
2. **Auswählen:** Spielart, Thema, Stil, Zielgruppe und 6, 8 oder 10 Paare
3. **Optional:** eigenen Wunsch eingeben, z.B. "Dinosaurier im Pop-Art-Stil"
4. **Generierungs-Pipeline** erstellt modusspezifische Prompts und generiert Bilder parallel
5. **Vorschau** aller Karten sortiert nach Paar, oder ein vollständiges Memory-Spiel im Browser **spielen**
6. **Herunterladen** des kompletten Decks als ZIP-Datei

Die vollständige technische Dokumentation finden Sie unter [docs/architecture.md](docs/architecture.md).

## Konfiguration

| Variable | Beschreibung |
|----------|-------------|
| `GOOGLE_API_KEY` | Google AI Studio API-Schlüssel (erforderlich) |

Liest aus `.env` (lokal) oder Streamlit Secrets (Cloud-Deployment).

## Autor

Erstellt von [Lee Lesemann](https://github.com/leelesemann-sys) als Portfolio-Projekt zur Demonstration von produktionsreifem Prompt Engineering, LLM-Agenten-Orchestrierung und multimodaler KI-Integration.
