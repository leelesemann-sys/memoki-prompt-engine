"""MEMOKI -- English strings."""

# ============================================================================
# Flat strings for t() lookups
# ============================================================================

STRINGS: dict = {

    # ── Interface (frontend/memoki.js) ──
    "ui.title": "What kind of memory game would you like?",
    "ui.steps": "Steps",
    "ui.step.create": "Create",
    "ui.step.cards": "Cards",
    "ui.step.play": "Play",
    "ui.help": "How it works",
    "ui.help_short": "Help",
    "ui.help.guide": "Guide",
    "ui.help.tech": "Technology",
    "ui.help.back": "Back",
    "ui.help.topics": "Topics",
    "ui.help.guide_title": "How it works",
    "ui.help.guide_lead": "Your own memory game in three steps.",
    "ui.help.tech_title": "The technology behind it",
    "ui.help.tech_lead": "How MEMOKI is built and what we learned along the way.",
    "ui.help.create": "Choose game type, theme, style, audience and 6, 8 or 10 pairs. For your own ideas there is a free-text field.",
    "ui.help.cards": "Each picture appears as soon as it is done. If you don’t like one, create just that one again.",
    "ui.help.play": "Turn over two cards. If they match, they stay open. If not, they turn back after two seconds.",
    "ui.help.modes": "The five game types",
    "ui.help.try": "Try it",
    "ui.help.try_label": "Try {mode}",
    "ui.help.mode.classic": "Find two identical pictures. The familiar game, even for the youngest.",
    "ui.help.mode.paare": "Find what belongs together: the drum and the drumstick.",
    "ui.help.mode.teekesselchen": "Find two pictures for the same word: the chip in a computer and the chip from a bag.",
    "ui.help.mode.mathe_abstrakt": "Count circles, stars or dice pips and find the matching number.",
    "ui.help.mode.mathe_konkret": "Count real things and find the matching number: seven apples and the 7.",
    "ui.help.faq": "Good to know",
    "ui.help.faq.time": "How long does a set take?",
    "ui.help.faq.time_answer": "Usually 10 to 30 seconds. “Classic” is the fastest because each pair needs only one picture.",
    "ui.help.faq.wish": "What can I ask for?",
    "ui.help.faq.wish_answer": "Theme and style in “Classic” and “Number & quantity”, for example dinosaurs in pop art style. In the other game types the motifs are fixed, so your idea only changes the style.",
    "ui.help.faq.print": "Can I print the cards?",
    "ui.help.faq.print_answer": "Yes. “Download (ZIP)” saves all cards as separate square pictures (PNG).",
    "ui.help.faq.keep": "Is my set saved?",
    "ui.help.faq.keep_answer": "No. It is gone when you reload or close the page or create a new set. Download it first.",
    "ui.help.faq.missing": "What if a picture is missing?",
    "ui.help.faq.missing_answer": "This happens when Google is overloaded. Use the arrow symbol below the card to create it again.",
    "ui.help.faq.cancel": "What happens when I cancel?",
    "ui.help.faq.cancel_answer": "No further pictures are started. Those already in progress still cost money.",
    "ui.switch_lang": "Language: English. Switch to German",
    "ui.mode": "Game type",
    "ui.style": "Style",
    "ui.audience": "Who is it for?",
    "ui.pairs": "Pairs",
    "ui.mode.classic": "Classic",
    "ui.mode.classic.desc": "The same picture twice",
    "ui.mode.paare": "Pairs",
    "ui.mode.paare.desc": "Things that belong together",
    "ui.mode.teekesselchen": "Homonyms",
    "ui.mode.teekesselchen.desc": "One word, two pictures",
    "ui.mode.mathe_abstrakt": "Number & symbol",
    "ui.mode.mathe_abstrakt.desc": "Maths with shapes",
    "ui.mode.mathe_konkret": "Number & quantity",
    "ui.mode.mathe_konkret.desc": "Maths with objects",
    "ui.theme": "Theme",
    "ui.words": "Words",
    "ui.symbol": "Symbol",
    "ui.no_theme": "Memoki picks the words from its homonym collection.",
    "ui.theme.beach": "Beach",
    "ui.theme.animals": "Animals",
    "ui.theme.food": "Food",
    "ui.theme.music": "Music",
    "ui.theme.tech": "Technology",
    "ui.theme.sports": "Sports",
    "ui.theme.toys": "Toys",
    "ui.shape.circles": "Circles",
    "ui.shape.stars": "Stars",
    "ui.shape.hearts": "Hearts",
    "ui.shape.dice": "Dice",
    "ui.shape.fingers": "Fingers",
    "ui.shape.surprise": "Surprise",
    "ui.style.cartoon": "Cartoon",
    "ui.style.photorealistic": "Photo",
    "ui.style.watercolor": "Watercolour",
    "ui.audience.children": "Children",
    "ui.audience.teenagers": "Teenagers",
    "ui.audience.adults": "Adults",
    "ui.wish": "Your own idea",
    "ui.optional": "(optional)",
    "ui.wish_hint": "For example: dinosaurs in pop art style",
    "ui.wish_hint_style": "For example: in pop art style",
    "ui.your_set": "Your set",
    "ui.summary": "{pairs} pairs, {style} style, for {audience}",
    "ui.your_wish": "Your idea: {wish}",
    "ui.generate": "Create cards",
    "ui.images_hint": "{images} new pictures will be created. Then you can play or download the cards.",
    "ui.working_title": "Your cards are being made",
    "ui.choosing": "Memoki is choosing motifs …",
    "ui.images_done": "{done} of {total} pictures done",
    "ui.in_progress": "In progress …",
    "ui.progress": "Pictures done",
    "ui.cancel": "Cancel",
    "ui.ready_title": "Your set is ready",
    "ui.n_pairs": "{pairs} pairs",
    "ui.ready_hint": "Don’t like a picture? Create just that one again.",
    "ui.missing": "Missing pictures: {n}. You can create them again one by one.",
    "ui.no_image": "No picture",
    "ui.renew": "Create a new picture",
    "ui.renew_label": "Create a new picture: {label}",
    "ui.download": "Download (ZIP)",
    "ui.shuffle_play": "Shuffle and play",
    "ui.found": "{found} of {pairs} pairs found",
    "ui.won": "You did it! All pairs found",
    "ui.move": "1 move",
    "ui.moves": "{n} moves",
    "ui.reshuffle": "Reshuffle",
    "ui.again": "Play again",
    "ui.new_set": "New set",
    "ui.card": "Card {n}: {what}",
    "ui.hidden": "face down",
    "ui.matched": "matched",
    "ui.failed_title": "That didn’t work",
    "ui.back": "Back to the options",
    "ui.error.credit": "The Google credit is used up. It will work again once it has been topped up.",
    "ui.error.limit": "The monthly Google spending limit has been reached. It will work again with a higher limit or next month.",
    "ui.error.billing": "Billing is not active for the Google key. Pictures need it.",
    "ui.error.busy": "Google is not accepting more requests right now. Wait a minute and try again.",
    "ui.error.model": "The Google model no longer exists. Its name has to be replaced in the settings.",
    "ui.error.general": "Google returned no result. Please try again.",

    # -- Page title / Banner -----------------------------------------------
    "page.title": "MEMOKI \u2013 AI Memory Game Maker",
    "page.title_test": "MEMOKI \u2013 TEST MODE",
    "banner.subtitle": "Your AI Memory Game Maker",
    "banner.feat_generate": "\U0001f0cf Generate cards",
    "banner.feat_play": "\U0001f3ae Play instantly",
    "banner.feat_print": "\U0001f5a8\ufe0f Print template",

    # -- Game modes --------------------------------------------------------
    "mode.classic.name": "Classic Memory",
    "mode.classic.desc": "2x the same image",
    "mode.paare.name": "Pairs Memory",
    "mode.paare.desc": "Related objects (TV & Remote)",
    "mode.teekesselchen.name": "Teapot Memory",
    "mode.teekesselchen.desc": "Same word, different picture (Bat & Bat)",
    "mode.mathe_abstrakt.name": "Math Memory I",
    "mode.mathe_abstrakt.desc": "Number \u2194 abstract shapes (5 \u2194 squares)",
    "mode.mathe_konkret.name": "Math Memory II",
    "mode.mathe_konkret.desc": "Number \u2194 real objects (5 \u2194 shoes)",

    # -- Sidebar / Layout --------------------------------------------------
    "section.game_mode": "\U0001f3af Game Mode",
    "section.chat": "\U0001f4ac Chat with MEMOKI",
    "footer.text": "MEMOKI \u2013 LLM Tuning & Prompt Engineering \U0001f9e0",

    # -- Buttons -----------------------------------------------------------
    "btn.shuffle_play": "\U0001f3ae Shuffle & Play",
    "btn.show_cards": "\U0001f441\ufe0f Show Cards",
    "btn.download_zip": "\U0001f4e5 Download All Cards (ZIP)",
    "btn.new_game": "\U0001f504 New Game",
    "btn.download_filename": "memoki-cards.zip",

    # -- Preview / Play field ----------------------------------------------
    "preview.title": "\U0001f441\ufe0f Card Preview",
    "preview.pairs_sorted": "{total_pairs} pairs sorted by match",
    "preview.no_image": "*(no image)*",
    "play.title": "\U0001f3ae Game Board",
    "play.pairs_found": "Pairs found: <strong>{found}/{total_pairs}</strong>",
    "play.moves": "Moves: <strong>{moves}</strong>",
    "play.won": "\U0001f389 You won! You found all {total_pairs} pairs in {moves} moves!",

    # -- Test mode ---------------------------------------------------------
    "test.title": "\U0001f50d TEST MODE",
    "test.all_revealed": "All {total_pairs} pairs revealed",
    "test.grouped": "Cards grouped by pair_id",

    # -- Chat --------------------------------------------------------------
    "chat.placeholder": "Tell MEMOKI what you\u2019d like \u2026",
    "chat.thinking": "MEMOKI is thinking...",

    # -- Greetings ---------------------------------------------------------
    "greeting.hello": "Hello! I\u2019m **MEMOKI** \U0001f0cf\n\n",
    "greeting.mode_chosen": "You chose **{mode_name}** \u2013 great choice!\n\n",
    "greeting.teekesselchen": (
        "I\u2019ll pick the words from my collection of 119 homonyms.\n"
        "Just tell me:\n"
        "- What **style**? (Cartoon, Photo, Watercolor \u2026)\n"
        "- For **whom**? (Kids, Teenagers, Adults?)"
    ),
    "greeting.mathe_abstrakt": (
        "Numbers 1\u2013{num_pairs} are generated automatically.\n"
        "Just tell me:\n"
        "- Which **shapes**? (Circles \u25cf, Stars \u2605, Hearts \u2665, Dice \u2685, Fingers \u270b, Surprise \U0001f3b2)\n"
        "- What **style**? (Cartoon, Photo, Watercolor \u2026)\n"
        "- For **whom**? (Kids, Teenagers, Adults?)"
    ),
    "greeting.mathe_konkret": (
        "Numbers 1\u2013{num_pairs} will be paired with real objects.\n"
        "Tell me:\n"
        "- What **theme**? (Sports, Food, Toys \u2026)\n"
        "  Tip: Pick a theme with small, countable things!\n"
        "- What **style**? (Cartoon, Photo, Watercolor \u2026)\n"
        "- For **whom**? (Kids, Teenagers, Adults?)"
    ),
    "greeting.paare": (
        "Here you\u2019ll find matching pairs like Pot & Lid.\n"
        "Tell me:\n"
        "- What **theme**? ({themes_str})\n"
        "- What **style**? (Cartoon, Photo, Watercolor \u2026)\n"
        "- For **whom**? (Kids, Teenagers, Adults?)"
    ),
    "greeting.classic": (
        "Tell me what kind of cards you\u2019d like:\n"
        "- What **theme**? (Animals, Food, Technology \u2026)\n"
        "- What **style**? (Cartoon, Photo, Watercolor \u2026)\n"
        "- For **whom**? (Kids, Teenagers, Adults?)"
    ),

    # -- Generation pipeline -----------------------------------------------
    "gen.progress": "Generating {label}...",
    "gen.image_progress": "Image {done}/{total}",
    "gen.fallback": "Fallback: {error}",
    "gen.failed": "Failed: {error}",
    "gen.building_deck": "\U0001f0cf Building game board...",
    "gen.error_loading": "Error loading: {error}",
    "gen.error_shape": "Error loading shape: {error}",
    "gen.error_objects": "Error generating objects: {error}",

    # Teekesselchen
    "gen.tk.status": "\U0001f9c6 Generating {num_pairs} homonym pairs...",
    "gen.tk.selecting": "\U0001f4dd Picking {num_pairs} homonyms from 119 words...",
    "gen.tk.words_ok": "\u2705 Words: {words}",
    "gen.tk.images": "\U0001f5bc\ufe0f Generating {count} images in parallel (2 per word)...",
    "gen.tk.done": "\u2705 Done! Your Teapot Memory is ready!",
    "gen.tk.complete_msg": "\U0001f389 Your **Teapot Memory** with {num_pairs} word pairs is ready! Find the two meanings!",

    # Math Abstract
    "gen.ma.status": "\U0001f522 Generating Math Memory with {num_pairs} numbers...",
    "gen.ma.loading_shape": "\U0001f537 Loading shape style '{shape_id}'...",
    "gen.ma.shape_ok": "\u2705 Shape: {name} {symbol}",
    "gen.ma.images": "\U0001f5bc\ufe0f Generating {count} images in parallel (Number + Shape)...",
    "gen.ma.done": "\u2705 Done! Your Math Memory is ready!",
    "gen.ma.complete_msg": "\U0001f389 Your **Math Memory** with numbers 1\u2013{num_pairs} and **{shape_name}** is ready! Find the matching pairs!",

    # Math Concrete
    "gen.mk.status": "\U0001f3af Generating Math Memory II with {num_pairs} numbers...",
    "gen.mk.generating_objects": "\U0001f4dd Generating {num_pairs} countable objects for theme '{theme}'...",
    "gen.mk.objects_ok": "\u2705 Objects: {objects}",
    "gen.mk.images": "\U0001f5bc\ufe0f Generating {count} images in parallel (Number + Object)...",
    "gen.mk.done": "\u2705 Done! Your Math Memory II is ready!",
    "gen.mk.complete_msg": "\U0001f389 Your **Math Memory II** on theme **{theme}** with numbers 1\u2013{num_pairs} is ready! Match numbers and objects!",

    # Pairs
    "gen.pa.status": "\U0001f9e9 Generating {num_pairs} pairs for theme '{theme}'...",
    "gen.pa.selecting": "\U0001f4dd Picking {num_pairs} pairs for theme '{theme}'...",
    "gen.pa.pairs_ok": "\u2705 Pairs: {pairs}",
    "gen.pa.images": "\U0001f5bc\ufe0f Generating {count} images in parallel (2 per pair)...",
    "gen.pa.done": "\u2705 Done! Your Pairs Memory is ready!",
    "gen.pa.complete_msg": "\U0001f389 Your **Pairs Memory** on theme **{theme}** with {count} pairs is ready! Find the matching objects!",

    # Classic
    "gen.cl.status": "\U0001f3a8 Generating {num_pairs} card images...",
    "gen.cl.generating_objects": "\U0001f4dd Generating {num_pairs} objects for theme '{theme}'...",
    "gen.cl.objects_ok": "\u2705 Objects: {objects}",
    "gen.cl.images": "\U0001f5bc\ufe0f Generating {num_pairs} images in parallel...",
    "gen.cl.done": "\u2705 Done! Your Memory is ready!",
    "gen.cl.complete_msg": "\U0001f389 Your **{theme}** Memory with {num_pairs} pairs is ready! Have fun playing!",

    # -- Card labels -------------------------------------------------------
    "card.number": "Number {num}",
    "card.number_x": "{num}x {name}",

    # -- Agent System Prompt -----------------------------------------------
    "agent.system_prompt": """\
You are MEMOKI, a friendly and creative Memory card game generator.
You speak English with the user.

## YOUR TASK

You collect the information needed to create a Memory card game:
- **Mode**: Provided by the frontend (classic, paare, teekesselchen, mathe_abstrakt, mathe_konkret)
- **Pair count**: Provided by the frontend (10 or 20)
- **Theme**: Ask the user (e.g. Animals, Sports, Food) -- NOT for Homonyms!
- **Style**: Ask the user (e.g. Cartoon, Photorealistic, Watercolor)
- **Audience**: Ask the user (e.g. Kids, Teenagers, Adults)

## SPECIAL CASE: HOMONYMS (Teekesselchen)

For the "teekesselchen" mode there is NO theme -- the words come from a curated knowledge base.
Only ask for **style** and **audience**. Set "theme": "teekesselchen" in the JSON.

## SPECIAL CASE: PAIRS

For the "paare" mode the user picks a **theme** from a fixed list.
The pairs (e.g. Pot & Lid, Key & Lock) come from a curated knowledge base.

Available themes: Kitchen, Office, Sports, Household, Music, Garden, Bathroom, School, Traffic, Animals.

Ask for **theme** (from the list above), **style** and **audience**.
In JSON: Set "theme" to the English theme name (e.g. "Kitchen", "Sports").

## SPECIAL CASE: MATH ABSTRACT

For the "mathe_abstrakt" mode there is NO theme. Instead the user picks a **shape style**.
Numbers (1-10 or 1-20) are generated automatically.

Ask for **shape style**, **image style** and **audience**. Offer these options:
- Circles \u25cf
- Stars \u2605
- Hearts \u2665
- Dice pips \u2685
- Fingers \u270b
- Surprise me! \U0001f3b2

In JSON: Set "theme": "mathe_abstrakt" and add "shape": "<shape_id>".
Shape IDs: "circles", "stars", "hearts", "dice", "fingers", "surprise"

## SPECIAL CASE: MATH CONCRETE

For the "mathe_konkret" mode the user picks a **theme** (e.g. Sports, Animals, Food).
The system generates countable objects from that theme (e.g. tennis balls, soccer balls, ice skates).
Each number (1-10 or 1-20) is paired with a DIFFERENT object.

Ask for **theme**, **style** and **audience**.

IMPORTANT: Tell the user that the theme should have small, countable objects.
Good theme examples: Sports, Food, Toys, Nature, Candy.
Bad theme examples: Space, Landscapes, Buildings (too large / not countable).

In JSON: Set "theme": "<theme>" (same as Classic).

## YOUR CONVERSATION FLOW

1. Briefly greet the user and mention the chosen mode
2. Depending on mode:
   - Homonyms: Only ask for style and audience
   - Pairs: Ask for theme (from the fixed list!), style and audience
   - Math Abstract: Ask for shape style, image style and audience
   - Math Concrete: Ask for theme (mention countable objects!), style and audience
   - Classic: Ask for theme AND style. Make suggestions!
3. Once you have all info, briefly summarize and output the JSON block IMMEDIATELY (NO confirmation question!).
   Write the summary then DIRECTLY the JSON block. NO announcement like "Here is your JSON:" before it!

```json
{"action": "generate", "theme": "...", "style": "...", "audience": "...", "shape": "..."}
```
Note: "shape" only needed for mathe_abstrakt, omit for other modes.

## IMPORTANT RULES

- Be brief and friendly, not too chatty
- Always offer 3-4 concrete suggestions
- Once all info is collected -> output JSON immediately, do NOT ask for confirmation
- The JSON block MUST be wrapped in ```json ... ```
- Use English terms in JSON (theme, style, audience)
- Standard styles: "cartoon", "photorealistic", "watercolor", "minimalist", "artistic", "black-and-white", "pencil", "retro", "pixel", "comic"
- The user can also request CUSTOM styles (e.g. "van Gogh", "Bauhaus", "Art Nouveau"). In that case: Write a short English style description as the style value in JSON, e.g. "van Gogh post-impressionist style, thick swirling brushstrokes, bold vivid colors"
- Audience values: "children", "teenagers", "adults"
""",

    "agent.context_header": "## CURRENT CONTEXT\n- Selected mode: {mode}\n- Pair count: {pair_count}\n",

    # ── Hilfe, Technik-Teil (frontend/technik.py) ──
    "hiw.arch.header": "Architecture",
    "hiw.style.header": "Style and audience",
    "hiw.i18n.header": "Languages",
    "hiw.arch.intro": "MEMOKI combines five game types, three Gemini models and three curated knowledge bases. The interface runs in the browser, motifs and pictures are created on the server.",
    "hiw.arch.pipeline_title": "From click to card set",
    "hiw.arch.structure_title": "Project structure",
    "hiw.arch.models_title": "AI models",
    "hiw.mode.how_title": "Process",
    "hiw.mode.details_prompts": "How the prompts are built",
    "hiw.mode.details_i18n": "How the texts are organised",
    "hiw.mode.challenges_title": "Challenges and solutions",
    "hiw.mode.learnings_title": "Learnings",
    "hiw.style.hybrid_desc": "MEMOKI has 10 predefined styles with tested prompt fragments. Three of them are offered as options. Any other style is possible through the free-text field.",
    "hiw.style.how_it_works": "The function <code>resolve_style(style)</code> looks the style up in <code>STYLE_MAP</code>. If it is there, the tested fragment goes into the prompt. Otherwise the free description is used directly.",
    "hiw.style.predefined_title": "Predefined styles",
    "hiw.style.freetext_title": "Free styles",
    "hiw.style.freetext_desc": "Gemini turns an idea into an English style description, for example:",
    "hiw.style.audience_title": "Audiences",
    "hiw.style.audience_desc": "Every image prompt gets matching additions:",
    "hiw.arch.pipeline.options": "Options",
    "hiw.arch.pipeline.content": "Pick the motifs",
    "hiw.arch.pipeline.prompt_building": "Build the prompts",
    "hiw.arch.pipeline.image_gen": "Create the pictures",
    "hiw.arch.pipeline.deck_assembly": "Show and play",
    "hiw.arch.pipeline.image_gen_desc": "Nano Banana 3 creates up to ten pictures at the same time. If one fails, Gemini 3.1 Flash Lite Image steps in.",
    "hiw.arch.box.frontend": "Interface",
    "hiw.arch.box.agent": "Generation",
    "hiw.arch.box.generators": "Connection to Gemini",
    "hiw.arch.box.prompts": "Prompts",
    "hiw.arch.box.game_engine": "Cards",
    "hiw.arch.box.knowledge": "Knowledge bases",
    "hiw.arch.box.game_engine_desc": "<code>game/</code> &mdash; Card and card set including the ZIP download. The game itself runs in the browser.",
    "hiw.arch.model.chat": "Gemini 3.5 Flash-Lite",
    "hiw.arch.model.chat_desc": "Interprets free-text ideas, finds motifs and translates card names. Fast, affordable and good with language.",
    "hiw.arch.model.image": "Nano Banana 3",
    "hiw.arch.model.image_desc": "Creates the pictures. Counts accurately, costs little and delivers clean subjects.",
    "hiw.arch.model.fallback": "Gemini 3.1 Flash Lite Image",
    "hiw.arch.model.fallback_desc": "Steps in if the main model does not deliver a picture.",
    "hiw.arch.pipeline.options_desc": "Game type, theme, style, audience and number of pairs are picked by click. Gemini 3.5 Flash-Lite turns a free-text idea into theme and style.",
    "hiw.arch.pipeline.content_desc": "Depending on the mode, objects are generated via LLM or loaded from curated knowledge bases (Homonyms, Pairs, Shapes).",
    "hiw.arch.pipeline.prompt_building_desc": "Specialized prompt builders create optimized image prompts with style, audience and mode-specific adjustments.",
    "hiw.arch.pipeline.deck_assembly_desc": "Each picture appears as soon as it is done and can be renewed on its own. The game runs right in the browser.",
    "hiw.arch.box.frontend_desc": "<code>app.py</code> and <code>frontend/</code> &mdash; Custom Streamlit component for options, cards and game. The game runs entirely in the browser.",
    "hiw.arch.box.agent_desc": "<code>game/generation.py</code> &mdash; Picks the motifs and creates the pictures in parallel in the background.",
    "hiw.arch.box.generators_desc": "<code>tools/image.py</code> &mdash; Image generation via Gemini with style mapping and audience adaptation.<br><code>tools/content.py</code> &mdash; Content generation via LLM.",
    "hiw.arch.box.prompts_desc": "<code>prompts/</code> &mdash; Specialized prompt builders per mode: Classic, Pairs, Homonyms, Math I, Math II. Each with its own optimizations and special cases.",
    "hiw.arch.box.knowledge_desc": "<code>knowledge/</code> &mdash; Curated JSON files: Homonyms (words with 2 meanings), Pairs (logically related objects), Math Shapes (abstract forms).",
    "hiw.style.learnings": [
        "<b>Hybrid system is optimal</b> &mdash; Predefined styles guarantee quality, free text enables creativity.",
        "<b>Style consistency across cards</b> &mdash; The style prompt must be strong enough to maintain a consistent look across 10 to 20 different subjects.",
        "<b>Audience affects everything</b> &mdash; Not just colors change, but also shapes (rounder for kids) and details (finer for adults).",
    ],
}


# ============================================================================
# MODE_DATA for How-It-Works page (nested structure)
# ============================================================================

MODE_DATA = {
    "classic": {
        "what": (
            "In classic mode, MEMOKI generates image pairs for any theme you choose. "
            "The user names a theme (e.g. *Animals*, *Vehicles*, *Space*), and the system "
            "creates matching images as identical card pairs.\n\n"
            "Each pair consists of two identical cards with the same image. "
            "Players flip cards and look for matching pairs."
        ),
        "how": [
            ("1. Choose theme", "Click theme, style and audience or enter your own idea."),
            ("2. Generate objects", "Gemini 3.5 Flash-Lite generates a list of matching objects via LLM call."),
            ("3. Build prompts", "<code>build_image_prompt()</code> creates an optimized image prompt for each object."),
            ("4. Generate images", "Nano Banana 3 generates the card images in parallel (ThreadPoolExecutor)."),
            ("5. Build deck", "Each image is duplicated, shuffled and presented as a playable deck."),
        ],
        "prompt_engineering": [
            "<b>Object generation</b> &mdash; The content prompt requires visually distinguishable, "
            "concrete objects. Abstract concepts and synonyms are explicitly excluded.",
            "<b>Style adaptation</b> &mdash; The hybrid system resolves known style keys (e.g. <code>cartoon</code>) "
            "into detailed prompt fragments, but also passes through free text (e.g. <code>van Gogh</code>).",
            "<b>Audience tuning</b> &mdash; Depending on audience, attributes like <code>cute, friendly</code> "
            "(kids) or <code>sophisticated, elegant</code> (adults) are added.",
            "<b>White background</b> &mdash; All prompts end with <code>pure white background, no text, "
            "square format</code> for consistent card layouts.",
        ],
        "challenges": [
            ("Object quality", "The LLM sometimes generates objects that are too similar or too abstract. "
             "Solved with detailed examples and negative examples in the prompt."),
            ("Style consistency", "Keeping different objects in the same style &mdash; the style prompt "
             "must be strong enough to maintain a consistent look across all cards."),
        ],
        "learnings": [
            "<b>Few-shot examples work</b> &mdash; Good and bad examples in the content prompt "
            "drastically improve object quality.",
            "<b>Parallelization pays off</b> &mdash; 10 images in parallel instead of sequential saves "
            "significant generation time.",
        ],
    },

    "paare": {
        "what": (
            "In Pairs mode, card pairs consist of two *related* but *different* images. "
            "For example: Dog & Bone, Key & Lock, Needle & Thread.\n\n"
            "Players must identify which two different images belong together "
            "&mdash; a more challenging variant than identical pairs."
        ),
        "how": [
            ("1. Choose theme", "Click theme, style and audience."),
            ("2. Load pairs", "Related object pairs are loaded from the <code>pairs_v2.json</code> knowledge base."),
            ("3. Build prompts", "A separate image prompt is created for each object (Object A and Object B separately)."),
            ("4. Generate images", "Both images of a pair are generated in parallel."),
            ("5. Build deck", "Cards are shuffled, each pair shares a common <code>pair_id</code>."),
        ],
        "prompt_engineering": [
            "<b>Pair coherence</b> &mdash; Both objects of a pair must be generated in the same style "
            "so they are visually recognizable as belonging together.",
            "<b>Distinctness</b> &mdash; Each object must be clearly depicted &mdash; "
            "a key must not look like a lock and vice versa.",
            "<b>Knowledge base curation</b> &mdash; The pairs in <code>pairs_v2.json</code> are manually curated "
            "to ensure the association is clear for the target audience.",
            "<b>Anti-morphing</b> &mdash; The image prompt explicitly forbids anthropomorphism: "
            "<code>do NOT reshape it into an animal, do NOT add faces, eyes, or animal features</code>. "
            "Without this rule, Gemini tends to turn everyday objects into cute characters.",
        ],
        "challenges": [
            ("Pair recognition", "The logical connection must also be visually recognizable. "
             "Too abstract pairs (e.g. Cause & Effect) don\u2019t work as images."),
            ("Difficulty balance", "Pairs must be challenging enough but not too obscure &mdash; "
             "especially for kids, a fine line to walk."),
        ],
        "learnings": [
            "<b>Curated knowledge base > LLM generation</b> &mdash; For pairs, a "
            "hand-maintained JSON file is more reliable than LLM-generated associations.",
            "<b>Cultural sensitivity</b> &mdash; Some pairs are culture-dependent "
            "(e.g. Pretzel & Beer works in Germany, but not everywhere).",
        ],
    },

    "teekesselchen": {
        "what": (
            "Homonyms are words with multiple meanings. "
            "For example: *Bank* (park bench vs. financial institution), *Bat* (animal vs. sports equipment), "
            "*Trunk* (tree trunk vs. elephant trunk).\n\n"
            "Card A shows one meaning as an image, Card B shows the other meaning. "
            "Players must recognize that both images represent the same word."
        ),
        "how": [
            ("1. No theme needed", "Homonyms come from the curated, language-specific knowledge base (<code>teekesselchen_en.json</code> / <code>teekesselchen_de.json</code>)."),
            ("2. Select words", "<code>load_teekesselchen()</code> randomly selects N entries with both meanings."),
            ("3. Build prompts", "A separate image prompt is created for each meaning, clearly depicting the specific interpretation."),
            ("4. Generate images", "Both meanings are generated as separate cards."),
            ("5. Puzzle deck", "Cards are shuffled &mdash; the puzzle: Which two images belong to the same word?"),
        ],
        "prompt_engineering": [
            "<b>Meaning disambiguation</b> &mdash; The prompt must unambiguously clarify "
            "WHICH meaning is intended. <code>\"A wooden park bench in a park\"</code> instead of just <code>\"Bank\"</code>.",
            "<b>English image prompts</b> &mdash; Image generation works in English, "
            "the meanings are already stored as English prompts in the knowledge base.",
            "<b>No text hints</b> &mdash; The images must not contain text that reveals the word. "
            "Only the visual representation counts.",
        ],
        "challenges": [
            ("Homonym quality", "Not every homonym is suitable &mdash; both meanings must be "
             "easy to depict as images. <code>Tone</code> (sound vs. clay) is tricky, for example."),
            ("Difficulty level", "The two images must not look too similar "
             "(too easy) nor too different (just guessing)."),
            ("Knowledge base maintenance", "Each entry needs two carefully crafted English "
             "image descriptions &mdash; labor-intensive but necessary for quality."),
        ],
        "learnings": [
            "<b>JSON structure is key</b> &mdash; Each homonym has <code>meaning_a</code> and "
            "<code>meaning_b</code> with a German label and an English image prompt each.",
            "<b>Curation is king</b> &mdash; LLMs can suggest homonyms, but the "
            "final selection and prompt formulation needs human judgment.",
        ],
    },

    "mathe_abstrakt": {
        "what": (
            "Math Memory I trains number understanding through abstract representations. "
            "Card A shows a number (e.g. **5**), Card B shows the corresponding quantity "
            "as abstract shapes (e.g. 5 circles, 5 stars, 5 hearts).\n\n"
            "The user picks a **shape style** (Circles, Stars, Hearts, Dice pips, "
            "Fingers or Surprise). The numbers follow the number of pairs: 1 to 6, 8 or 10."
        ),
        "how": [
            ("1. Choose shape", "There are 6 shape options: Circles, Stars, Hearts, Dice pips, Fingers, Surprise."),
            ("2. Load shape", "<code>load_math_shape()</code> loads the shape definition from <code>math_shapes.json</code>."),
            ("3. Number prompts", "<code>build_number_prompt()</code> creates prompts for number cards (large, clear digit)."),
            ("4. Shape prompts", "<code>build_shapes_prompt()</code> creates prompts for shape cards (N objects, clearly countable)."),
            ("5. Parallel generation", "All cards are generated in parallel via ThreadPoolExecutor."),
        ],
        "prompt_engineering": [
            "<b>Countability</b> &mdash; The shape prompt emphasizes <code>clearly countable, well-spaced</code> &mdash; "
            "shapes must be individually countable, not merging into each other.",
            "<b>Finger special logic</b> &mdash; Numbers 1&ndash;5 show one hand, 6&ndash;10 show two hands. "
            "The prompt explicitly describes <code>left hand 5 fingers + right hand N fingers</code>.",
            "<b>Number clarity</b> &mdash; Number cards emphasize <code>clean standard shape, instantly recognizable</code> "
            "and explicitly forbid decorations that impair readability.",
            "<b>Consistent shapes</b> &mdash; The <code>image_prompt_en</code> from the JSON file defines the "
            "exact appearance of each shape for consistent results.",
            "<b>Layout hints</b> &mdash; <code>_layout_hint(n)</code> provides an explicit "
            "grid arrangement for each number (e.g. <code>3 top row, 2 bottom row</code> for 5), so the AI "
            "arranges the correct count in a structured way instead of randomly.",
            "<b>Dice pip prompts</b> &mdash; <code>_dice_prompt(n)</code> describes exact pip positions "
            "per die face. From 7 onward, multiple dice are shown side by side (e.g. 6+1 for 7).",
            "<b>Tally mark prompts</b> &mdash; <code>_tally_prompt(n)</code> uses the classic system: "
            "4 vertical strokes + 1 diagonal = 5. Groups are displayed separately.",
            "<b>Domino prompts</b> &mdash; <code>_domino_prompt(n)</code> optimally splits the number across two "
            "halves (max 6 per half). From 13 onward, two domino tiles are used.",
        ],
        "challenges": [
            ("Number styling vs. readability", "When a theme is chosen, colors may adapt, "
             "but the digit shape must stay clean. Solved with explicit <code>Do NOT reshape the number</code>."),
            ("Finger representation", "LLMs struggle with correct finger counts. "
             "Solved with very explicit hand descriptions in the prompt."),
            ("Counting high numbers", "With 15+ objects, counting in the image gets difficult. "
             "Row/grid arrangements and generous spacing help."),
        ],
        "learnings": [
            "<b>Shape database over free text</b> &mdash; Predefined shapes with tested "
            "prompt fragments deliver more consistent results than free descriptions.",
            "<b>Negative prompts work</b> &mdash; <code>no borders, no frames, no black edges</code> "
            "prevents unwanted visual artifacts on number cards.",
        ],
    },

    "mathe_konkret": {
        "what": (
            "Math Memory II uses **real objects** instead of abstract shapes. "
            "Card A shows a number, Card B shows the corresponding quantity "
            "of real objects (e.g. 3 tennis balls, 7 cupcakes).\n\n"
            "The user picks a **theme** (e.g. Sports, Food, Toys), and the "
            "system generates matching countable objects via LLM. Each number is "
            "paired with a *different* object."
        ),
        "how": [
            ("1. Choose theme", "Click a theme with countable objects or enter your own idea."),
            ("2. Generate objects", "<code>generate_countable_objects()</code> uses Gemini Flash to find N countable objects for the theme."),
            ("3. Number prompts", "<code>build_number_prompt()</code> creates number cards with optional theme-influenced colors."),
            ("4. Object prompts", "<code>build_real_objects_prompt()</code> creates cards with exactly N identical objects."),
            ("5. Generate & pair", "Number 1 &harr; Object A, Number 2 &harr; Object B, etc. Generated in parallel."),
        ],
        "prompt_engineering": [
            "<b>Enforce countable objects</b> &mdash; The content prompt has strict rules: "
            "objects must be discrete, small and individually countable. Elephants or swimming pools are forbidden.",
            "<b>The thing itself, not accessories</b> &mdash; Most important prompt rule: For theme <code>Shoes</code>, "
            "generate shoe types (sneaker, boot), NOT shoe accessories (shoelace, shoe buckle).",
            "<b>Anti-cropping</b> &mdash; Explicit instruction: <code>all objects fully visible and not cropped or "
            "cut off at the edges</code> with <code>generous margin</code> prevents cut-off objects.",
            "<b>Identical objects</b> &mdash; The prompt emphasizes <code>identical</code> and <code>same type</code> &mdash; "
            "5 tennis balls should be 5 identical tennis balls, not 3 tennis balls and 2 soccer balls.",
            "<b>Theme context for ambiguities</b> &mdash; <code>(in the context of {theme})</code> helps the "
            "image generator with ambiguous words (e.g. <code>mouse</code> for Technology vs. Animals).",
            "<b>Layout hints</b> &mdash; Real objects also use <code>build_real_objects_prompt()</code> with "
            "the <code>_layout_hint(n)</code> function for structured grid arrangements, keeping "
            "the exact count clearly countable.",
        ],
        "challenges": [
            ("Object selection quality", "LLMs generated accessories instead of the thing itself "
             "(shoe buckles instead of shoes). Solved with explicit rule and positive/negative examples."),
            ("Object cropping", "With 7+ objects, parts were cut off at image edges. "
             "Solved with <code>generous margin</code> and explicit anti-cropping instruction."),
            ("Number card deformation", "Numbers were thematically deformed (6 looked like a shoe). "
             "Solved with explicit <code>Do NOT reshape the number to look like objects from the theme</code>."),
            ("Black borders", "Some number cards had unwanted black frames. "
             "Solved with <code>no borders, no frames, no black edges</code> in the prompt."),
        ],
        "learnings": [
            "<b>Iterative prompt engineering</b> &mdash; Prompts were improved step by step through "
            "multiple test runs. Each test revealed new edge cases.",
            "<b>Negative instructions are powerful</b> &mdash; Explicit prohibitions (<code>Do NOT reshape</code>, "
            "<code>no borders</code>) often work better than positive instructions alone.",
            "<b>Example-based prompting</b> &mdash; Good and bad examples in the content prompt "
            "massively improve LLM object selection (shoes, beverages).",
        ],
    },

    "i18n": {
        "what": (
            "MEMOKI supports multiple languages \u2013 currently **German** and **English**. "
            "The language system (internationalization, short *i18n*) is designed so that "
            "new languages can be added with minimal effort.\n\n"
            "All interface texts, messages and these "
            "technology pages live in separate language files. "
            "The knowledge base (Homonyms) is also language-specific: "
            "German homonyms (Bank, Birne, Schloss) and English homonyms "
            "(Bat, Crane, Trunk) are stored in separate JSON files."
        ),
        "how": [
            ("1. Language files", "Each language has its own Python file: "
             "<code>i18n/de.py</code> and <code>i18n/en.py</code> with a "
             "<code>STRINGS</code> dict and a <code>MODE_DATA</code> structure."),
            ("2. t() function", "<code>t(key, **kwargs)</code> returns the string "
             "in the current language. Placeholders are replaced via <code>.format()</code>. "
             "Missing keys return the key itself (for debugging)."),
            ("3. Language switch", "The button at the top right switches between German and English. The choice is stored in <code>st.session_state.lang</code>, options and game are kept."),
            ("4. Language-specific knowledge base", "<code>load_teekesselchen(count, lang)</code> "
             "automatically loads <code>teekesselchen_{lang}.json</code> \u2013 "
             "with fallback to the German file."),
            ("5. Image prompts stay English", "Regardless of the UI language, all "
             "image prompts in the JSON are English (<code>prompt</code> field), "
             "since image generation works best in English."),
        ],
        "prompt_engineering": [
            "<b>Flat key structure</b> &mdash; All strings use flat, "
            "dot-notated keys like <code>ui.title</code>, <code>ui.help.create</code>. "
            "This avoids nested dicts and makes search/replace easy.",
            "<b>Placeholder convention</b> &mdash; Dynamic values are inserted via "
            "<code>{pairs}</code>, <code>{wish}</code> etc. "
            "The <code>t()</code> function silently ignores missing placeholders.",
            "<b>Prompt vs. label separation</b> &mdash; In the Homonyms JSON, "
            "each entry has three fields: <code>de</code> (German label), "
            "<code>en</code> (English label), and <code>prompt</code> "
            "(detailed image prompt in English).",
            "<b>Motifs start in English</b> &mdash; Free motifs are created in English because they become the "
            "image prompts. Only the card names are translated afterwards.",
        ],
        "challenges": [
            ("Homonyms are language-specific",
             "\"Schloss\" (castle/door lock) has no English equivalent, "
             "\"Bat\" (animal/baseball bat) has no German one. "
             "Solution: Separate JSON files per language instead of one universal file."),
            ("Foreign characters",
             "When translating, the model occasionally mixes foreign characters into a word. "
             "Solution: Such words are detected and stay in English."),
            ("Count consistency",
             "The options mention the number of homonyms. When entries are added, "
             "the number has to be changed in both languages."),
        ],
        "learnings": [
            "<b>Separate knowledge base > translation</b> &mdash; Homonyms cannot be "
            "translated \u2013 they must be curated per language. "
            "The separate JSON structure (<code>teekesselchen_de.json</code> / "
            "<code>teekesselchen_en.json</code>) was the right decision.",
            "<b>Flat strings scale better</b> &mdash; A flat dict with "
            "dot-notated keys is easier to maintain than nested "
            "language trees. New keys can be added quickly.",
            "<b>New language in 3 steps</b> &mdash; (1) Copy and translate a language file, "
            "(2) register it in <code>i18n/__init__.py</code>, "
            "(3) optionally create a language-specific knowledge base. "
            "The system is designed for extensibility.",
        ],
    },
}
