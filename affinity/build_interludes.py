#!/usr/bin/env python3
"""
Builds Interludes II, III, and IV as separate `.afpub` documents in the locked-in
Specimen L ("Corsair Hull & Datapad") house style using the centered single-column
literary layout (`1750 px` measure on 300 DPI A4, matching `01b_Interlude_Municipal_Roadblock.afpub`).

Targets:
  - interlude_02_post_war      -> affinity/chapters/03b_Interlude_Post_War.afpub
  - interlude_03_great_tithe   -> affinity/chapters/07b_Interlude_Great_Tithe.afpub
  - interlude_04_space_tourism -> affinity/chapters/09b_Interlude_Space_Tourism.afpub
"""

import argparse
import base64
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DESKTOP = Path(os.environ["USERPROFILE"]) / "Desktop"
DESKTOP_ASSETS = DESKTOP / "corsair_generated_assets"
SCRIPTS_DIR = REPO_ROOT / "affinity" / "designs" / "scripts"
CHAPTERS_DIR = REPO_ROOT / "affinity" / "chapters"
PREVIEWS_DIR = REPO_ROOT / "affinity" / "previews"

INTERLUDES = {
    "02": {
        "chapter_id": "interlude_02_post_war",
        "roman": "INTERLUDE II",
        "title": "Post War Head- and Heartaches",
        "afpub_name": "03b_Interlude_Post_War.afpub",
        "js_name": "build_interlude_02_specimen_l.js",
        "preview_prefix": "int02_spread_",
        "start_folio": 67,
        "default_pages": 7,
        "space_after": 18,
    },
    "03": {
        "chapter_id": "interlude_03_great_tithe",
        "roman": "INTERLUDE III",
        "title": "The Mathematics of the Great Tithe",
        "afpub_name": "07b_Interlude_Great_Tithe.afpub",
        "js_name": "build_interlude_03_specimen_l.js",
        "preview_prefix": "int03_spread_",
        "start_folio": 131,
        "default_pages": 4,
        "space_after": 16,
    },
    "04": {
        "chapter_id": "interlude_04_space_tourism",
        "roman": "INTERLUDE IV",
        "title": "Space Tourism",
        "afpub_name": "09b_Interlude_Space_Tourism.afpub",
        "js_name": "build_interlude_04_specimen_l.js",
        "preview_prefix": "int04_spread_",
        "start_folio": 191,
        "default_pages": 11,
        "space_after": 18,
    },
}


def stage_assets(chapter_id: str) -> dict:
    DESKTOP_ASSETS.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [sys.executable, str(REPO_ROOT / "affinity" / "pipeline" / "md_to_ast.py"), "--chapter", chapter_id],
        check=True,
    )
    bg_src = REPO_ROOT / "assets" / "images" / "backgrounds" / "bg_sphere.jfif"
    bg_dst = DESKTOP_ASSETS / "bg_sphere.jpg"
    if bg_src.exists() and not bg_dst.exists():
        shutil.copy2(bg_src, bg_dst)
    hw_dir = REPO_ROOT / "assets" / "images" / "hardware"
    for fname in ["icon_corsair_star.png"]:
        src = hw_dir / fname
        if src.exists():
            shutil.copy2(src, DESKTOP_ASSETS / fname)
    ast_path = DESKTOP_ASSETS / "ast" / f"{chapter_id}.json"
    return json.loads(ast_path.read_text(encoding="utf-8"))


JS_TEMPLATE = r"""// ============================================================================
// CORSAIR CORE RULEBOOK — __ROMAN__: __TITLE_UPPER__ (SPECIMEN L)
// Centered Single-Column Literary Layout (1750 px measure on 300 DPI A4)
// Auto-generated from compiled AST (`__CHAPTER_ID__.json`) — 100% Verbatim
// ============================================================================

const { Application } = require('/application.js');
const { Document, NewDocumentOptions, RasterFormat, ColourSpaceType } = require('/document.js');
const { FontFamily } = require('/fonts.js');
const { GlyphAtts } = require('/glyphatts.js');
const { ParagraphAtts, ParagraphAlignXType } = require('/paragraphatts.js');
const { StoryBuilder } = require('/storybuilder.js');
const { Bitmap } = require('/rasterobject.js');
const { Rectangle, Transform } = require('/geometry.js');
const { Shape, ShapeType, ShapeCornerType } = require('/shapes.js');
const { ShapeNodeDefinition, FrameTextNodeDefinition, ImageNodeDefinition } = require('/nodes.js');
const { RGBA8, Gradient, ColourStop } = require('/colours.js');
const { FillDescriptor, GradientFill, GradientFillType, BlendMode } = require('/fills.js');
const { OuterShadowLayerEffect } = require('/layereffects.js');
const { Selection } = require('/selections.js');
const { DocumentCommand } = require('/commands.js');
const { LTRB } = require('/documentproperties.js');
const { File } = require('/fs.js');

const AST = JSON.parse(File.readAll(Application.userDesktopPath + '/corsair_generated_assets/ast/__CHAPTER_ID__.json').toString());
const INTERLUDE_ROMAN = '__ROMAN__';
const INTERLUDE_TITLE = '__TITLE__';
const RUNNING_TITLE   = 'Interlude — ' + INTERLUDE_TITLE;
const START_FOLIO = __START_FOLIO__;
const PAGE_COUNT = __PAGE_COUNT__;

// Note: Do not call d.close() on previously open documents, as Affinity's GUI can block on a close/save prompt.

const assetsDir  = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar     = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');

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

const fontHeroBold    = resolveFontByName('Goldman', true);
const fontDisplayBold = resolveFontByName('Chakra Petch', true);
const fontDisplaySemi = resolveFontByName('Chakra Petch', false) || fontDisplayBold;

const bahnFam     = FontFamily.all.find(f => f.name === 'Bahnschrift');
const corbelFam   = FontFamily.all.find(f => f.name === 'Corbel');
const consolasFam = FontFamily.all.find(f => f.name === 'Consolas');

const fontBody     = bahnFam     ? bahnFam.getFont(8)     : null;
const fontBodyBold = bahnFam     ? bahnFam.getFont(14)    : null;
const fontBodyItal = corbelFam   ? corbelFam.getFont(3)   : null;
const fontMonoBold = consolasFam ? consolasFam.getFont(2) : null;

const colSphereVeil = RGBA8(242, 247, 253, 145);
const colWhite      = RGBA8(255, 255, 255);
const colHull       = RGBA8(11, 25, 46);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colBorder     = RGBA8(178, 198, 222);

const opts = NewDocumentOptions.createDefault();
opts.width = 210; opts.height = 297; opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB; opts.format = RasterFormat.RGBA8;
opts.isFacing = true; opts.isMultiPage = true; opts.pageCount = PAGE_COUNT;
opts.createMaster = false; opts.marginsEnabled = true;
opts.margins = new LTRB(16, 13.5, 16, 15);

const doc = Document.createFromOptions(opts);
const spreads = Array.from(doc.spreads);
console.log('SPREAD_COUNT=' + spreads.length);

let activeSp = null;
function setSpread(sp) {
    if (activeSp !== sp) {
        doc.currentSpread = sp;
        activeSp = sp;
    }
}

const PW        = 2480.31;
const PH        = 3507.87;
const M_OUTER   = 160.0;
const M_GUTTER  = 190.0;
const CONTENT_W = 2130.0;
const SINGLE_W  = 1750.0;

const L_X  = M_OUTER;
const R_X  = PW + M_GUTTER;
const S0_X = M_GUTTER; // Single Recto page 1

const trackedFrames = [];

function toFillDesc(f) {
    if (!f) return null;
    return f instanceof FillDescriptor ? f : FillDescriptor.createSolid(f);
}

function makeLinearGrad(x, y, w, h, c1, c2) {
    const grad = Gradient.create([new ColourStop(c1, 0.0), new ColourStop(c2, 1.0)]);
    const gFill = GradientFill.create(grad, GradientFillType.Linear);
    return FillDescriptor.create(gFill, true, Transform.createScale(w, h).translate(x, y), BlendMode.Normal, false);
}

function applyDropShadow(node, col = colHull, opacity = 0.22, radius = 22.0, offset = 10.0, angle = -0.85) {
    const sh = OuterShadowLayerEffect.create();
    sh.enabled = true; sh.colour = col; sh.opacity = opacity;
    sh.radius = radius; sh.offset = offset; sh.angle = angle;
    doc.executeCommand(DocumentCommand.createSetOuterShadowLayerEffect(Selection.create(doc, [node]), sh, 0));
}

function addImage(sp, x, y, w, h, bm) {
    const imgDef = ImageNodeDefinition.create(RasterFormat.RGBA8);
    imgDef.bitmap = bm;
    imgDef.transform = Transform.createScale(w / bm.width, h / bm.height).translate(x, y);
    doc.addNode(imgDef, sp);
    return sp.lastChild;
}

function addCoverImage(sp, boxX, boxY, boxW, boxH, bm) {
    const scale = Math.max(boxW / bm.width, boxH / bm.height);
    const w = bm.width * scale, h = bm.height * scale;
    return addImage(sp, boxX + (boxW - w) / 2, boxY + (boxH - h) / 2, w, h, bm);
}

function addRect(sp, x, y, w, h, fillOrDesc, strokeCol = null, strokeW = 0) {
    const s = Shape.create(ShapeType.Rectangle);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    const stroke = strokeCol ? FillDescriptor.createSolid(strokeCol) : null;
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), toFillDesc(fillOrDesc), stroke, strokeCol ? strokeW : null, null), sp);
    return sp.lastChild;
}

function addFrame(sp, x, y, w, h, sb, label) {
    doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x, y, width: w, height: h }, sb), sp);
    const node = sp.lastChild;
    if (label) trackedFrames.push({ label, node });
    return node;
}

function mkG(font, size, col, charSpacing = 0) {
    const g = GlyphAtts.create();
    if (font) g.font = font;
    g.height = size;
    if (charSpacing) g.characterSpacing = charSpacing;
    g.brushFill = FillDescriptor.createSolid(col);
    return g;
}

function mkP(spaceBefore, spaceAfter, relLead, align = ParagraphAlignXType.Left) {
    const p = ParagraphAtts.create();
    p.spaceBefore = spaceBefore; p.spaceAfter = spaceAfter;
    p.relativeLeading = relLead; p.isSumBeforeAndAfterSpace = true;
    p.alignXType = align;
    return p;
}

function appendRuns(sb, runs, styles) {
    for (const r of runs) {
        const st = r.style || 'regular';
        if (st === 'bold') sb.setGlyphAtts(styles.bold);
        else if (st === 'italic') sb.setGlyphAtts(styles.italic);
        else if (st === 'bold_italic') sb.setGlyphAtts(styles.boldItalic);
        else if (st === 'mono') sb.setGlyphAtts(styles.mono);
        else sb.setGlyphAtts(styles.regular);
        sb.addText(r.text);
    }
}

const BODY_STYLES = {
    regular:    mkG(fontBody, 33.5, colBodyInk),
    bold:       mkG(fontBodyBold, 33.5, colHull),
    italic:     mkG(fontBodyItal, 34.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 33.5, colCobalt),
    mono:       mkG(fontMonoBold, 29.5, colOrangeDeep),
};

function decoratePageChrome(sp, pageOriginX, isVerso, folioNum, rightTitle) {
    addCoverImage(sp, pageOriginX, 0, PW, PH, bmBgSphere);
    addRect(sp, pageOriginX, 0, PW, PH, colSphereVeil);
    addRect(sp, pageOriginX, 0, PW, 10, colCobalt);
    addRect(sp, pageOriginX, 10, PW, 5, colOrange);
    addRect(sp, pageOriginX, PH - 15, PW, 5, colOrange);
    addRect(sp, pageOriginX, PH - 10, PW, 10, colCobalt);

    const contentX = pageOriginX + (isVerso ? M_OUTER : M_GUTTER);

    if (isVerso) {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sb.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, contentX, 82, 1000, 36, sb, `P${folioNum}_Head`);
        addRect(sp, contentX, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, contentX, 129, 180, 4.0, colOrange);
    } else {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colOrangeDeep, 0.05));
        sb.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sb.addText(rightTitle.toUpperCase());
        addFrame(sp, contentX + CONTENT_W - 1450, 82, 1450, 36, sb, `P${folioNum}_Head`);
        addRect(sp, contentX, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, contentX + CONTENT_W - 180, 129, 180, 4.0, colOrange);
    }

    addRect(sp, contentX, 3330, CONTENT_W, 2.0, colBorder);
    const fStarH = 44;
    const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));

    if (isVerso) {
        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX, 3346, 160, 44, sbNum, `P${folioNum}_Folio`);

        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbT.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, contentX + CONTENT_W - 950 - fStarW - 16, 3350, 950, 36, sbT, `P${folioNum}_Foot`);
        addImage(sp, contentX + CONTENT_W - fStarW, 3342, fStarW, fStarH, bmStar);
    } else {
        addImage(sp, contentX, 3342, fStarW, fStarH, bmStar);
        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.addText(rightTitle.toUpperCase());
        addFrame(sp, contentX + fStarW + 16, 3350, 1450, 36, sbT, `P${folioNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX + CONTENT_W - 160, 3346, 160, 44, sbNum, `P${folioNum}_Folio`);
    }
}

// Build ordered page slots across spreads
const PAGES = [];
let pNum = 0;
for (let sIdx = 0; sIdx < spreads.length; sIdx++) {
    const sp = spreads[sIdx];
    setSpread(sp);
    if (sIdx === 0) {
        pNum++;
        const folio = START_FOLIO + pNum - 1;
        decoratePageChrome(sp, 0, false, folio, RUNNING_TITLE);
        const cx = S0_X + (CONTENT_W - SINGLE_W) / 2;
        PAGES.push({ sp, pageIdx: pNum, folio, x: cx, topY: 388, botY: 3260 });
    } else {
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, 0, true, folio, RUNNING_TITLE);
            const cx = L_X + (CONTENT_W - SINGLE_W) / 2;
            PAGES.push({ sp, pageIdx: pNum, folio, x: cx, topY: 196, botY: 3260 });
        }
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, PW, false, folio, RUNNING_TITLE);
            const cx = R_X + (CONTENT_W - SINGLE_W) / 2;
            PAGES.push({ sp, pageIdx: pNum, folio, x: cx, topY: 196, botY: 3260 });
        }
    }
}

// --- PAGE 1 INTERLUDE OPENER BANNER ---
{
    const sp = spreads[0];
    setSpread(sp);
    const bx = PAGES[0].x, by = 178, bw = SINGLE_W, bh = 166;
    const grad = makeLinearGrad(bx, by, bw, bh, colHull, colCobalt);
    const bar = addRect(sp, bx, by, bw, bh, grad);
    applyDropShadow(bar, colHull, 0.24, 24.0, 12.0, -0.85);
    addRect(sp, bx, by, 14, bh, colOrange);
    addRect(sp, bx, by + bh - 5, bw, 5, colOrange);

    const starH = 104;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const stNode = addImage(sp, bx + 44, by + Math.round((bh - 5 - starH) / 2), starW, starH, bmStar);
    applyDropShadow(stNode, RGBA8(0, 0, 0), 0.40, 10.0, 4.0, -0.85);
    addRect(sp, bx + 68 + starW, by + 30, 2.5, bh - 65, colCerulean);

    const upTitle = INTERLUDE_TITLE.toUpperCase();
    const availW = bw - (124 + starW);
    let titleFs = 54;
    const estW = upTitle.length * titleFs * 0.78;
    if (estW > availW) titleFs = Math.max(32, Math.floor(titleFs * (availW / estW)));

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontDisplaySemi, 24, colSkyBright, 0.08));
    sb.setParagraphAtts(mkP(0, 10, 1.1));
    sb.addText(INTERLUDE_ROMAN);
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontHeroBold, titleFs, colWhite, 0.025));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(upTitle);
    addFrame(sp, bx + 96 + starW, by + 34, availW, 118, sb, 'Interlude_Title');
}

// Build single continuous StoryBuilder for all narrative paragraphs & scene breaks
const sec = AST.sections[0];
const sbStory = StoryBuilder.create();
sbStory.setToFrameTextDefaultStyle(doc.dpi, doc.format);

let firstItem = true;
for (const blk of sec.blocks) {
    if (blk.type === 'paragraph') {
        if (!firstItem) sbStory.addParagraphBreak();
        firstItem = false;
        sbStory.setParagraphAtts(mkP(0, __SPACE_AFTER__, 1.40));
        appendRuns(sbStory, blk.runs, BODY_STYLES);
    } else if (blk.type === 'thematic_break') {
        if (!firstItem) sbStory.addParagraphBreak();
        firstItem = false;
        sbStory.setParagraphAtts(mkP(12, 26, 1.20, ParagraphAlignXType.Centre));
        sbStory.setGlyphAtts(mkG(fontBodyBold, 28, colOrange, 0.12));
        sbStory.addText('◈   ◈   ◈');
    }
}

// Create linked single-column frames across all pages
const frameNodes = [];
for (let i = 0; i < PAGES.length; i++) {
    const pg = PAGES[i];
    setSpread(pg.sp);
    const h = pg.botY - pg.topY;
    let node;
    if (i === 0) {
        node = addFrame(pg.sp, pg.x, pg.topY, SINGLE_W, h, sbStory, `Interlude_P${pg.pageIdx}`);
    } else {
        const sbEmpty = StoryBuilder.create();
        sbEmpty.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        node = addFrame(pg.sp, pg.x, pg.topY, SINGLE_W, h, sbEmpty, `Interlude_P${pg.pageIdx}`);
        doc.executeCommand(DocumentCommand.createLinkTextFrame(frameNodes[i - 1], node));
    }
    frameNodes.push(node);
}

// Audit overflow on all tracked frames (including final linked frame)
let overflowCount = 0;
for (const tf of trackedFrames) {
    try {
        // For linked story frames, only check overflow on the final frame of the chain
        if (tf.label.startsWith('Interlude_P') && tf.node !== frameNodes[frameNodes.length - 1]) continue;
        const ov = tf.node.textFrameInterface.textFlow.getOverflowInfo();
        const st = ov.state.toString();
        if (st !== 'None' && st !== 'Safe') {
            console.log('OVERFLOW_DETECTED:', tf.label, st);
            overflowCount++;
        }
    } catch (e) {}
}
const lastOv = frameNodes[frameNodes.length - 1].textFrameInterface.textFlow.getOverflowInfo().state.toString();
console.log('FINAL_FRAME_OVERFLOW=' + lastOv);
console.log('TOTAL_OVERFLOWS=' + overflowCount);

console.log('SESSION_UUID=' + doc.sessionUuid);
const savePath = Application.userDesktopPath + '/__SAVE_NAME__';
doc.saveAs(savePath);
console.log('SAVED=' + savePath);
"""


def run_affinity_mcp(js_code: str, afpub_name: str, preview_prefix: str, render_previews: bool = True) -> dict:
    q: queue.Queue = queue.Queue()
    url = "http://[::1]:6767/sse"
    req = urllib.request.Request(url, headers={"Accept": "text/event-stream"})

    def read_sse():
        with urllib.request.urlopen(req) as resp:
            while True:
                raw = resp.readline()
                if not raw:
                    break
                s = raw.decode("utf-8").strip()
                if s.startswith("data:"):
                    payload = s[5:].strip()
                    try:
                        q.put(json.loads(payload))
                    except Exception:
                        q.put(payload)

    threading.Thread(target=read_sse, daemon=True).start()
    session_endpoint = q.get(timeout=10)
    while not isinstance(session_endpoint, str) or not session_endpoint.startswith("/"):
        session_endpoint = q.get(timeout=10)
    post_url = "http://[::1]:6767" + session_endpoint

    def send_rpc(msg):
        data = json.dumps(msg).encode("utf-8")
        r = urllib.request.Request(post_url, data=data, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(r, timeout=30):
            pass

    def wait_for(req_id, timeout=180):
        while True:
            item = q.get(timeout=timeout)
            if isinstance(item, dict) and item.get("id") == req_id:
                if "error" in item:
                    raise RuntimeError(f"JSON-RPC Error for id={req_id}: {item['error']}")
                return item

    send_rpc({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "Antigravity", "version": "1.0.0"}}
    })
    wait_for(1)
    send_rpc({"jsonrpc": "2.0", "method": "notifications/initialized"})
    send_rpc({
        "jsonrpc": "2.0", "id": 2, "method": "tools/call",
        "params": {"name": "read_sdk_documentation_topic", "arguments": {"filename": "preamble"}}
    })
    wait_for(2)

    send_rpc({
        "jsonrpc": "2.0", "id": 3, "method": "tools/call",
        "params": {"name": "execute_script", "arguments": {"script": js_code}}
    })
    res = wait_for(3, timeout=180)
    content = res.get("result", {}).get("content", [])
    output = "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
    print("=== AFFINITY SCRIPT OUTPUT ===")
    print(output)
    if res.get("error") or res.get("result", {}).get("isError"):
        raise RuntimeError(f"Affinity script error: {res}")

    m_uuid = re.search(r"SESSION_UUID=([A-Fa-f0-9\-]+)", output)
    m_sp = re.search(r"SPREAD_COUNT=(\d+)", output)
    m_ov = re.search(r"TOTAL_OVERFLOWS=(\d+)", output)
    m_fov = re.search(r"FINAL_FRAME_OVERFLOW=(\S+)", output)
    doc_uuid = m_uuid.group(1) if m_uuid else None
    spread_count = int(m_sp.group(1)) if m_sp else 4
    overflows = int(m_ov.group(1)) if m_ov else -1
    final_ov = m_fov.group(1) if m_fov else "Unknown"

    m_saved = re.search(r"SAVED=(.+)", output)
    desktop_afpub = Path(m_saved.group(1).strip()) if m_saved else (DESKTOP / afpub_name)
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    dest_afpub = CHAPTERS_DIR / afpub_name
    if render_previews and desktop_afpub.exists():
        shutil.copy2(desktop_afpub, dest_afpub)
        print(f"[OK] Copied {desktop_afpub} -> {dest_afpub}")

    if render_previews and doc_uuid:
        PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
        for old_p in PREVIEWS_DIR.glob(f"{preview_prefix}*.jpg"):
            old_p.unlink()
        for sp_idx in range(spread_count):
            send_rpc({
                "jsonrpc": "2.0", "id": 10 + sp_idx, "method": "tools/call",
                "params": {"name": "render_spread", "arguments": {"document_session_uuid": doc_uuid, "spread_index": sp_idx}}
            })
            sp_res = wait_for(10 + sp_idx, timeout=60)
            c_list = sp_res.get("result", {}).get("content", [])
            for item in c_list:
                if isinstance(item, dict) and item.get("data"):
                    out_jpg = PREVIEWS_DIR / f"{preview_prefix}{sp_idx}.jpg"
                    out_jpg.write_bytes(base64.b64decode(item["data"]))
                    print(f"[OK] Rendered spread {sp_idx} -> {out_jpg}")
                    break

    return {"overflows": overflows, "final_overflow": final_ov, "spread_count": spread_count}


def build_interlude(key: str, pages_override: int | None = None, render_previews: bool = True):
    cfg = INTERLUDES[key]
    stage_assets(cfg["chapter_id"])
    page_count = pages_override if pages_override is not None else cfg["default_pages"]
    stem = Path(cfg["afpub_name"]).stem
    save_name = f"{stem}_{int(time.time() * 1000)}.afpub"
    js_code = (
        JS_TEMPLATE
        .replace("__CHAPTER_ID__", cfg["chapter_id"])
        .replace("__ROMAN__", cfg["roman"])
        .replace("__TITLE__", cfg["title"])
        .replace("__TITLE_UPPER__", cfg["title"].upper())
        .replace("__START_FOLIO__", str(cfg["start_folio"]))
        .replace("__PAGE_COUNT__", str(page_count))
        .replace("__SPACE_AFTER__", str(cfg["space_after"]))
        .replace("__SAVE_NAME__", save_name)
    )
    SCRIPTS_DIR.mkdir(parents=True, exist_ok=True)
    js_path = SCRIPTS_DIR / cfg["js_name"]
    js_path.write_text(js_code, encoding="utf-8")
    shutil.copy2(js_path, DESKTOP_ASSETS / cfg["js_name"])
    print(f"\n[OK] Wrote {js_path} (pages={page_count}, target={cfg['afpub_name']})")
    return run_affinity_mcp(js_code, cfg["afpub_name"], cfg["preview_prefix"], render_previews=render_previews)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--interlude", choices=["02", "03", "04", "all"], default="all")
    ap.add_argument("--pages", type=int, default=None, help="Override page count (only when building a single interlude).")
    ap.add_argument("--no-previews", action="store_true")
    args = ap.parse_args()

    keys = ["02", "03", "04"] if args.interlude == "all" else [args.interlude]
    for k in keys:
        res = build_interlude(k, pages_override=(args.pages if len(keys) == 1 else None), render_previews=(not args.no_previews))
        print(f"RESULT[{k}]: {res}")


if __name__ == "__main__":
    main()
