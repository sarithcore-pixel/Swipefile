# Project Brief: Swipefile (working name)

## What it is
A Windows desktop app that's a genuine home for UI/UX inspiration — capture references from anywhere, arrange them on Figma-style canvases, and (eventually) pull directly from the big design-inspiration sites designers already use. One place inspiration actually lives, instead of being scattered across screenshot folders, a Figma page, and five browser tabs.

## The problem
Right now, a designer's inspiration workflow is fragmented: screenshot something interesting into a folder, paste it into a Figma page to look at later, separately browse Mobbin or Pageflows in a browser tab, bookmark a Dribbble shot somewhere else. None of it lives together, and none of it feels good to actually sit inside and think in.

## The solution
Three pillars, working as one app:

1. **Smart capture** — a global hotkey with window/element boundary detection (click to capture a clean window, no manual dragging) and native scroll capture for long panels or pages. The friction-free way things get in.
2. **Canvas boards** — an infinite pan/zoom canvas (Figma-style) where captured references get arranged freely into real moodboards, not just filed into a flat grid. The way it feels to actually work in it.
3. **Growth: direct access to big inspiration sources** — long-term, integrating directly with sites like Mobbin and Pageflows (starting with a universal "save this" mechanism that works everywhere, growing into official partnerships once there's real traction) so the big curated libraries feed into the same home instead of living in a separate tab.

## Why this, why now
No single tool currently unifies "capture your own references," "arrange them spatially," and "pull from the design libraries you already pay for or browse." Each piece exists somewhere in isolation (screenshot tools, PureRef/Eagle for boards, Mobbin/Pageflows as content sources) — nothing brings them together into one place that feels like home.

## Core features (v1)
- Global hotkey capture with window/element boundary detection
- Manual region select fallback with post-capture crop adjustment
- Native app scroll capture (stitched full-length images)
- Local library: grid view, tagging, search/filter
- Infinite canvas boards: drag, resize, rotate, multi-select, sticky notes, persisted layout

## Capture model: library-first
Every capture always lands in the unsorted library first — no board is ever forced at the moment of capture. Boards reference library items rather than owning copies, so one saved reference can live on multiple boards, or none at all, and gets organized whenever the user chooses to, not on the spot. This removes decision-pressure from the capture moment (e.g. snipping a random cool website mid-way through building an unrelated "web agency inspiration" board) while keeping organization fully available afterward through drag-and-drop from the library onto any board.

## Growth phases (post-v1)
- Browser extension for one-click saving from any website
- Universal "save to [app]" mechanism, laying groundwork for official Mobbin/Pageflows integration
- Color palette extraction from captures
- AI-based auto-tagging by screen type
- Exporting boards as image/PDF
- Team/shared boards

## Tech approach
Built with Kotlin Multiplatform (Compose Multiplatform for Desktop), targeting Windows first. Local SQLite database — everything runs and stays on the user's machine, no account required to use it.

## Status
In active development, building in stages: capture mechanics → library/organization → canvas → growth features.
