const NOW = '2026-03-12T15:00';
const GROUPS = [
  ['Your turn', ['answer now', 'answer']],
  ['Their turn', ['follow up', 'wait']],
  ["Nobody's turn", ['done']],
];
const ADVICE = {
  'answer now': 'Answer now. More than one working day has passed.',
  answer: 'Answer today. It is still within one working day.',
  'follow up': 'Follow up. They have been quiet for more than two working days.',
  wait: 'Wait. It is too soon to follow up.',
  done: 'Nothing to do. Both sides are finished.',
};
const KIND = { 'hands over': 'hands the turn over', promises: 'promises to come back', closes: 'closes' };

const list = document.querySelector('#chats');
const table = document.querySelector('#table');
const said = document.querySelector('#said');
let chats = [];
let open = null; // the chat on the table
let saved = 0; // how many of its messages came with the demo

/** Builds an element. Text always goes in as text, never as HTML. */
function el(tag, attributes = {}, ...children) {
  const node = document.createElement(tag);
  for (const [name, value] of Object.entries(attributes)) {
    if (name.startsWith('on')) node.addEventListener(name.slice(2), value);
    else if (value != null && (value !== false || name.startsWith('aria-'))) node.setAttribute(name, value === true && !name.startsWith('aria-') ? '' : value);
  }
  node.append(...children.filter((child) => child != null && child !== false));
  return node;
}

async function api(path, body) {
  const response = await fetch(`/api${path}`, body && { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(body) });
  if (!response.ok) throw new Error(`The API answered ${response.status}`);
  return response.json();
}

const day = new Intl.DateTimeFormat('en-GB', { weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
const time = new Intl.DateTimeFormat('en-GB', { hour: '2-digit', minute: '2-digit' });
const when = (at, before) => (before && at.slice(0, 10) === before.slice(0, 10) ? time : day).format(new Date(at));
const hours = (n) => (n < 1 ? 'less than an open hour' : `${Math.round(n)} open ${Math.round(n) === 1 ? 'hour' : 'hours'}`);

function drawList() {
  list.replaceChildren(
    ...GROUPS.map(([title, actions]) => {
      const rows = chats.filter((chat) => actions.includes(chat.verdict.action));
      return el('section', {}, el('h2', {}, title, ' ', el('span', {}, rows.length)),
        el('ul', {}, ...rows.map((chat) =>
          el('li', {}, el('button', { type: 'button', 'aria-current': chat.id === open?.id, onclick: () => show(chat.id, true) },
            el('span', { class: 'who' }, chat.customer),
            chat.verdict.turn && el('span', { class: chat.verdict.action === 'answer now' ? 'wait late' : 'wait' }, hours(chat.verdict.waited_hours)),
            el('span', { class: 'about' }, chat.about))))));
    }),
  );
}

const narrow = matchMedia('(max-width: 52rem)');
const across = (side) => (side === 'customer' ? (narrow.matches ? 39 : 23.5) : narrow.matches ? 61 : 76.5);

/** The way of the ball below a message: over the net, or straight down when it stays on the same side. */
function flight(from, to) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('viewBox', '0 0 100 100');
  svg.setAttribute('preserveAspectRatio', 'none');
  svg.setAttribute('aria-hidden', 'true');
  if (to) {
    const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
    path.setAttribute('d', `M${across(from)} 0L${across(to)} 100`);
    svg.append(path);
  }
  return svg;
}

function drawTable() {
  const { messages, turns, verdict, about, customer } = open;
  const first = customer.split(' ')[0];
  const steps = messages.map((message, i) => {
    const before = turns[i - 1]?.side;
    const after = turns[i]?.side;
    // "Great, thanks" does not touch the ball when the other side has it.
    const from = message.kind === 'closes' ? after : message.by;
    return el('li', { class: `${message.by}${verdict.turn?.because === i ? ' shows' : ''}` },
      before && before !== message.by && flight(before, before),
      el('div', { class: 'card' },
        el('p', { class: 'meta' }, message.by === 'shop' ? 'Shop' : first, ', ', when(message.at, messages[i - 1]?.at)),
        el('p', { class: 'text' }, message.text),
        el('p', { class: 'kind' }, KIND[message.kind], i >= saved ? ', read by its words' : '')),
      el('div', { class: 'gap' }, flight(from, after)));
  });
  const side = verdict.turn?.side ?? 'nobody';
  const name = { shop: "The shop's turn", customer: `${first}'s turn`, nobody: "Nobody's turn" }[side];

  table.replaceChildren(
    el('h2', {}, about),
    el('ol', {}, ...steps),
    el('div', { class: `result ${side}` },
      el('span', { class: 'ball', 'aria-hidden': 'true' }),
      el('p', {}, el('strong', {}, name), verdict.turn && el('span', {}, `Since ${when(verdict.turn.since)}, ${hours(verdict.waited_hours)}`), el('span', {}, ADVICE[verdict.action]))),
    addForm(),
  );
  said.textContent = `${about}: ${name}. ${ADVICE[verdict.action]}`;
}

function addForm() {
  const side = (value, label, checked) => el('label', {}, el('input', { type: 'radio', name: 'by', value, checked }), el('span', {}, label));
  const next = open.verdict.turn?.side ?? 'customer';
  return el('form', { onsubmit: add },
    el('h3', {}, 'What if someone writes now?'),
    el('div', { class: 'sides' }, side('customer', open.customer.split(' ')[0], next === 'customer'), side('shop', 'Shop', next === 'shop')),
    el('label', { class: 'field' }, el('span', {}, 'Message'), el('input', { name: 'text', required: true, maxlength: 300, autocomplete: 'off', placeholder: next === 'shop' ? "I'll check and call you tomorrow" : 'Thanks, that is all I need' })),
    el('div', { class: 'buttons' }, el('button', { type: 'submit' }, 'Add message'),
      open.messages.length > saved && el('button', { type: 'button', class: 'plain', onclick: () => show(open.id) }, 'Start again')),
    el('p', { class: 'note' }, 'In the demo it is always Thursday 12 March, 15:00. Nothing is saved. New messages are read by key words, not by the model.'));
}

async function add(event) {
  event.preventDefault();
  const form = event.currentTarget;
  const { by, text } = Object.fromEntries(new FormData(form));
  if (!text.trim()) return;
  try {
    Object.assign(open, await api('/turn', { now: NOW, messages: [...open.messages, { by, text: text.trim(), at: NOW }] }));
    drawTable();
    table.querySelector('.result').scrollIntoView({ block: 'center' });
    table.querySelector('input[name=text]').focus({ preventScroll: true });
  } catch {
    form.querySelector('.note').textContent = 'That did not work. The chat may be too long, or the API is not answering.';
  }
}

async function show(id, chosen) {
  open = { ...chats.find((chat) => chat.id === id), ...(await api(`/chats/${id}`)) };
  saved = open.messages.length;
  drawList();
  drawTable();
  if (chosen) {
    list.querySelector('[aria-current=true]').focus();
    if (narrow.matches) table.scrollIntoView();
  }
}

narrow.addEventListener('change', () => open && drawTable());

try {
  chats = await api('/chats');
  await show(chats[0].id);
} catch {
  list.replaceChildren(el('p', {}, 'The API is not answering, so there are no chats to show. Try again in a minute.'));
}
