# Whose Turn

**Demo with invented chats:** a small Python API that reads sales chats and says who owes the next message, since when, and which message shows it.

![A chat drawn as a table tennis table. The ball ends on the shop's side, because the shop promised a price](docs/screenshot.png)

**Try it:** https://whose-turn-b5o.pages.dev

A chat goes quiet. Did the customer lose interest, or are they waiting for you? The last message alone does not tell. "Great, thanks" needs no answer, and "I'll ask the driver" means that the shop still owes one. This is not a bot: it only reads, and it never writes to anyone.

## Run it

You need [uv](https://docs.astral.sh/uv/). No account and no keys.

```sh
uv run dev.py
```

Then open http://localhost:8000. The API describes itself at http://localhost:8000/api/docs.

## How it works

```mermaid
flowchart LR
  C[Chat] --> R["Reading: what does each message do?"]
  R -->|hands over, promises, closes| T[Rules: whose turn, since when]
  T --> H[Opening hours: how long is that]
  H --> A[Answer, follow up, wait or done]
```

| File | Lines | What it does |
| --- | --- | --- |
| `src/turns.py` | 41 | The rules. Start here |
| `src/hours.py` | 17 | Counts only the hours in which the shop is open |
| `src/words.py` | 16 | Reads a message by key words, for chats that you send |
| `src/app.py` | 78 | The three requests, with FastAPI |
| `evals/` | | The prompt for the model, the right answers and the score |
| `site/` | | The page: HTML, CSS and JavaScript, with nothing to build |

**Stack:** Python, FastAPI, Pydantic and pytest, on Cloudflare Workers and Pages. The chats were read by Gemma 4 on Workers AI.

This demo runs on Cloudflare. For production apps I use Supabase and Vercel.

### The API

| Request | Answer |
| --- | --- |
| `GET /api/chats` | The chats of the demo, the most urgent first |
| `GET /api/chats/{id}` | One chat, with whose turn it was after every message |
| `POST /api/turn` | The same for a chat you send. Nothing is saved |

```sh
curl localhost:8000/api/turn -H 'content-type: application/json' -d '{
  "now": "2026-03-10T15:00",
  "messages": [
    {"by": "customer", "at": "2026-03-10T10:00", "text": "Do you deliver to Leeds?"},
    {"by": "shop", "at": "2026-03-10T11:00", "text": "Let me check with the driver"}
  ]
}'
```

## Three decisions

**1. The model reads, the code decides.** A message can do only three things: hand the turn over, promise to come back, or close. Saying which one takes understanding, so a model does it. Whose turn that makes it, since when and how late is arithmetic, so it is code: the same chat always gives the same answer, and a test can check it.

**2. The model had to beat something simple.** The easy rule is "whoever did not write last". I also wrote a reader with a few key words. On 18 chats with known answers:

| Way of reading | Right at the end of the chat | Right after every message |
| --- | --- | --- |
| Whoever did not write last | 11 of 18 | 57 of 76 |
| Key words | 15 of 18 | 68 of 76 |
| Model | **18 of 18** | **74 of 76** |

Ten of those chats are the ones in the demo, which I looked at while writing the prompt. The other eight were kept aside, and there the model made no mistake. It is a small exam with clean, short, invented English. Real chats have typos, voice messages and two subjects at once, so I would expect less.

**3. The clock starts when the turn changes sides.** If the customer asks on Monday and the shop says "I'll check" on Tuesday, the customer has waited since Monday. Asking again does not start the clock again either. And only opening hours count: a question sent on Sunday night is not late on Monday at nine.

## Tests

```sh
uv run pytest
uv run evals/run.py          # the table above, from the recorded readings
uv run evals/run.py --live   # asks the model again, needs CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN
```

The tests cover the rules, the opening hours, bad input, and that the numbers on the page are the measured ones. I looked at the page by hand in Chromium, on a desktop and a phone size. There are no automatic browser tests.

## Put it on Cloudflare

Everything used here exists on the free plan.

```sh
npm install
npx wrangler login
npx wrangler pages project create whose-turn --production-branch main
npm run deploy
```

The free plan allows about 10 ms of processor time per request. Outside Cloudflare, in Pyodide, a chat of 60 long messages took 2 to 5 ms. The live copy is slower: over the first 11 requests the median was 17 ms and the slowest took 67 ms. All of them were answered, but with many visitors at once the free plan may refuse some.

## Left out

- **A connection to WhatsApp or any other app.** Chats come in as JSON.
- **The model for chats that you send.** The page is public, so it uses the key words, which are free and instant. The page says so.
- **Two subjects in one chat.** There is one ball. A customer with two open questions counts as one turn.
- **Sign-in and storage.**

Built by me with AI coding agents.

Typeface: [Barlow](https://github.com/jpt/barlow), under the SIL Open Font License.
