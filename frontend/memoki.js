// MEMOKI-Oberfläche als Streamlit-Komponente (st.components.v2).
//
// Python liefert in `data` Texte, Auswahlmöglichkeiten und den Stand des Kartensets.
// Auswahl und Spiel laufen komplett hier im Browser, damit jeder Klick sofort wirkt.
// An Python gehen nur Ereignisse: generate, cancel, renew, lang.

const FONTS = 'https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700&family=Figtree:wght@400;500;600;700&display=swap';
const FLIP_BACK_MS = 2000;
const PICTURES = '__PICTURES__'; // setzt app.py beim Laden ein
const DOCS = '__DOCS__'; // ebenso, Dokumentation je Sprache aus frontend/docs.py
const apps = new WeakMap();

const esc = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const back = (border) => `<svg viewBox="0 0 100 100" aria-hidden="true">${border ? '<rect width="100" height="100" rx="9" fill="#fff"></rect>' : ''}<rect x="4" y="4" width="92" height="92" rx="6" fill="#ffc533"></rect><path d="M48 27a23 23 0 0 0 0 46z" fill="#0b3b46"></path><path d="M52 27a23 23 0 0 1 0 46z" fill="#fff"></path></svg>`;
const WAITING = '<svg class="pic" viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" fill="#dfe9ea"></rect><path d="M49 30a20 20 0 0 0 0 40z" fill="#b9cdd0"></path><path d="M52 30a20 20 0 0 1 0 40z" fill="#fff"></path></svg>';
const RENEW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8 8 0 0 0-14.3-4L3 10"></path><path d="M3 4v6h6"></path><path d="M4 13a8 8 0 0 0 14.3 4L21 14"></path><path d="M21 20v-6h-6"></path></svg>';
const LOGO = '<svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><rect x="3" y="7" width="22" height="28" rx="5" fill="#0b3b46" transform="rotate(-8 14 21)"></rect><rect x="15" y="5" width="22" height="28" rx="5" fill="#ffc533" stroke="#fff" stroke-width="2" transform="rotate(7 26 19)"></rect></svg>';

// Gleicht die Seite an neues HTML an, statt sie zu ersetzen. So bleiben Fokus,
// Eingaben und laufende Kartendrehungen erhalten.
function morph(old, next) {
  if (old.nodeType !== next.nodeType || old.nodeName !== next.nodeName) return old.replaceWith(next);
  if (old.nodeType === Node.TEXT_NODE) {
    if (old.data !== next.data) old.data = next.data;
    return;
  }
  for (const { name } of [...old.attributes]) if (!next.hasAttribute(name)) old.removeAttribute(name);
  for (const { name, value } of next.attributes) if (old.getAttribute(name) !== value) old.setAttribute(name, value);
  morphChildren(old, next);
}
function morphChildren(old, next) {
  const before = [...old.childNodes];
  const after = [...next.childNodes];
  after.forEach((node, i) => (before[i] ? morph(before[i], node) : old.append(node)));
  before.slice(after.length).forEach((node) => node.remove());
}

class MemokiApp {
  constructor(root) {
    this.root = root;
    this.view = 'create';
    this.help = { from: 'create', topic: 'guide' };
    this.pick = { mode: 'classic', theme: {}, style: 'cartoon', audience: 'children', pairs: 10, wish: '' };
    this.newGame([]);
    root.addEventListener('click', (e) => this.onClick(e));
    root.addEventListener('input', (e) => {
      if (e.target.id === 'wish') { this.pick.wish = e.target.value; this.draw(); }
    });
  }

  // Neuer Stand von Python
  update(data, send) {
    const first = !this.data;
    const oldSet = this.data?.set;
    this.data = data;
    this.send = (type, extra = {}) => send({ type, ...extra, nonce: `${Date.now()}-${Math.random()}` });
    const set = data.set;
    if (set?.id !== oldSet?.id) {
      this.newGame([]);
      // Erst jetzt wechseln: vorher würde kurz noch das alte Set erscheinen
      if (set) this.view = 'cards';
      else if (this.view !== 'help') this.view = 'create';
      this.pending = false;
    }
    if (first && data.start === 'help') this.openHelp();
    if (set?.notice && set.notice.id !== oldSet?.notice?.id) this.say(this.t(`error.${set.notice.error}`));
    this.draw();
  }

  t(key, values = {}) {
    return (this.data.texts[key] ?? key).replace(/\{(\w+)\}/g, (m, name) => values[name] ?? m);
  }

  openHelp() {
    if (this.view !== 'help') this.help.from = this.view;
    this.view = 'help';
  }

  say(text) {
    clearTimeout(this.toastTimer);
    this.toast = text;
    this.toastTimer = setTimeout(() => { this.toast = ''; this.draw(); }, 5000);
  }

  get mode() { return this.data.modes.find((m) => m.id === this.pick.mode); }
  get theme() {
    const { themes } = this.mode;
    return themes.find((x) => x.id === this.pick.theme[this.pick.mode]) ?? themes[0];
  }
  get cards() { return this.data.set?.cards ?? []; }
  get ready() {
    const { set } = this.data;
    return !!set && !set.error && set.cards.length > 0 && (this.finished === set.id || set.cards.every((c) => c.state !== 'wait'));
  }

  // --- Spiel ---

  newGame(deck) {
    clearTimeout(this.flipTimer);
    Object.assign(this, { deck, open: [], hits: new Set(), moves: 0 });
  }
  shuffle() {
    const ids = this.cards.flatMap((_, i) => (this.data.set.mode === 'classic' ? [i, i] : [i]));
    for (let i = ids.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [ids[i], ids[j]] = [ids[j], ids[i]];
    }
    this.newGame(ids);
    this.view = 'play';
  }
  pairOf(position) { return this.cards[this.deck[position]].pair; }
  flip(position) {
    if (this.hits.has(this.pairOf(position))) return;
    if (this.open.length === 2) { clearTimeout(this.flipTimer); this.open = []; }
    if (this.open.includes(position)) return;
    this.open.push(position);
    if (this.open.length < 2) return;
    this.moves += 1;
    if (this.pairOf(this.open[0]) === this.pairOf(this.open[1])) {
      this.hits.add(this.pairOf(position));
      this.open = [];
    } else {
      this.flipTimer = setTimeout(() => { this.open = []; this.draw(); }, FLIP_BACK_MS);
    }
  }

  // --- Klicks ---

  onClick(event) {
    const button = event.target.closest('[data-do]');
    if (!button || button.disabled) return;
    const { do: action, value } = button.dataset;
    const { pick } = this;
    const actions = {
      mode: () => { pick.mode = value; },
      theme: () => { pick.theme[pick.mode] = value; },
      style: () => { pick.style = value; },
      audience: () => { pick.audience = value; },
      pairs: () => { pick.pairs = Number(value); },
      generate: () => {
        if (this.pending) return;
        this.pending = true;
        this.send('generate', { ...pick, theme: this.theme?.id ?? '' });
      },
      cancel: () => this.send('cancel'),
      renew: () => this.send('renew', { index: Number(value) }),
      lang: () => this.send('lang', { lang: value }),
      help: () => this.openHelp(),
      help_back: () => { this.view = this.help.from; },
      topic: () => { this.help.topic = value; },
      try: () => { pick.mode = value; this.view = 'create'; },
      zip: () => document.querySelector('.st-key-zip button')?.click(),
      view: () => {
        if (value === 'play' && !this.deck.length) this.shuffle();
        this.view = value;
      },
      shuffle: () => this.shuffle(),
      flip: () => this.flip(Number(value)),
    };
    const before = this.view;
    actions[action]?.();
    this.draw();
    if (this.view !== before) this.toTop();
    if (action === 'topic') {
      // Wer weit unten ein anderes Thema wählt, soll an dessen Anfang landen
      const doc = this.root.querySelector('.docs');
      if (doc.getBoundingClientRect().top < 0) doc.scrollIntoView();
    }
  }

  toTop() {
    let node = this.root.host ?? this.root;
    while (node) { if (node.scrollTop) node.scrollTop = 0; node = node.parentElement; }
  }

  // --- Darstellung ---

  draw() {
    const { set } = this.data;
    if (this.ready) this.finished = set.id; // bleibt fertig, auch wenn ein Einzelbild erneuert wird
    const view = this.view === 'help' ? 'help' : this.view === 'play' && this.ready ? 'play' : this.view === 'cards' && set ? 'cards' : 'create';
    const body = { create: () => this.createView(), cards: () => this.cardsView(), play: () => this.playView(), help: () => this.helpView() }[view]();
    const template = document.createElement('template');
    template.innerHTML = `<div class="app ${view === 'play' ? 'table' : ''}" lang="${this.data.lang}">${this.header(view)}${body}<div class="toast" role="status">${esc(this.toast)}</div></div>`;
    morphChildren(this.root.querySelector('.root'), template.content);
  }

  header(view) {
    const step = (id, enabled) => `<button type="button" data-do="view" data-value="${id}" ${enabled ? '' : 'disabled'} ${id === view ? 'aria-current="step"' : ''}>${esc(this.t(`step.${id}`))}</button>`;
    const other = this.data.lang === 'de' ? 'en' : 'de';
    return `<header><div class="bar">
      <div class="brand">${LOGO}<span>Memoki</span></div>
      <nav aria-label="${esc(this.t('steps'))}">${step('create', true)}${step('cards', !!this.data.set)}${step('play', this.ready)}</nav>
      <div class="tools"><button type="button" data-do="help" ${view === 'help' ? 'aria-current="page"' : ''}><span class="long">${esc(this.t('help'))}</span><span class="short">${esc(this.t('help_short'))}</span></button><button type="button" class="lang" data-do="lang" data-value="${other}" aria-label="${esc(this.t('switch_lang'))}">${this.data.lang.toUpperCase()}</button></div>
    </div></header>`;
  }

  chips(action, items, selected) {
    return `<div class="chips">${items.map((x) => `<button type="button" class="chip" data-do="${action}" data-value="${esc(x.id)}" aria-pressed="${x.id === selected}">${esc(x.label)}</button>`).join('')}</div>`;
  }

  createView() {
    const { data, pick, mode, theme } = this;
    const wish = pick.wish.trim();
    const group = (key, items, selected) => `<section class="block"><h2>${esc(this.t(key))}</h2>${this.chips(key, items, selected)}</section>`;
    const title = mode.name + (theme ? `: ${theme.label}` : '');
    const line = this.t('summary', {
      pairs: pick.pairs,
      style: data.styles.find((x) => x.id === pick.style).label,
      audience: data.audiences.find((x) => x.id === pick.audience).label,
    });
    const images = mode.id === 'classic' ? pick.pairs : pick.pairs * 2;
    return `<main class="create">
      <div class="choices">
        <h1>${esc(this.t('title'))}</h1>
        <section class="block"><h2>${esc(this.t('mode'))}</h2><div class="modes">${data.modes.map((m) => `
          <button type="button" class="mode" data-do="mode" data-value="${m.id}" aria-pressed="${m.id === pick.mode}">
            <span class="duo"><img src="${PICTURES[m.a]}" alt="">${m.digit ? `<span class="digit" aria-hidden="true">${m.digit}</span>` : `<img src="${PICTURES[m.b]}" alt="">`}</span>
            <span><b>${esc(m.name)}</b><small>${esc(m.desc)}</small></span>
          </button>`).join('')}</div></section>
        <section class="block"><h2>${esc(mode.themeTitle)}</h2>${mode.themes.length ? this.chips('theme', mode.themes, theme.id) : `<p class="hint">${esc(this.t('no_theme'))}</p>`}</section>
        <div class="row">${group('style', data.styles, pick.style)}${group('audience', data.audiences, pick.audience)}${group('pairs', data.pairs.map((n) => ({ id: n, label: n })), pick.pairs)}</div>
        <div class="block"><label for="wish">${esc(this.t('wish'))} <span>${esc(this.t('optional'))}</span></label><input id="wish" type="text" maxlength="200" autocomplete="off" placeholder="${esc(this.t(mode.freeTheme ? 'wish_hint' : 'wish_hint_style'))}"></div>
      </div>
      <aside class="summary" aria-label="${esc(this.t('your_set'))}">
        <div class="fan" aria-hidden="true"><img src="${PICTURES.seestern}" alt=""><img src="${PICTURES.fisch}" alt="">${back(true)}</div>
        <div><h2>${esc(title)}</h2><p>${esc(line)}</p>${wish ? `<p>${esc(this.t('your_wish', { wish }))}</p>` : ''}</div>
        <button type="button" class="go" data-do="generate">${esc(this.t('generate'))}</button>
        <p class="small">${esc(this.t('images_hint', { images }))}</p>
      </aside>
      <div class="dock"><span><b>${esc(title)}</b>, ${esc(line)}</span><button type="button" class="go" data-do="generate">${esc(this.t('generate'))}</button></div>
    </main>`;
  }

  cardsView() {
    const { set } = this.data;
    if (set.error) {
      return `<main class="set"><h1>${esc(this.t('failed_title'))}</h1><p class="alert" role="alert">${esc(this.t(`error.${set.error}`))}</p><div class="actions"><button type="button" class="btn main" data-do="view" data-value="create">${esc(this.t('back'))}</button></div></main>`;
    }
    const { ready } = this;
    const cards = set.cards.length ? set.cards : Array.from({ length: set.total }, (_, i) => ({ pair: set.mode === 'classic' ? i : i >> 1, state: 'wait' }));
    const done = cards.filter((c) => c.state !== 'wait').length;
    const missing = cards.filter((c) => c.state === 'failed').length;
    const info = `${set.title}, ${this.t('n_pairs', { pairs: set.pairs })}.`;
    const line = ready ? `${info} ${missing ? this.t('missing', { n: missing }) : this.t('ready_hint')}`
      : set.cards.length ? this.t('images_done', { done, total: set.total }) : this.t('choosing');
    const card = (c, i) => `<div>${c.state === 'wait' ? WAITING : c.src ? `<img class="pic" src="${c.src}" alt="${esc(c.label)}">` : `<div class="pic failed">${esc(this.t('no_image'))}</div>`}
      <div class="name"><span>${esc(c.state === 'wait' ? this.t('in_progress') : c.label)}</span>${ready && c.state !== 'wait' ? `<button type="button" class="renew" data-do="renew" data-value="${i}" title="${esc(this.t('renew'))}" aria-label="${esc(this.t('renew_label', { label: c.label }))}">${RENEW}</button>` : ''}</div></div>`;
    const tiles = new Map();
    cards.forEach((c, i) => tiles.set(c.pair, (tiles.get(c.pair) ?? '') + card(c, i)));
    return `<main class="set">
      <div class="head"><div><h1>${esc(this.t(ready ? 'ready_title' : 'working_title'))}</h1><p aria-live="polite">${esc(line)}</p></div>
      <div class="actions">${ready
        ? `<button type="button" class="btn" data-do="zip">${esc(this.t('download'))}</button><button type="button" class="btn main" data-do="shuffle">${esc(this.t('shuffle_play'))}</button>`
        : `<button type="button" class="btn" data-do="cancel">${esc(this.t('cancel'))}</button>`}</div></div>
      ${ready ? '' : `<div class="progress" role="progressbar" aria-label="${esc(this.t('progress'))}" aria-valuemin="0" aria-valuemax="${set.total}" aria-valuenow="${done}"><div style="width: ${(done / set.total) * 100}%"></div></div>`}
      <div class="tiles ${set.mode === 'classic' ? '' : 'double'}">${[...tiles.values()].map((html) => `<div class="tile">${html}</div>`).join('')}</div>
    </main>`;
  }

  helpView() {
    const docs = DOCS[this.data.lang];
    const topics = [{ id: 'guide', label: this.t('help.guide') }, ...docs.topics];
    const topic = topics.find((x) => x.id === this.help.topic);
    const mode = this.data.modes.find((m) => m.id === topic.id);
    const turn = (step, key) => {
      const other = topics[topics.indexOf(topic) + step];
      return other ? `<button type="button" class="${key}" data-do="topic" data-value="${other.id}"><small>${esc(this.t(`help.${key}`))}</small>${esc(other.label)}</button>` : '';
    };
    return `<main class="help">
      <div class="head"><div><h1>${esc(this.t('help'))}</h1><p>${esc(this.t('help.guide_lead'))}</p></div>
        <div class="actions"><button type="button" class="btn" data-do="help_back">${esc(this.t('help.back'))}</button></div></div>
      <div class="docs">
        <div class="topics" role="group" aria-label="${esc(this.t('help.topics'))}">${topics.map((x) => `<button type="button" data-do="topic" data-value="${x.id}" aria-pressed="${x === topic}">${esc(x.label)}</button>`).join('')}</div>
        <div class="page">
          ${topic.html ? `<article class="doc">${topic.html}${mode ? `<button type="button" class="btn main" data-do="try" data-value="${mode.id}">${esc(this.t('help.try_label', { mode: mode.name }))}</button>` : ''}</article>` : `<div class="doc guide">${this.guide()}</div>`}
          <div class="pager">${turn(-1, 'prev')}${turn(1, 'next')}</div>
        </div>
      </div>
      <footer>${docs.footer}</footer>
    </main>`;
  }

  guide() {
    const pic = (name) => `<img src="${PICTURES[name]}" alt="">`;
    const steps = { create: pic('seestern') + pic('fisch'), cards: pic('trommel') + `<span class="again">${RENEW}</span>`, play: pic('ball') + back(true) };
    return `<ol class="steps">${Object.entries(steps).map(([id, art]) => `<li><span class="duo" aria-hidden="true">${art}</span><div><h2>${esc(this.t(`step.${id}`))}</h2><p>${esc(this.t(`help.${id}`))}</p></div></li>`).join('')}</ol>
      <section class="block"><h2>${esc(this.t('help.modes'))}</h2><div class="kinds">${this.data.modes.map((m) => `<article>
        <span class="duo" aria-hidden="true">${pic(m.a)}${m.digit ? `<span class="digit">${m.digit}</span>` : pic(m.b)}</span>
        <div><h3>${esc(m.name)}</h3><p>${esc(this.t(`help.mode.${m.id}`))}</p></div>
        <button type="button" class="chip" data-do="try" data-value="${m.id}" aria-label="${esc(this.t('help.try_label', { mode: m.name }))}">${esc(this.t('help.try'))}</button>
      </article>`).join('')}</div></section>
      <section class="block"><h2>${esc(this.t('help.faq'))}</h2><dl class="faq">${['time', 'wish', 'print', 'keep', 'missing', 'cancel'].map((id) => `<div><dt>${esc(this.t(`help.faq.${id}`))}</dt><dd>${esc(this.t(`help.faq.${id}_answer`))}</dd></div>`).join('')}</dl></section>`;
  }

  playView() {
    const pairs = new Set(this.cards.map((c) => c.pair)).size;
    const won = this.hits.size === pairs;
    const n = this.deck.length;
    const width = { 20: 920, 16: 720 }[n] ?? 840;
    return `<main class="play" style="max-width: ${width}px">
      <div class="status"><h1 aria-live="polite">${esc(won ? this.t('won') : this.t('found', { found: this.hits.size, pairs }))}</h1>
        <div class="actions"><span>${esc(this.t(this.moves === 1 ? 'move' : 'moves', { n: this.moves }))}</span><button type="button" class="ghost ${won ? 'sun' : ''}" data-do="shuffle">${esc(this.t(won ? 'again' : 'reshuffle'))}</button>${won ? `<button type="button" class="ghost" data-do="view" data-value="create">${esc(this.t('new_set'))}</button>` : ''}</div></div>
      <div class="board" style="--cols: ${n === 20 ? 5 : 4}">${this.deck.map((id, i) => {
        const c = this.cards[id];
        const hit = this.hits.has(c.pair);
        const up = hit || this.open.includes(i);
        const label = this.t('card', { n: i + 1, what: up ? c.label + (hit ? `, ${this.t('matched')}` : '') : this.t('hidden') });
        // Das Bild bleibt nach dem Umdrehen stehen, sonst wäre die Karte beim Zudrehen leer
        return `<button type="button" class="card ${up ? 'up' : ''} ${hit ? 'hit' : ''}" data-do="flip" data-value="${i}" aria-label="${esc(label)}"><span class="flip">${back(true)}<span class="face" aria-hidden="true">${c.src ? `<img src="${c.src}" alt="">` : esc(c.label)}</span></span></button>`;
      }).join('')}</div>
    </main>`;
  }
}

export default function ({ parentElement, data, setTriggerValue }) {
  if (!document.querySelector('link[data-memoki]')) {
    document.head.append(Object.assign(document.createElement('link'), { rel: 'stylesheet', href: FONTS }));
    document.head.lastElementChild.dataset.memoki = '';
  }
  let app = apps.get(parentElement);
  if (!app) apps.set(parentElement, (app = new MemokiApp(parentElement)));
  app.update(data, (event) => setTriggerValue('event', event));
}
