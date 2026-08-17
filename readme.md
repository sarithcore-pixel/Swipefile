cat > /mnt/user-data/outputs/project-brief.md << 'EOF'
# Project Brief: [Name TBD]

## What it is
A Windows desktop app that gives UI/UX designers instant, system-wide access to the small visual building blocks they reach for constantly — icons, simple illustrations, UI elements (buttons, badges, avatars), and color/gradient palettes — without switching tabs or leaving whatever app they're currently working in (Figma, an IDE, Photoshop, anywhere).

## The problem
Figma has solved icon search reasonably well, but only inside Figma, via plugins. The moment a designer steps outside Figma — writing the actual component in VS Code, working in Photoshop or Sketch, or just referencing something while coding — that convenience disappears entirely. Reviewers of Figma's own icon plugins note designers "constantly leave Figma to hunt icons," which shows how common this friction already is even within one app; it's worse everywhere else. On Windows specifically, there's no equivalent to Mac's IconJar to fall back on either.

## The solution
A lightweight, always-available desktop tool (global hotkey to summon, works over any app) that provides fast search and one-click insert/copy for:
1. **Icons** — search across your own saved sets, insert as SVG/PNG directly wherever your cursor is
2. **Simple illustrations & UI elements** — small reusable visual pieces (badges, avatars, simple illustrations) that follow the same fast-search-and-drop pattern as icons
3. **Color & gradient palettes** — saved swatches and gradients, one click to copy a hex code or apply a gradient, solving the same "I need this while coding, not designing" gap as icons

This deliberately stays narrower than a general asset manager (no photos, no arbitrary file types, no full file-management system) — it's specifically the small, frequently-reused visual pieces designers reach for many times a day, available system-wide rather than trapped inside one app's plugin ecosystem.

## Why this, why now
- Figma plugins prove the underlying pain is real and common enough to need solving — they just can't solve it outside Figma by definition, since a plugin is bound to its host app.
- IconJar proves designers will adopt and pay for a focused, non-Figma-bound version of this — but it's Mac-only, leaving Windows designers with no direct equivalent.
- Broadening slightly beyond "just icons" (adding UI elements and color palettes) avoids the "too thin to be exciting" problem of a pure icon tool, while staying tight enough to avoid becoming a general asset manager (which is Eagle's already-occupied territory).

## Core features (v1)
- Global hotkey to summon a fast search overlay from anywhere in Windows
- Icon library: search, tag, one-click copy/insert as SVG or PNG
- UI element library: same fast search/insert pattern for saved illustrations, badges, avatars
- Color & gradient palette library: saved swatches, one-click copy of hex/gradient values
- Personal organization: tagging and collections across all three content types

## Deferred to later phases
- Team/shared libraries
- Direct plugin-style integration inside Figma/Sketch (once there's real user traction)
- Style-matching/smart suggestions based on what's already used in a project
- Cloud sync across devices

## Tech approach
Built with Kotlin Multiplatform (Compose Multiplatform for Desktop), targeting Windows first. Local SQLite database — everything runs and stays on the user's machine, no account required to use it.

## Status
In active development, scoping the v1 feature set before development begins.
EOF
