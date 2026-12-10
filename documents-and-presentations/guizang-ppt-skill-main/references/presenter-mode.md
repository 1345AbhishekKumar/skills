# Presenter Mode & Speaker Notes Contract

Load this document when creating any presentation intended for live delivery. The goal is not merely copying slide text into speaker notes, but structuring slides, speech, transitions, timing, and stage controls into a rehearsal-ready and recoverable narrative thread.

## 1. Plan "What to Show" and "What to Say" Concurrently

Before writing HTML, draft a structured matrix. Only populate columns supported by user outlines, raw materials, or confirmed stage info:

| Slide # | `data-slide-id` | Section | Slide Purpose | Audience View Content | Speaker Talking Points | Target Minutes | Transition | Optional Stage Context |
|---|---|---|---|---|---|---:|---|---|

- **Audience View Content**: Conclusions, evidence, structures, or visuals that the audience must read at this exact moment.
- **Speaker Talking Points**: Context, examples, decision rationales, tone, and nuances—never recite slide text verbatim.
- **Transition**: Explains why the next slide follows immediately; avoid simply saying "Next slide".
- **Optional Stage Context**: Pauses, audience prompts, demo, video cues, confidential flags, slide-trigger moments, fallback plans, or pronunciations.

Default to "teleprompter cue cards", not verbatim word-for-word scripts, unless the user explicitly requests full oral scripts.

## 2. Ingesting Outlines into Presenter Mode

Extract structure from user outlines, project logs, and notes without hallucinating unverified stage facts:

- Established chapter titles or clearly deduced sequences: write into `section`.
- Provided total duration or slide-by-slide pacing: specify `minutes`, keeping total duration under 90% of available slot.
- Explicit notes on pauses, Q&A, demos, videos, delivery cues, trigger points, or fallback paths: write into corresponding optional fields.
- Explicit auto-advance requests: populate `autoAdvanceSeconds`.
- For unprovided information: never guess or write placeholder text ("TBD") into the presenter UI; omit the field. The UI displays dashes `—` for missing durations and hides optional modules entirely.
- If slides are added dynamically without notes, the presenter UI displays a neutral dash `—` without fabricated text; the validator will flag the discrepancy.

`minutes` represents delivery planning, while `autoAdvanceSeconds` controls automated playback. Never assume a 1-minute slide should auto-advance after 60 seconds.

## 3. Stable Slide IDs

Every slide must declare a unique, semantic, and permanent ID:

```html
<section class="slide ..." data-slide-id="codepilot-capabilities">
```

- Use lowercase English slugs: `cover`, `codepilot-capabilities`, `demo-workflow`, `closing`.
- Preserve original IDs when reordering slides; change only if slide semantics change fundamentally.
- Never use page numbers as IDs. Speaker notes modified in browser persist by ID to prevent misalignments after reordering.

## 4. `SPEAKER_NOTES` Data Contract

Maintain a record corresponding to each slide ID in the deck in exact presentation order:

```js
const SPEAKER_NOTES = [
  {
    id: 'codepilot-capabilities',
    title: 'What CodePilot Can Do',
    section: 'CodePilot',
    minutes: 0.9,
    purpose: 'Build complete product mental model before diving into implementation',
    talk: [
      'Frame capabilities through user actions rather than low-level Harness architecture',
      'Establish full product landscape using 4 screenshots: Home, Multi-model, Skills, and Sidebar',
      'Emphasize how models, tools, and context collaborate within the same unified workflow'
    ],
    transition: 'Once audience understands product form, explain why we chose this architecture',
    cue: 'Point across 4 capability zones in screenshot order',
    advance: 'Advance slide after delivering "unified workflow"'
  }
];
window.__SPEAKER_NOTES__ = SPEAKER_NOTES;
```

Required Fields:

- `id`, `title`, `purpose`, `talk`, `transition`.
- `talk` defaults to 3–5 items, each conveying a single thought; cover, section, and pure transition slides can be shorter.

Optional Fields:

| Field | Purpose | Fallback when Absent |
|---|---|---|
| `section` | Chapter title and progress | Hides section row |
| `minutes` | Suggested talking duration in minutes | Displays `—` |
| `cue` | Pause, Demo, Video, and Sensitive info callouts | Hidden |
| `interaction` | Live Q&A, show of hands, polling | Hidden |
| `delivery` | Tone, emphasis, cadence, or pause cues | Hidden |
| `advance` | Manual slide-advance cue phrase or gesture | Hidden |
| `fallback` | Contingency script if demo/video/network fails | Hidden |
| `pronunciation` | Phonetic guide for names, acronyms, foreign terms | Hidden |
| `autoAdvanceSeconds` | Slide auto-advance dwell time (overrides global) | Uses global interval or disabled |

`cue`, `interaction`, `delivery`, `advance`, `fallback`, and `pronunciation` accept strings or string arrays.

## 5. Presenter View Interface Behavior

- Standard presentation bottom-right bar displays `P Presenter Mode`, avoiding detached floating buttons.
- Clicking opens presenter view in the current window and launches a detached audience window.
- Two-column main view: Left preview, Right notes; left column stacks current slide on top and next slide below.
- Both current and next slide iframes strictly maintain a `16:9` aspect ratio. Under limited screen space, scale down proportionally with padding; never crop, squeeze, or reflow inner text.
- Preview iframes load HTML only on initial mount; slide navigation updates page numbers via `postMessage` without re-fetching or reloading the document.
- Small screens prioritize shrinking the next-slide preview to preserve space for current slide.
- Bottom status bar contains 3 segments: Left tracks `Elapsed / Current Slide / Remaining or Overtime`, Center hosts two control rows (Row 1: `First / Prev / Next / Last`, Row 2: `Start/Pause Timer / Reset Timer / Rehearse`), Right shows `Slide # / Total` and percentage. Do not repeat slide titles in the footer. Timer buttons must explicitly state "Start Timer / Resume Timer / Reset Timer".
- `Auto Advance` resides in top-right status area without crowding bottom controls.
- `Grid View` button sits adjacent to "Current Slide" title. Opening replaces the preview zone with an inline grid of cards showing slide number, title, section, and progress. Clicking a card navigates and restores previews. `ESC` toggles grid view.
- Right cards stack `Title / Purpose / Notes Draft` cleanly without merging titles into note bodies.
- Supports 3 layout presets: Balanced, Slide-first, Notes-first.
- Note edits save to `localStorage` keyed by `data-slide-id` with visible status; notes scroll to top upon slide changes and allow font size adjustments.
- Keyboard shortcuts (`Home` / `End`, arrow keys, PageUp/PageDown) mirror UI buttons; typing inside the note editor disables slide shortcuts.
- `?` shortcut opens help modal without overlapping existing dialogs; `Escape` closes active dialogs. Next-slide preview on the final slide displays "End of Presentation".
- Settings drawer uses distinct card layers: toggle switches use capsule toggles, numeric inputs use step buttons (`-` value `+`) instead of raw native checkboxes or number fields.

## 6. Timing & Rehearsal

- Timers start on explicit user click, supporting pause, resume, and reset; never start automatically upon opening.
- Simultaneously tracks total elapsed time, current slide elapsed time, planned duration, and remaining/overtime balance.
- Planned totals and estimated completion appear only when all slides declare `minutes`; partial data shows dashes `—`.
- Displays section progress when `section` is populated; displays section remaining time if all slides in the section have planned minutes.
- Rehearsal mode records actual per-slide and total duration, retaining the last 5 sessions locally.
- Rehearsal metrics summarize raw data without generating condescending "AI coach" commentary.

## 7. Auto-Advance

- Disabled by default; requires explicit user toggle.
- Configurable global interval; slide-level `autoAdvanceSeconds` takes priority when present.
- Auto-advance pauses when entering grid view, laser drawing, opening settings, tab hidden, or audience screen blacked out / white / frozen / disconnected.
- Resumes from remaining countdown upon leaving pause state; does not restart from zero.
- Halts at final slide without looping to beginning.

## 8. Laser Pointer, Drawing & Audience Screen Controls

- `L` toggles laser pointer (red dot with transient fade-out, unsaved).
- `C` toggles freehand drawing (preserved on current slide, cleared upon slide change).
- `X` clears active slide annotations.
- All coordinates normalize before transmitting to audience window, ensuring consistent rendering across differing resolutions.
- `B` toggles blackout screen, `W` toggles whiteout screen, `F` freezes/unfreezes audience view.
- When frozen, presenter can advance slides privately while audience screen stays pinned; unfreezing snaps audience view to presenter's active slide.

## 9. Audience Window Synchronization & Recovery

The template synchronizes simultaneously via window `postMessage`, `BroadcastChannel`, and `storage` events. The audience window returns acknowledgments upon load and navigation. Presenter view displays:

- **Connecting**: Audience window opened, awaiting initial handshake.
- **Synced**: Audience acknowledgment matches presenter slide index with active heartbeat.
- **Out of Sync**: Heartbeat active, but slide indices or sequence IDs mismatch.
- **Frozen**: Audience screen intentionally pinned on previous slide.
- **Disconnected**: Audience window closed or heartbeat timed out. Even if `window.closed` proxies are unreliable in certain embedded browsers, heartbeat timeouts must resolve to "Disconnected".
- **Popup Blocked**: Browser blocked opening audience window.

"Reopen Audience Window" must remain available at all times and dispatch active slide state immediately upon reconnection.

Exiting presenter mode transmits `bye`. Script-opened audience windows attempt auto-close; if blocked by browser policy, they display a dark "Presentation Ended" overlay rather than freezing on the last slide pretending presentation is ongoing.

Browsers verify software sync states only; they cannot detect physical HDMI/adapter disconnects. Always visually confirm external projection displays.

## 10. Pre-Flight Checklist & Keyboard Shortcuts

Pre-flight panel audits audience sync, popup permissions, fullscreen capability, font rendering, images, video assets, and 16:9 containment. Checklist results never falsely claim physical cables are plugged in.

| Key | Action |
|---|---|
| `L` | Laser pointer |
| `C` | Drawing tool |
| `X` | Clear annotations |
| `B` / `W` | Audience screen Blackout / Whiteout |
| `F` | Freeze / Unfreeze audience view |
| `A` | Toggle auto-advance |
| `R` | Start / Stop rehearsal |
| `?` | Open keyboard shortcut cheatsheet |

## 11. Capability Boundaries

This presenter mode relies strictly on local HTML and browser runtime capabilities without user accounts or cloud services. Never add by default:

- Real-time cloud transcription, speech-to-text, or external voice APIs.
- AI coaching evaluations or presenter grading.
- QR code live Q&A, online voting platforms, or cloud audience polling.
- Mobile remotes requiring server websocket relays.

## 12. Post-Generation Verification

```bash
node <SKILL_ROOT>/scripts/validate-presenter-mode.mjs path/to/index.html
node <SKILL_ROOT>/scripts/validate-presenter-mode.mjs path/to/index.html --target-minutes 30
```

Browser testing checklist includes: entering presenter mode, popup allowed/blocked handling, navigation without iframe reloads, inline grid replacement and selection, first/last slide navigation, end-of-deck preview states, restarting from final slide, disconnected state upon closing audience tab, sync recovery on reopen, exit broadcast and overlay, note persistence, timer controls, rehearsal history, auto-advance pause/resume, laser pointer, drawing annotations, clearing marks, blackout, whiteout, screen freeze, settings drawer, and pre-flight checklist.

Test on standard desktop and small laptop viewports: verify current and next slide previews stack vertically, both iframes maintain exact `16:9` ratios, and content does not overflow containers.

