---
name: microinteracoes-chatcn
description: >-
  Use when adding microinteractions or feedback states to AI product UIs, chat
  interfaces, or landing pages that use React and shadcn, or when mimicking
  those moments with GSAP on a static site. Covers the 30 Free chatcn
  microinteractions only.
---

# chatcn microinteractions (Free)

chatcn is a shadcn registry of AI-product UI. On top of the component kit it ships small, stateful moments with their own physics — copy, send, retry, upload, and so on. Official index: [chatcn.dev/docs/microinteractions](https://chatcn.dev/docs/microinteractions).

This skill covers the **30 Free** microinteractions only (verified against the official markdown index on 2026-12-01, America/Sao_Paulo). chatcn also ships a paid Pro catalog; it is out of scope here. Never buy, sign up, or add a paid registry or token without the user's explicit OK.

These are **React 19 + Tailwind CSS v4** source files installed into the repo. There is no vanilla, Web Component, or GSAP build. chatcn is **not open source** — do not paste its source into other kits, public registries, or a static page (see [license](https://chatcn.dev/docs/license)).

## When to use

- A React + shadcn app needs a polished feedback moment (copy, send, retry, upload, toggle, status).
- A static esbuild + GSAP landing page should *feel* like one of those moments.

## Decision tree

1. **React 19 + Tailwind v4 + shadcn** → install the Free item from the `@chatcn` registry. Read its docs page before wiring props.
2. **The moment is not in the Free list below** → stop. Use a Free stand-in or a GSAP reproduction of the *pattern*. Do not fetch paid source, do not recreate it from the preview, do not buy a license.
3. **Static / esbuild / GSAP / no React** → do not install the registry item. Reproduce the pattern (states, reduced motion, 44px targets). See [Static / GSAP sites](#static--gsap-sites).

## Install (React + shadcn)

Requirements: React 19, Tailwind CSS v4, `components.json` from `npx shadcn@latest init`.

```bash
npx shadcn@latest registry add "@chatcn=https://chatcn.dev/r/{style}/{name}.json"
# or add that entry under registries in components.json
npx shadcn@latest add @chatcn/<slug>
# equivalently: npx shadcn@latest add https://chatcn.dev/r/<slug>.json
```

`{style}` is filled from `components.json`. A current shadcn Vite preset uses `"style": "radix-nova"` (or `base-nova`); chatcn still served Free items with that value.

The CLI copies source into `components/ui/chatcn/`, writes `--chatcn-*` tokens (via `chatcn-theme`, namespaced so they do not overwrite the shadcn theme), and installs `chatcn-micro` at `src/lib/chatcn-micro.ts` — a custom spring / frame-loop helper with `useReducedMotion`. The Free micros checked in Dec 2026 needed **no** `motion` or `framer-motion` package.

Search: `npx shadcn@latest search @chatcn -q <words>`. Docs for one item: `https://chatcn.dev/docs/components/<slug>`. Do not copy code from the website or hand-edit registry JSON.

## The 30 Free microinteractions

The official site lists Free items in one block; it does not publish category pages. The groups below are a practical grouping by job, not official nav. "What it does" follows the official one-line description. Docs: `https://chatcn.dev/docs/components/<slug>`. Registry JSON: `https://chatcn.dev/r/<slug>.json`.

### Status and connection

**Run check** (`run-check`) — `npx shadcn@latest add @chatcn/run-check`

- What it does: A status mark whose spinner closes into a ring, and whose ring runs out into a check, or a cross on failure, in one pen stroke.
- When to use: A run, check or job is in flight and should resolve into a compact success or failure mark.

**Retry spin** (`retry-spin`) — `npx shadcn@latest add @chatcn/retry-spin`

- What it does: An error you retry with a flick: the arrow spins while the request is out and coasts to rest when it settles.
- When to use: An action failed and the user can retry in place; the control should spin while the retry is out.

**Cooldown ring** (`cooldown-ring`) — `npx shadcn@latest add @chatcn/cooldown-ring`

- What it does: A rate limit you can watch run out: a ring drains round the seconds left and turns into Send again at zero.
- When to use: A send or action is rate-limited and the remaining wait should drain visibly around the control.

**Reconnect strip** (`reconnect-strip`) — `npx shadcn@latest add @chatcn/reconnect-strip`

- What it does: The connection, said once: offline slides an amber strip down, reconnecting turns it blue, back online turns it green and away.
- When to use: Live connection state (offline, reconnecting, back online) should appear once as a strip, then leave.

**Done bell** (`done-bell`) — `npx shadcn@latest add @chatcn/done-bell`

- What it does: A bell that rings once when a long run finishes, with a real swing and a count on its shoulder.
- When to use: A long-running job finished and needs a one-shot completion cue, with an optional count.

### Composer and messages

**Copy flight** (`copy-flight`) — `npx shadcn@latest add @chatcn/copy-flight`

- What it does: A copy button that shows the copy happen: the block is selected line by line, the selection lifts off into the button, and it says how many lines it copied.
- When to use: The user is copying a message, code block or other text, and the copy should be visibly confirmed.

**Send morph** (`send-morph`) — `npx shadcn@latest add @chatcn/send-morph`

- What it does: Sending as a motion: the words leave the composer and travel into the bubble they become, which grows its fill and corners around them.
- When to use: Sending a chat message should be visible — the words leave the composer and become the new bubble.

**Suggestion fly** (`suggestion-fly`) — `npx shadcn@latest add @chatcn/suggestion-fly`

- What it does: Starter prompts that go somewhere: the picked suggestion's words arc into the composer and unroll into the full prompt.
- When to use: Starter or suggested prompts should move into the composer when the user picks one.

**Attach bloom** (`attach-bloom`) — `npx shadcn@latest add @chatcn/attach-bloom`

- What it does: The composer's plus, opening like a flower: it turns into a cross and the menu blooms out of the button as a growing circle.
- When to use: The composer needs a plus or attach control whose menu grows out of the button.

**Erase wipe** (`erase-wipe`) — `npx shadcn@latest add @chatcn/erase-wipe`

- What it does: Clearing the composer as wiping a board: an eraser sweeps back and the words vanish behind it.
- When to use: Clearing the composer or a draft in one gesture.

**Chip reorder** (`chip-reorder`) — `npx shadcn@latest add @chatcn/chip-reorder`

- What it does: Context chips you put in order by hand, with neighbours making room on springs.
- When to use: Context chips, tags or attachments the user should reorder by hand.

**Auto title** (`auto-title`) — `npx shadcn@latest add @chatcn/auto-title`

- What it does: A chat that names itself in front of you, written in behind the kit's square caret.
- When to use: A chat or thread is naming itself in view.

**Kbd press** (`kbd-press`) — `npx shadcn@latest add @chatcn/kbd-press`

- What it does: Keyboard shortcuts that press: the caps go down modifier first, the key a beat later, whenever the shortcut fires.
- When to use: A keyboard shortcut should be shown pressing (modifiers first) when it fires.

**Swipe reply** (`swipe-reply`) — `npx shadcn@latest add @chatcn/swipe-reply`

- What it does: Swipe a message to reply, with a threshold you can see click.
- When to use: Reply-by-swipe on a message, with a visible threshold (typically touch).

**Message delete** (`message-delete`) — `npx shadcn@latest add @chatcn/message-delete`

- What it does: Deleting a message without a hole: it blurs away into a slim note with a draining Undo.
- When to use: Deleting a message without leaving a hole, with a short Undo window.

### Controls and chrome

**Tool toggle** (`tool-toggle`) — `npx shadcn@latest add @chatcn/tool-toggle`

- What it does: A composer tool switch that acts out its tool: the globe turns, the sun rises, the brackets spread, and the chip opens to say its name.
- When to use: Composer tools (search, image, think, and similar) should switch on and act out what they do.

**Model coin** (`model-coin`) — `npx shadcn@latest add @chatcn/model-coin`

- What it does: The model in use as a coin: switching flips the mark on its axis while the name rolls over to the new one.
- When to use: The user is switching the model in use, and the change should be a visible flip of a mark and name.

**Stretch switch** (`stretch-switch`) — `npx shadcn@latest add @chatcn/stretch-switch`

- What it does: A switch whose knob stretches and wobbles as it flips.
- When to use: A general on/off switch that should feel physical.

**Rubber tabs** (`rubber-tabs`) — `npx shadcn@latest add @chatcn/rubber-tabs`

- What it does: Tabs whose underline stretches like a rubber band.
- When to use: Tab navigation whose active underline should stretch between tabs.

**Effort dial** (`effort-dial`) — `npx shadcn@latest add @chatcn/effort-dial`

- What it does: Reasoning effort on a knob: it follows the pointer, settles into the nearest detent on a spring, lights an arc and rolls the level's name like a drum.
- When to use: The user picks a reasoning or quality level on a detented knob, not a plain select.

**Number scrub** (`number-scrub`) — `npx shadcn@latest add @chatcn/number-scrub`

- What it does: A parameter you scrub sideways like a design tool field, with stops at the values that matter.
- When to use: A numeric parameter (temperature, steps, count) should be scrubbed sideways, with stops at meaningful values.

**Seed dice** (`seed-dice`) — `npx shadcn@latest add @chatcn/seed-dice`

- What it does: A seed you can roll: a 3D die tumbles while each digit spins like a slot drum.
- When to use: The user rolls or rerolls a generation seed.

**Pin drop** (`pin-drop`) — `npx shadcn@latest add @chatcn/pin-drop`

- What it does: A pin that goes in like a pin: it falls in point first and lands with a squash, and is plucked out to unpin.
- When to use: Pinning or unpinning a chat, message or item.

**Lock grant** (`lock-grant`) — `npx shadcn@latest add @chatcn/lock-grant`

- What it does: A permission that unlocks, physically: the shackle lifts and swings open and the row turns green.
- When to use: A permission is granted or unlocked, and that change should read as a physical unlock.

**Share fold** (`share-fold`) — `npx shadcn@latest add @chatcn/share-fold`

- What it does: Sharing as folding a note: the card folds like a letter and shrinks into the link it became.
- When to use: Sharing a card, result or thread by turning it into a link.

**Pull refresh** (`pull-refresh`) — `npx shadcn@latest add @chatcn/pull-refresh`

- What it does: Pull to refresh you can feel arming: a ring draws as you pull and closes at the line.
- When to use: A feed, inbox or thread should support pull-to-refresh you can feel arming.

**Focus accordion** (`focus-accordion`) — `npx shadcn@latest add @chatcn/focus-accordion`

- What it does: An accordion where the answer comes into focus line by line.
- When to use: An accordion or FAQ where the opened answer should come into focus line by line.

**Odometer pager** (`odometer-pager`) — `npx shadcn@latest add @chatcn/odometer-pager`

- What it does: Pagination whose numbers roll past like an odometer.
- When to use: Pagination whose page numbers should roll, not just swap.

**Thumbs pour** (`thumbs-pour`) — `npx shadcn@latest add @chatcn/thumbs-pour`

- What it does: Feedback thumbs that fill like a glass, with a meniscus that sloshes and settles, and reasons that unfurl after a thumbs down.
- When to use: Message or answer feedback with thumbs up/down, and optional reasons after a thumbs down.

### Upload

**Dither upload** (`dither-upload`) — `npx shadcn@latest add @chatcn/dither-upload`

- What it does: An image upload where the picture itself is the progress.
- When to use: An image upload where progress should be the photo arriving (coarse dither → full color), not only a bar.
- Docs: [chatcn.dev/docs/components/dither-upload](https://chatcn.dev/docs/components/dither-upload)

This is the photo-reveal upload from the chatcn launch. The component draws; the host upload code reports `progress` (0–1) and `rate` (bytes/s). Pass a local object URL or same-origin address as `file.src` — the preview is local, only progress needs the server.

Props to wire (names only; read the docs for types): `file`, `progress`, `rate`, `onFiles`, `onRemove`, `error`, `onRetry`, `onReject`, `accept`, `maxSize`, `hint`, `disabled`. `accept` / `maxSize` are checked on drop, not only in the picker. A drop while busy should be swallowed so the browser does not navigate.

States: empty zone, drag-over, uploading, done, failed (picture freezes where it got to; Retry + reason), rejected (type or size, via `onReject`).

Accessibility: the zone is a real button that opens the picker; the bar is a progress bar; start, done, failed and rejected are each announced once. Reduced motion: the bar holds still and the preview steps without the crawl. The reveal opens in 350 ms; levels follow progress.

## Static / GSAP sites

Do not import the React files. Rebuild the **pattern**:

- Every state designed: idle, active / in-flight, success, failure, and the cancelled or rejected path.
- Motion has a job (state change, something moving in space, or confirming an action). Keep product UI short (chatcn aims under 300 ms; exits ~3/4 of enter). Prefer interruptible tweens or critically damped springs (`CustomEase` / `CustomWiggle` only if a gesture threw the element).
- Reduced motion: jump to the end state or a short fade; no crawl, no loop, no fly-across.
- Keyboard: real buttons and focus rings; do not animate a key-triggered control just because the pointer version moves.
- Touch targets 44px on coarse pointers.
- For a photo-reveal upload: preview is local (object URL); only the bar follows server progress. Coarse dither → finer scan → full color, tied to `progress`. Failed uploads freeze the picture and offer Retry.

Do not paste chatcn source into a GSAP page. Treat official previews as reference, not a source to transcribe.

## QA checklist

- Reduced motion: finished, still composition (`prefers-reduced-motion: reduce`).
- Keyboard and visible focus; no pointer-only action.
- Hit targets ≥ 44px on touch.
- All states actually reachable: empty, loading / progress, done, error / retry, disabled or rejected.
- Light and dark if the host UI has both.
- No console errors; no horizontal scroll.

## Pitfalls (from an install test, Dec 2026)

- `shadcn init -y` still asks for a preset unless you pass `--preset nova` (or another named preset). `--defaults` scaffolds Next.js, not Vite.
- `shadcn init -c <dir> -n <name>` can nest a folder with that name inside the cwd. Prefer `-c` alone, or create the app in a clean parent.
- `shadcn registry add` has no `-y`; writing the `registries` entry by hand is supported and quieter.
- `Unknown registry "@chatcn"` means the namespace was not in `components.json`.
- The HTML index cards can hide a paid badge in a static scrape. Trust the official markdown ([/docs/microinteractions.md](https://chatcn.dev/docs/microinteractions.md)) or the Free list in this skill. If a slug is not in the list above, do not install it.
- chatcn is not on a public component GitHub repo. The public repo is the official agent skill: [AadiXC0DE/chatcn-skills](https://github.com/AadiXC0DE/chatcn-skills) (`npx skills add AadiXC0DE/chatcn-skills`). It does not encode the never-pay rule or the GSAP path.
- In a Vite + React 19.3 + Tailwind 4 + shadcn nova/radix app, `@chatcn/run-check` and `@chatcn/dither-upload` installed and the production build succeeded. Visuals and reduced-motion were not checked in a browser.

## License (short)

Free items may be used in personal and commercial end products, including client work. chatcn is **not open source**. Do not redistribute it (or a large part of it) as a kit, registry, or design system. Official terms: [License](https://chatcn.dev/docs/license).

Maker: Aaditya Chowdhury ([chatcn.dev](https://chatcn.dev), [@AadiChowdhury7](https://x.com/AadiChowdhury7)).
