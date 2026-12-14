---
name: corsair-affinity-publishing
description: >-
  Standard operating procedures, DTP layout rules, Book architecture, and native Affinity MCP
  scripting recipes for publishing Corsair TTRPG books in Affinity Publisher. Use whenever
  generating, laying out, automating, styling, or rendering native .afpub and .afbook publications.
---

# Corsair Affinity Publishing & MCP Automation Pipeline

This skill governs the production of commercial-grade, print-ready TTRPG books, chapters, and spreads for Corsair using **Affinity Publisher (v3.2+)**, its embedded **Model Context Protocol (MCP)** server, and JavaScript DOM scripting.

---

## 1. Golden Rules & Invariants

1. **Strict Rulebook Markdown Fidelity**:
   In accordance with repository canon rules, all content flowing into Affinity Publisher documents must maintain **verbatim fidelity** to the markdown source documents (`rulebook/**/*.md`). Never rewrite mechanics, summarize away nuances, alter die sizes, change action costs, or drift from established 518 AA lore. Layout and styling adapt for high-end tabletop aesthetics, but the technical prose remains exact.

2. **Modular Book Architecture (`.afbook`) vs. Monolithic File Trap**:
   **Never build a 200–300+ page TTRPG rulebook in a single `.afpub` file.**
   - Monolithic `.afpub` files degrade UI responsiveness, multiply save times, increase risk of project-wide file corruption, and complicate version control.
   - **The Chapter Pattern**: Author individual chapters as discrete `.afpub` files (e.g., `00_Front_Matter.afpub`, `01_Core_Mechanics.afpub`, `02_Character_Creation.afpub`, `03_Classes.afpub`).
   - **Master Container**: Assemble all chapter files inside an Affinity Book container (`.afbook`).
   - **Style Source Synchronization**: Designate `01_Core_Mechanics.afpub` (or `_Style_Source.afpub`) as the **Style Source** in the Book panel. Pushing style updates from this source harmonizes Text Styles, swatches, and Preflight Profiles across all linked chapters in seconds.
   - **Global Harvest**: The `.afbook` container automatically generates unified, cross-document Tables of Contents, Index markers, and sequential page numbers.

3. **The Mandatory MCP Preamble Handshake**:
   In every Affinity MCP session, you **MUST** call `read_sdk_documentation_topic` with `filename: "preamble"` before executing scripts or reading other SDK topics. The Affinity MCP server strictly rejects subsequent tool calls if this initial handshake is skipped.

4. **Manifest-Driven AST Pipeline & Desktop Sandbox Staging**:
   - **Never retype or hardcode markdown prose into JavaScript strings.** All chapters and reading order are governed by [`rulebook/book_manifest.yaml`](file:///c:/Users/csisz/IdeaProjects/corsair/rulebook/book_manifest.yaml).
   - **Compile Chapter AST First**: Run `python affinity/pipeline/md_to_ast.py --chapter <chapter_id>` (or `--all` / `--check`). This validates 100% file coverage and zero residual links, normalizes multi-file heading levels (`H1`–`H4`), and stages structured JSON AST blocks (`headings`, `paragraphs`, `lists`, `tables`, `callouts`) directly into `~/Desktop/corsair_generated_assets/ast/<chapter_id>.json`.
   - **Desktop Sandbox**: Affinity scripts run within an application sandbox that can only access files in `Application.userDesktopPath`. Copy visual assets from `assets/images/` to `~/Desktop/corsair_generated_assets/` before launching the Affinity JS script, and copy generated `.afpub` chapters back to `affinity/chapters/` (with spread previews in `affinity/previews/`).

5. **2-Column Baseline Grid & Continuous Flow**:
   - TTRPG rulebooks rely on 2-column spreads for readability. Always activate and snap body text to the **Document Baseline Grid** (e.g., 13 pt grid for 10.5 pt text with 13 pt leading). This keeps horizontal lines aligned across columns and spreads even when broken by subheadings or tables.
   - Never force text into isolated disconnected frames. Link frames using `DocumentCommand.createLinkTextFrame(col1, col2)` so copy flows naturally.

6. **Autonomous Visual QA Loop**:
   Never assume a scripted spread laid out cleanly. Always capture the document's `sessionUuid` from `execute_script` and immediately call `render_spread` for every generated spread. Inspect the exported base64 JPEG to verify column balance, ensure no overset text (red eye/badge), check contrast, and validate gutter clearance.

7. **Spread-Wide Column Balancing & Two-Column Density**:
   - Never allow one column to end halfway down a page while adjacent columns or facing pages are congested or overset.
   - Calculate vertical content requirements across the full facing spread. Sequence subchapters logically across Column 1 and Column 2 of both pages so that both columns reach comfortably down toward the bottom margin.
   - When placing full-width callout cards (e.g., Elevator Pitch), calculate total text line heights plus padding to ensure the bounding box never overflows or collides with the column frames below it.

---

## 2. Corsair Print Geometry & Technical Grid

All Corsair rulebooks target standard **A4 Facing Spreads** at **300 DPI** with a **3 mm bleed**.

### Mathematical Coordinate Invariants (300 DPI)

```javascript
// Document Canvas (A4 at 300 DPI)
const PW = 2480.31; // Single page width in points/pixels
const PH = 3507.87; // Single page height in points/pixels

// Margins (Asymmetric for Hardcover Binding Creep)
const M_T      = 160.0; // Top / Head Margin
const M_B      = 180.0; // Bottom / Foot Margin
const M_OUTER  = 160.0; // Outer Margin (Left on Left page, Right on Right page)
const M_GUTTER = 190.0; // Spine Gutter Margin (Right on Left page, Left on Right page)

// Column Grid
const COL_W     = 1030.0; // Standard column width
const COL_GAP   = 70.0;   // Inter-column gap
const CONTENT_W = COL_W * 2 + COL_GAP; // 2130.0 pt printable width

// Left Page Coordinates (Spread Left)
const L_COL1_X = M_OUTER;                         // 160.0
const L_COL2_X = M_OUTER + COL_W + COL_GAP;       // 1260.0

// Right Page Coordinates (Spread Right: Offset by PW)
const R_COL1_X = PW + M_GUTTER;                   // 2670.31
const R_COL2_X = PW + M_GUTTER + COL_W + COL_GAP; // 3770.31
```

### 2.1. Preamble & Author Note Layout
Author notes, prefaces, and preambles (e.g., `Acknowledgments.md`) should use an elegant, centered **single-column layout** (`w = 1750 pt` on 2480 pt A4, centered at `x = 365 pt`) rather than two columns. Personal acknowledgments, special thanks, and legal licensing must flow continuously within this single story, separated by clean headings or subtle rules rather than disjointed colored alert boxes.

---

## 3. The Locked-In House Style — "Corsair Hull & Datapad" (Specimen L)

All Affinity Publisher chapters must implement the approved **Corsair Hull & Datapad** house style established in [`affinity/designs/Specimen_L_Corsair_Grit.afpub`](file:///c:/Users/csisz/IdeaProjects/corsair/affinity/designs/Specimen_L_Corsair_Grit.afpub) and [`affinity/designs/scripts/specimen_l_corsair_grit.js`](file:///c:/Users/csisz/IdeaProjects/corsair/affinity/designs/scripts/specimen_l_corsair_grit.js).

### 3.1. Palette Tokens
```javascript
const { RGBA8 } = require('/colours.js');

const colGlacier    = RGBA8(238, 243, 249);       // #EEF3F9 Base page ground
const colSphereVeil = RGBA8(242, 247, 253, 145);  // Soft glacier veil over bg_sphere.jpg
const colWhite      = RGBA8(255, 255, 255);       // #FFFFFF Banner & callout light text
const colCardGlass  = RGBA8(255, 255, 255, 232);  // Table odd rows
const colIceTint    = RGBA8(228, 238, 249, 234);  // Table even rows
const colHull       = RGBA8(11, 25, 46);          // #0B192E Deep Hull Navy (banners, drop shadows, bold ink)
const colBodyInk    = RGBA8(23, 37, 59);          // #17253B Body prose ink
const colCobalt     = RGBA8(0, 91, 181);          // #005BB5 Cobalt Blue (H1/H2 gradient end, table headers, accents)
const colCerulean   = RGBA8(2, 132, 199);         // #0284C7 Cerulean (banner divider, secondary blue)
const colSkyBright  = RGBA8(56, 189, 248);        // #38BDF8 Chapter subtitle on dark hull banner
const colOrange     = RGBA8(242, 92, 5);          // #F25C05 Re-Entry Blaze Orange (H3/H4 banners, key rules)
const colOrangeDeep = RGBA8(198, 65, 0);          // #C64100 Deep Blaze (H3/H4 gradient end, inline code/keywords)
const colSlate      = RGBA8(84, 102, 128);        // #546680 Secondary metadata
const colBorder     = RGBA8(178, 198, 222);       // #B2C6DE Structural hairlines & table borders
```

### 3.2. Typography Fonts & Roles
Install bundled project fonts from `assets/fonts/` (`Goldman-Bold.ttf`, `ChakraPetch-Bold.ttf`, `ChakraPetch-SemiBold.ttf`, `ChakraPetch-Regular.ttf`). **Affinity MCP Gotcha**: `Font` objects expose `.postscriptName` and `.weight` (NOT `.styleName`), so always resolve font weights via `resolveFontByName`:

```javascript
const { FontFamily } = require('/fonts.js');

function resolveFontByName(familyName, preferBold = true) {
    const fam = FontFamily.all.find(f => f.name === familyName);
    if (!fam) return null;
    const cands = [];
    for (let i = 0; i < 16; i++) {
        try {
            const f = fam.getFont(i);
            if (!f) break;
            const ps = (f.postscriptName || String(f) || '').toLowerCase();
            cands.push({ f, ps, weight: Number(f.weight || 0) });
        } catch (e) { break; }
    }
    if (!cands.length) return null;
    if (preferBold) {
        return (cands.find(c => c.ps.includes('bold') && !c.ps.includes('semi'))
            || cands.find(c => c.weight >= 700)
            || cands[cands.length - 1]).f;
    }
    return (cands.find(c => c.ps.includes('semibold') || c.ps.includes('semi'))
        || cands.find(c => c.weight === 600)
        || cands[0]).f;
}

const fontHeroBold    = resolveFontByName('Goldman', true);          // Unified H1–H4 headings, card titles, pull-quotes, page folio
const fontDisplayBold = resolveFontByName('Chakra Petch', true);     // Table headers, spec headings
const fontDisplaySemi = resolveFontByName('Chakra Petch', false);    // Running headers/footers, chapter subtitles

const bahnFam     = FontFamily.all.find(f => f.name === 'Bahnschrift');
const corbelFam   = FontFamily.all.find(f => f.name === 'Corbel');
const consolasFam = FontFamily.all.find(f => f.name === 'Consolas');

const fontBody     = bahnFam     ? bahnFam.getFont(8)     : null;    // Bahnschrift Regular (33.5 px print-scale body)
const fontBodySemi = bahnFam     ? bahnFam.getFont(11)    : null;    // Bahnschrift SemiBold (GM notes)
const fontBodyBold = bahnFam     ? bahnFam.getFont(14)    : null;    // Bahnschrift Bold (inline bold terms)
const fontBodyItal = corbelFam   ? corbelFam.getFont(3)   : null;    // Corbel Italic (34.5 px inline italics)
const fontMono     = consolasFam ? consolasFam.getFont(0) : null;    // Consolas Regular
const fontMonoBold = consolasFam ? consolasFam.getFont(2) : null;    // Consolas Bold (29.5 px dice formulas & numbers)
```

### 3.3. Print-Scale Typography & Banner Hierarchy (300 DPI / 3508 px A4 Canvas)
All headings use **ALL-CAPS `Goldman Bold`** optically centered vertically inside colored banners via `goldmanCenterY`:

```javascript
// Goldman-Bold.ttf has capHeight = 588/1000, hhea.ascent = 900.
// Optically centers ALL-CAPS Goldman Bold inside visible banner height (visH = h - ruleH).
function goldmanCenterY(boxY, visH, fontSize) {
    return boxY + Math.round(visH / 2 - fontSize * 0.24);
}
```

- **H1 Chapter Opener Banner (`2160 × 228 px`)**: Battle-scarred hull plate (`banner_spaceship_hull.png`) + Winged Split Corsair Star (`icon_corsair_star.png`, `164 px` tall) + Blaze-Orange chapter numeral asset (`chapters/chapter_00.png`–`chapter_15.png`, `128 px` tall) + cerulean vertical divider + white `Goldman Bold` (`66 px`) title & `Chakra Petch SemiBold` (`25 px`, `colSkyBright`) subtitle.
- **H2 Major Section Banner (`COL_W × 76 px`)**: White `Goldman Bold` (`35 px`) on `colHull → colCobalt` linear gradient banner + `4 px` `colOrange` bottom rule + soft drop shadow.
- **H3 Subchapter Banner (`COL_W × 60 px`)**: White `Goldman Bold` (`28 px`) on `colOrange → colOrangeDeep` linear gradient banner + `3.5 px` `colHull` bottom rule.
- **H4 Minor Subhead Tag (`~480 × 46 px`)**: White `Goldman Bold` (`23 px`) on compact top-right-chamfered (`cutTR = 11`) `colOrangeDeep → colOrange` tag + `2.5 px` `colHull` bottom rule.
- **Body Prose**: `33.5 px` `Bahnschrift Regular` (`colBodyInk`, `relativeLeading: 1.38`, `spaceAfter: 16`, ~62 chars/line — standard 9.5–10 pt TTRPG print measure). Inline italics in `34.5 px` `Corbel Italic`; inline dice/mechanics in `29.5 px` `Consolas Bold`.

### 3.4. Approved Hardware Plates & Chapter Badges (`assets/images/hardware/`)
Stage all hardware plates and chapter badges into `~/Desktop/corsair_generated_assets/` (and `~/Desktop/corsair_generated_assets/chapters/`) before running Affinity scripts:
- `bg_sphere.jpg` — Cover-scaled orbital chart background beneath `colSphereVeil` (`RGBA8(242, 247, 253, 145)`).
- `icon_corsair_star.png` — Winged Split Corsair Star emblem (used in H1 chapter opener & `44 px` tall in running footer).
- `banner_spaceship_hull.png` (`2160 × 228`) — Lean 9-sliced battle-scarred hull banner for H1 chapter openers.
- `panel_hull_breach_callout.png` (`1045 × 355`) — Dark hull bulkhead callout for rules sidebars (`29.5 px` white body, `26 px` `colOrange` `Goldman Bold` title).
- `panel_rugged_datapad.png` (`1045 × 435`) — Light-screen ruggedized datapad for play examples (`31 px` `colBodyInk` body, `26 px` `colCobalt` `Goldman Bold` title).
- `panel_bulkhead_gm.png` (`1045 × 315`) — Weathered amber-trimmed bulkhead placard for GM Notes (`30.5 px` `Bahnschrift SemiBold`, `25.5 px` `colOrangeDeep` `Goldman Bold` title).
- `chapters/chapter_00.png` through `chapters/chapter_15.png` — Pre-rendered transparent Blaze-Orange industrial chapter numeral badges (regenerated via `assets/scripts/slice_chapter_numbers.py`; plates processed via `assets/scripts/process_hardware_plates.py`).

---

## 4. Master Spread Architecture

Affinity Publisher documents must establish standard master spreads using `NodeChildType.MasterSpread`:

1. **A-Master (Standard Rules Spread)**:
   - **Running Header (Verso / Left Page)**: Clean Book Title (`CORSAIR ROLEPLAYING GAME`) in `23 px` `Chakra Petch SemiBold` (`colCobalt`), underscored by a `2 px` `colBorder` hairline with a `180 × 4 px` `colOrange` accent tab. Never insert fake telemetry or slash tags.
   - **Running Header (Recto / Right Page)**: Clean Chapter Title in `23 px` `Chakra Petch SemiBold` (`colOrangeDeep`), right-aligned.
   - **Running Footers**: `2 px` `colBorder` hairline above footers, miniature `44 px` `icon_corsair_star.png` + book/chapter title (`23 px` `Chakra Petch SemiBold`, `colCobalt`), and `31 px` `Goldman Bold` (`colOrange`) folio on outer margins. Omit arbitrary volume/chapter slash tags.
   - **Page Top/Bottom Trim**: `10 px` `colCobalt` + `5 px` `colOrange` full-bleed trim bars at top and bottom edges.
2. **B-Master (Chapter Opener)**:
   - Header suppressed; full-width chapter title banner, introductory narrative deck, and bottom pagination.
3. **C-Master (Full Bleed Artwork)**:
   - Blank master without headers, footers, or margins.

```javascript
const { NodeChildrenOnly, NodeChildType } = require('/nodes.js');
const masterSpreads = Array.from(new NodeChildrenOnly(doc.rootNode.handle, NodeChildType.MasterSpread, false));
const ms = masterSpreads[0]; // A-Master
```

---

## 5. Scripting Component Recipes

### 5.1. Rectangular Callout Box with Accent Tab
```javascript
const { Shape, ShapeType, ShapeCornerType } = require('/shapes.js');
const { ShapeNodeDefinition } = require('/nodes.js');
const { Rectangle } = require('/geometry.js');
const { FillDescriptor } = require('/fills.js');

function addCalloutBox(target, x, y, w, h, bgCol, borderCol, tabCol) {
    // 1. Strictly rectangular base frame (No chamfers or octagons)
    const shape = Shape.create(ShapeType.Rectangle);
    shape.topLeft.cornerType = ShapeCornerType.None;
    shape.topRight.cornerType = ShapeCornerType.None;
    shape.bottomLeft.cornerType = ShapeCornerType.None;
    shape.bottomRight.cornerType = ShapeCornerType.None;
    const rect = new Rectangle(x, y, w, h);
    const fill = FillDescriptor.createSolid(bgCol);
    const stroke = borderCol ? FillDescriptor.createSolid(borderCol) : null;
    doc.addNode(ShapeNodeDefinition.create(shape, rect, fill, stroke, borderCol ? 1.5 : null, null), target);

    // 2. Solid vertical left accent tab
    if (tabCol) {
        const tabShape = Shape.create(ShapeType.Rectangle);
        tabShape.topLeft.cornerType = ShapeCornerType.None;
        tabShape.topRight.cornerType = ShapeCornerType.None;
        tabShape.bottomLeft.cornerType = ShapeCornerType.None;
        tabShape.bottomRight.cornerType = ShapeCornerType.None;
        doc.addNode(ShapeNodeDefinition.create(tabShape, new Rectangle(x, y, 10, h), FillDescriptor.createSolid(tabCol)), target);
    }
}
```

### 5.2. Rectangular Header Plate & Dossier Block
```javascript
function addDossierBlock(target, x, y, w, h, bgCol = colNavyCard, borderCol = colCyanDark, accentTabCol = colAmber) {
    const shape = Shape.create(ShapeType.Rectangle);
    shape.topLeft.cornerType = ShapeCornerType.None;
    shape.topRight.cornerType = ShapeCornerType.None;
    shape.bottomLeft.cornerType = ShapeCornerType.None;
    shape.bottomRight.cornerType = ShapeCornerType.None;
    const rect = new Rectangle(x, y, w, h);
    doc.addNode(ShapeNodeDefinition.create(shape, rect, FillDescriptor.createSolid(bgCol), FillDescriptor.createSolid(borderCol), 1.5, null), target);

    if (accentTabCol) {
        const tab = Shape.create(ShapeType.Rectangle);
        tab.topLeft.cornerType = ShapeCornerType.None;
        tab.topRight.cornerType = ShapeCornerType.None;
        tab.bottomLeft.cornerType = ShapeCornerType.None;
        tab.bottomRight.cornerType = ShapeCornerType.None;
        doc.addNode(ShapeNodeDefinition.create(tab, new Rectangle(x, y, 12, h), FillDescriptor.createSolid(accentTabCol)), target);
    }
}
```

### 5.3. Linked Two-Column Text Frames
```javascript
const { FrameTextNodeDefinition } = require('/nodes.js');
const { StoryBuilder } = require('/storybuilder.js');
const { DocumentCommand } = require('/commands.js');

// 1. Build Story with Content
const sb = StoryBuilder.create();
sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
// ... populate sb with headings, paragraphs, and styles ...

// 2. Create Column 1 Text Frame with the Story
const defCol1 = FrameTextNodeDefinition.createFromStoryBuilder({ x: L_COL1_X, y: 320, width: COL_W, height: 2800 }, sb);
doc.addNode(defCol1, targetSpread);
const col1Node = targetSpread.lastChild;

// 3. Create Column 2 Empty Text Frame
const sbCol2 = StoryBuilder.create();
sbCol2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
const defCol2 = FrameTextNodeDefinition.createFromStoryBuilder({ x: L_COL2_X, y: 320, width: COL_W, height: 2800 }, sbCol2);
doc.addNode(defCol2, targetSpread);
const col2Node = targetSpread.lastChild;

// 4. Thread Text Flow from Column 1 into Column 2
doc.executeCommand(DocumentCommand.createLinkTextFrame(col1Node, col2Node));
```

### 5.4. Native Table Creation (`TableTextNodeDefinition`)
```javascript
const { TableTextNodeDefinition } = require('/nodes.js');
const { HardBreakType } = require('/story.js');
const { Selection, TextSelection } = require('/selections.js');

function createTable(targetSpread, x, y, width, height, numCols, numRows, dataRows) {
    const box = { x, y, width, height };
    const def = TableTextNodeDefinition.create(box, { width: numCols, height: numRows });
    doc.addNode(def, targetSpread);
    const table = targetSpread.lastChild;

    // Populate cells via TableCell break boundaries
    // ... insert dataRows matching row/column cell order ...
}
```

---

## 6. Python MCP Dispatcher & QA Verification Template

To execute scripts and perform automated visual QA from Python, use this proven orchestration template:

```python
import urllib.request, json, threading, queue, os, shutil, base64, re

def build_affinity_publication():
    # 1. Stage Assets to Desktop Sandbox
    desktop_staging = os.path.join(os.environ['USERPROFILE'], 'Desktop', 'corsair_staging')
    os.makedirs(desktop_staging, exist_ok=True)
    # ... copy art / bitmaps into desktop_staging ...

    # 2. Establish SSE Connection
    q = queue.Queue()
    url = 'http://[::1]:6767/sse'
    req = urllib.request.Request(url, headers={'Accept': 'text/event-stream'})

    def read_sse():
        with urllib.request.urlopen(req) as resp:
            for line in resp:
                s = line.decode('utf-8').strip()
                if s.startswith('data:'):
                    try: q.put(json.loads(s[5:].strip()))
                    except: q.put(s[5:].strip())

    threading.Thread(target=read_sse, daemon=True).start()
    session_endpoint = q.get(timeout=5)
    while not isinstance(session_endpoint, str) or not session_endpoint.startswith('/'):
        session_endpoint = q.get(timeout=5)
    post_url = 'http://localhost:6767' + session_endpoint

    def send_rpc(msg):
        data = json.dumps(msg).encode('utf-8')
        r = urllib.request.Request(post_url, data=data, headers={'Content-Type': 'application/json'})
        with urllib.request.urlopen(r): pass

    def wait_for(req_id, timeout=60):
        while True:
            item = q.get(timeout=timeout)
            if isinstance(item, dict) and item.get('id') == req_id:
                return item

    # 3. Mandatory Handshake
    send_rpc({'jsonrpc': '2.0', 'id': 1, 'method': 'initialize', 'params': {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'Antigravity', 'version': '1.0.0'}}})
    wait_for(1)
    send_rpc({'jsonrpc': '2.0', 'method': 'notifications/initialized'})
    
    # Invariant: Read preamble
    send_rpc({'jsonrpc': '2.0', 'id': 2, 'method': 'tools/call', 'params': {'name': 'read_sdk_documentation_topic', 'arguments': {'filename': 'preamble'}}})
    wait_for(2)

    # 4. Execute JavaScript DOM Layout Script
    js_code = """
    // ... Javascript DOM script ...
    console.log('SESSION_UUID=' + doc.sessionUuid);
    """
    send_rpc({'jsonrpc': '2.0', 'id': 3, 'method': 'tools/call', 'params': {'name': 'execute_script', 'arguments': {'script': js_code}}})
    res = wait_for(3, timeout=90)
    output = res.get('result', {}).get('content', [{}])[0].get('text', '')

    # 5. Extract Session UUID & Copy Generated Document
    m = re.search(r'SESSION_UUID=([A-Fa-f0-9\-]+)', output)
    doc_uuid = m.group(1) if m else None

    # Mirror desktop afpub back to repository
    desktop_afpub = os.path.join(os.environ['USERPROFILE'], 'Desktop', 'Corsair_Core_Rulebook.afpub')
    dest_afpub = r"c:\Users\csisz\IdeaProjects\corsair\affinity\Corsair_Core_Rulebook.afpub"
    if os.path.exists(desktop_afpub):
        shutil.copy2(desktop_afpub, dest_afpub)

    # 6. Autonomous Visual QA Loop: Render Every Spread
    if doc_uuid:
        for spread_idx in range(4): # Loop over spreads
            send_rpc({'jsonrpc': '2.0', 'id': 10 + spread_idx, 'method': 'tools/call', 'params': {'name': 'render_spread', 'arguments': {'document_session_uuid': doc_uuid, 'spread_index': spread_idx}}})
            sp_res = wait_for(10 + spread_idx, timeout=30)
            c_list = sp_res.get('result', {}).get('content', [])
            if c_list and c_list[0].get('data'):
                img_data = base64.b64decode(c_list[0]['data'])
                preview_path = f"affinity/spread_{spread_idx}_preview.jpg"
                with open(preview_path, 'wb') as f:
                    f.write(img_data)
                print(f"Spread {spread_idx} rendered to {preview_path} for visual inspection.")

if __name__ == '__main__':
    build_affinity_publication()
```

---

## 7. Spread Inspection & Preflight Checklist

When evaluating rendered spread previews (`spread_*_preview.jpg`):

- [ ] **No Overset Text**: Programmatically verify `tf.node.textFrameInterface.textFlow.getOverflowInfo().state` is `None` or `Safe` (`TOTAL_OVERFLOWS=0`) across all tracked frames, and visually confirm no red overset markers.
- [ ] **MCP Parameter Names**: Always pass `document_session_uuid` and `spread_index` (snake_case) to `render_spread`.
- [ ] **Baseline Grid & Optical Centering**: Verify horizontal alignment of body text lines across columns and optical vertical centering (`goldmanCenterY`) of all H2/H3/H4 banner headings.
- [ ] **Gutter Creep Safety**: Confirm that all inner column text remains at least 190 pt (16 mm) away from the spine center fold.
- [ ] **Heading & Lead-In Keep Rules**: Never leave a header alone at the bottom of a column, and never start a section at the bottom of a page/column with only 1–2 lines (or a colon-terminated list lead-in) before the rest flows onto the next column/page — push the entire heading/lead-in over cleanly.
- [ ] **Two-Column Span Discipline**: Full-width (`CONTENT_W`, 2-column spanning) elements are strictly reserved for the **start** of a chapter/major essay (H1 opener banner + optional full-width italic introductory deck) or the **end** of a chapter (Chapter Summary tables). Never place 2-column spanning blocks in the middle of two-column prose flow.
- [ ] **One-Column Examples & Inline Tables**: Play examples must stay **single-column** inside 3-sliced Ruggedized Datapad boxes (`datapad_top/mid/bot.png`) or styled 1-column callout boxes. Compact reference tables that fit in 1 column go inline right next to the rules they reference; wide summary tables go at the end of the chapter, with mechanical icons placed **after** the mechanic name in Column 1.
- [ ] **Hardware Plate Safe Insets & Contrast**: Confirm text inside `panel_hull_breach_callout.png`, `panel_rugged_datapad.png`, and `panel_bulkhead_gm.png` clears all riveted bezels cleanly with high contrast.
