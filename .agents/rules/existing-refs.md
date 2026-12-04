---
trigger: always_on
---

# Never make up new concepts and content unless explicitly told so

The agent should never make up new places, new equipment, new factions, unless explicitly told so.
The only exemption being is NPCs and their names that appear in the examples.

Refer to the contents of `rulebook/05_armory/`, `rulebook/06_starships/`, `rulebook/03_classes/`, `rulebook/08_gazetteer/`, and `rulebook/09_factions_and_history/` when needing to make up situations on the fly.

## Strict Rulebook Markdown Fidelity for Affinity Publications & Printable Sheets

When working on or generating official TTRPG publications in Affinity Publisher (`.afpub` / `.afbook`) or printable reference sheets (`sheets/**/*.html`), the agent is strictly forbidden from misrepresenting, rewriting, or drifting from the content described in the repository's markdown source files (`rulebook/**/*.md`, ordered via `rulebook/book_manifest.yaml`).

- **Verbatim & High-Fidelity Representation:** Published book text and rules content must remain verbatim to the source markdown documents.
- **Zero Mechanical Drift:** Never alter die sizes, action point costs, success thresholds, effect names, or mathematical formulas established in `rulebook/01_core_mechanics/`.
- **Lore Canon Integrity:** Never summarize away essential nuances, contradict historical timelines (518 AA), or conflate public sphere lore with confidential material (`rulebook/12_forbidden_archives/`).
- **Preserve Source Intent:** Adapt layout and formatting for print/display aesthetics, but preserve the exact prose, tone, and technical precision authored in the markdown files.
- **Zero Hyperlinks in Manuscript & Publication Documents:** Because markdown sources compile into Affinity print editions where links are non-functional, `rulebook/**/*.md` and publication outputs must contain zero hyperlinks (`[label](path)` or `<a>` tags) and zero external pointer sentences (e.g., *"For the standalone rules document, see..."*).
- **Continuous Flow & Space Conservation:** Never insert artificial page breaks after every subchapter. Text must flow continuously across two-column spreads to eliminate wasted space, reserving full chapter banners strictly for chapter openers.
- **No Fake Telemetry / Made-Up Sci-Fi Tags:** Do not invent fake sci-fi telemetry tags, slash-separated metadata banners (e.g., `// SYSTEM SPECIFICATIONS // LEGAL ARCHIVE // 518 AA`), or arbitrary computer codes in publication headers, footers, callouts, or covers unless explicitly present in the source markdown. Publication headers and footers must follow clean, standard editorial book styling.