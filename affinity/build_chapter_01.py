#!/usr/bin/env python3
"""
Builds `affinity/chapters/01_Core_Mechanics.afpub` in the locked-in Specimen L
("Corsair Hull & Datapad") house style via Affinity Publisher MCP.
"""

import base64
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DESKTOP = Path(os.environ["USERPROFILE"]) / "Desktop"
DESKTOP_ASSETS = DESKTOP / "corsair_generated_assets"
JS_OUT_PATH = REPO_ROOT / "affinity" / "designs" / "scripts" / "build_chapter_01_specimen_l.js"
CHAPTERS_DIR = REPO_ROOT / "affinity" / "chapters"
PREVIEWS_DIR = REPO_ROOT / "affinity" / "previews"


def stage_assets() -> dict:
    subprocess.run(
        [sys.executable, str(REPO_ROOT / "affinity" / "pipeline" / "md_to_ast.py"), "--chapter", "01_core_mechanics"],
        check=True,
    )
    hw_dir = REPO_ROOT / "assets" / "images" / "hardware"
    for fname in [
        "banner_spaceship_hull.png",
        "icon_corsair_star.png",
        "panel_hull_breach_callout.png",
        "panel_rugged_datapad.png",
        "panel_bulkhead_gm.png",
    ]:
        src = hw_dir / fname
        if src.exists():
            shutil.copy2(src, DESKTOP_ASSETS / fname)

    slices_dir = hw_dir / "slices"
    for sname in ["datapad_top.png", "datapad_mid.png", "datapad_bot.png"]:
        sp = slices_dir / sname
        if sp.exists():
            shutil.copy2(sp, DESKTOP_ASSETS / sname)

    ch_dest = DESKTOP_ASSETS / "chapters"
    ch_dest.mkdir(parents=True, exist_ok=True)
    ch01 = hw_dir / "chapters" / "chapter_01.png"
    if ch01.exists():
        shutil.copy2(ch01, ch_dest / "chapter_01.png")

    # Stage rasterized mechanical SVG icons
    icon_src = REPO_ROOT / "assets" / "images" / "icons" / "mechanical" / "png"
    icon_dest = DESKTOP_ASSETS / "icons"
    icon_dest.mkdir(parents=True, exist_ok=True)
    if icon_src.exists():
        for p in icon_src.glob("*.png"):
            shutil.copy2(p, icon_dest / p.name)

    ast_path = DESKTOP_ASSETS / "ast" / "01_core_mechanics.json"
    return json.loads(ast_path.read_text(encoding="utf-8"))


JS_TEMPLATE = r"""// ============================================================================
// CORSAIR CORE RULEBOOK — CHAPTER 01: CORE MECHANICS (SPECIMEN L)
// Auto-generated from compiled AST (`01_core_mechanics.json`) — 100% Verbatim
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

const AST = __AST_JSON__;
const START_FOLIO = __START_FOLIO__;
const PAGE_COUNT = __PAGE_COUNT__;

for (const d of Array.from(Document.all)) {
    try { d.close(); } catch (e) {}
}

// 1. Load Specimen L Assets
const assetsDir    = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere   = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar       = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapter01  = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_01.png');
const bmBannerHull = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');
const bmCallout    = Bitmap.loadFromFile(assetsDir + '/panel_hull_breach_callout.png');
const bmDatapad    = Bitmap.loadFromFile(assetsDir + '/panel_rugged_datapad.png');
const bmDpTop      = Bitmap.loadFromFile(assetsDir + '/datapad_top.png');
const bmDpMid      = Bitmap.loadFromFile(assetsDir + '/datapad_mid.png');
const bmDpBot      = Bitmap.loadFromFile(assetsDir + '/datapad_bot.png');

// Load Mechanical Icons (rasterized 300 DPI PNGs from assets/images/icons/mechanical/*.svg)
const ICONS = {};
for (const k of ['hit', 'upgrade', 'downgrade', 'gambit', 'ap', 'chain', 'blocker', 'crit', 'push']) {
    ICONS[k] = Bitmap.loadFromFile(assetsDir + '/icons/' + k + '.png');
}

const colIceTint = RGBA8(228, 238, 249, 234);

// 2. Resolve Specimen L Fonts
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
const fontBodySemi = bahnFam     ? bahnFam.getFont(11)    : null;
const fontBodyBold = bahnFam     ? bahnFam.getFont(14)    : null;
const fontBodyItal = corbelFam   ? corbelFam.getFont(3)   : null;
const fontMono     = consolasFam ? consolasFam.getFont(0) : null;
const fontMonoBold = consolasFam ? consolasFam.getFont(2) : null;

// 3. Specimen L Palette Tokens
const colSphereVeil = RGBA8(242, 247, 253, 145);
const colWhite      = RGBA8(255, 255, 255);
const colCardGlass  = RGBA8(255, 255, 255, 224);
const colHull       = RGBA8(11, 25, 46);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colBorder     = RGBA8(178, 198, 222);

// 4. Create Facing-Pages A4 Document (Starts on Recto Folio 09)
const opts = NewDocumentOptions.createDefault();
opts.width = 210; opts.height = 297; opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB; opts.format = RasterFormat.RGBA8;
opts.isFacing = true; opts.isMultiPage = true; opts.pageCount = PAGE_COUNT;
opts.createMaster = false; opts.marginsEnabled = true;
opts.margins = new LTRB(16, 13.5, 16, 15);

const doc = Document.createFromOptions(opts);
const spreads = Array.from(doc.spreads);
console.log('SPREAD_COUNT=' + spreads.length);

const PW        = 2480.31;
const PH        = 3507.87;
const M_OUTER   = 160.0;
const M_GUTTER  = 190.0;
const COL_W     = 1030.0;
const COL_GAP   = 70.0;
const CONTENT_W = COL_W * 2 + COL_GAP; // 2130.0
const COL_TOP_Y = 176.0;
const COL_BOT_Y = 3290.0;

const trackedFrames = [];

// 5. Drawing Primitives
function toFillDesc(f) {
    if (!f) return null;
    return f instanceof FillDescriptor ? f : FillDescriptor.createSolid(f);
}

function makeLinearGrad(x, y, w, h, c1, c2) {
    const grad = Gradient.create([new ColourStop(c1, 0.0), new ColourStop(c2, 1.0)]);
    const gFill = GradientFill.create(grad, GradientFillType.Linear);
    return FillDescriptor.create(gFill, true, Transform.createScale(w, h).translate(x, y), BlendMode.Normal, false);
}

function applyDropShadow(node, col = colHull, opacity = 0.20, radius = 20.0, offset = 10.0, angle = -0.85) {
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

function goldmanCenterY(boxY, visH, fontSize) {
    return boxY + Math.round(visH / 2 - fontSize * 0.24);
}

function getHeadingIcons(title) {
    const t = title.trim().toUpperCase();
    if (t === 'TESTS') return ['hit'];
    if (t === 'UPGRADES AND DOWNGRADES') return ['upgrade', 'downgrade'];
    if (t === 'GAMBIT') return ['gambit'];
    if (t === 'ACTION POINTS') return ['ap'];
    if (t === 'ACTION EFFECTS') return ['chain', 'blocker'];
    if (t === 'SUCCESS EFFECTS') return ['crit', 'push'];
    if (t.startsWith('SUMMARY: TESTS')) return ['hit', 'upgrade', 'gambit'];
    if (t.startsWith('SUMMARY: SCENE')) return ['ap'];
    if (t.startsWith('SUMMARY: TACTICAL EFFECTS')) return ['chain', 'blocker', 'crit', 'push'];
    return [];
}

function getMechanicIconsForText(text) {
    const t = text.replace(/\*/g, '').trim();
    if (/^Upgrade and Downgrade/i.test(t) || /^Upgrade\s*\/\s*Downgrade/i.test(t)) return ['upgrade', 'downgrade'];
    if (/^Upgrade\b/i.test(t)) return ['upgrade'];
    if (/^Downgrade\b/i.test(t)) return ['downgrade'];
    if (/^Gambit\b/i.test(t)) return ['gambit'];
    if (/^Simple Test\b/i.test(t) || /^Contest\b/i.test(t)) return ['hit'];
    if (/^Action Points\b/i.test(t)) return ['ap'];
    if (/^Chain\b/i.test(t)) return ['chain'];
    if (/^Blocker\b/i.test(t)) return ['blocker'];
    if (/^Crit\b/i.test(t)) return ['crit'];
    if (/^Push\b/i.test(t)) return ['push'];
    return [];
}

function drawBannerIcons(sp, rightEdgeX, y, visH, iconKeys, darkPill = false) {
    if (!iconKeys || !iconKeys.length) return 0;
    const sz = Math.min(44, Math.round(visH * 0.64));
    const gap = 12;
    const totalW = iconKeys.length * sz + (iconKeys.length - 1) * gap;
    let ix = rightEdgeX - 20 - totalW;
    if (darkPill) {
        addRect(sp, ix - 10, y + Math.round((visH - sz - 10) / 2), totalW + 20, sz + 10, RGBA8(11, 25, 46, 175));
    }
    for (const k of iconKeys) {
        if (ICONS[k]) {
            addImage(sp, ix, y + Math.round((visH - sz) / 2), sz, sz, ICONS[k]);
        }
        ix += sz + gap;
    }
    return totalW + 34;
}

function addH2Banner(sp, x, y, w, rawTitle, label, h = 74, baseFontSize = 34) {
    const title = rawTitle.toUpperCase();
    const icons = getHeadingIcons(rawTitle);
    const ruleH = 4.0;
    const bar = addRect(sp, x, y, w, h, makeLinearGrad(x, y, w, h, colHull, colCobalt));
    applyDropShadow(bar, colHull, 0.18, 16.0, 8.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colOrange);
    const iconReserve = drawBannerIcons(sp, x + w, y, h - ruleH, icons, false);
    let fontSize = baseFontSize;
    const availW = w - 44 - iconReserve;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) fontSize = Math.max(20, Math.floor(baseFontSize * (availW / estW)));
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 22, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

function addH3BlazeBanner(sp, x, y, w, rawTitle, label, h = 56, baseFontSize = 26) {
    const title = rawTitle.toUpperCase();
    const icons = getHeadingIcons(rawTitle);
    const ruleH = 3.5;
    const bar = addRect(sp, x, y, w, h, makeLinearGrad(x, y, w, h, colOrange, colOrangeDeep));
    applyDropShadow(bar, colHull, 0.14, 12.0, 6.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colHull);
    const iconReserve = drawBannerIcons(sp, x + w, y, h - ruleH, icons, true);
    let fontSize = baseFontSize;
    const availW = w - 36 - iconReserve;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) fontSize = Math.max(18, Math.floor(baseFontSize * (availW / estW)));
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 18, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

function parseCellRuns(raw) {
    const runs = [];
    const re = /(\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g;
    let pos = 0, m;
    while ((m = re.exec(raw)) !== null) {
        if (m.index > pos) runs.push({ style: 'regular', text: raw.slice(pos, m.index) });
        const tok = m[0];
        if (tok.startsWith('***')) runs.push({ style: 'bold_italic', text: tok.slice(3, -3) });
        else if (tok.startsWith('**')) runs.push({ style: 'bold', text: tok.slice(2, -2) });
        else if (tok.startsWith('*')) runs.push({ style: 'italic', text: tok.slice(1, -1) });
        else if (tok.startsWith('`')) runs.push({ style: 'mono', text: tok.slice(1, -1) });
        pos = m.index + tok.length;
    }
    if (pos < raw.length) runs.push({ style: 'regular', text: raw.slice(pos) });
    return runs;
}

const TABLE_STYLES = {
    regular:    mkG(fontBody, 29.0, colBodyInk),
    bold:       mkG(fontBodyBold, 29.0, colHull),
    italic:     mkG(fontBodyItal, 30.0, colBodyInk),
    boldItalic: mkG(fontBodyBold, 29.0, colCobalt),
    mono:       mkG(fontMonoBold, 26.0, colOrangeDeep),
};

const ONE_COL_TABLE_STYLES = {
    regular:    mkG(fontBody, 26.5, colBodyInk),
    bold:       mkG(fontBodyBold, 26.5, colHull),
    italic:     mkG(fontBodyItal, 27.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 26.5, colCobalt),
    mono:       mkG(fontMonoBold, 24.5, colOrangeDeep),
};

const DATAPAD_EX_STYLES = {
    regular:    mkG(fontBody, 29.5, colBodyInk),
    bold:       mkG(fontBodyBold, 29.5, colOrangeDeep),
    italic:     mkG(fontBodyItal, 30.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 29.5, colCobalt),
    mono:       mkG(fontMonoBold, 26.5, colCobalt),
};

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

const CALLOUT_LIGHT_STYLES = {
    regular:    mkG(fontBody, 31.5, colBodyInk),
    bold:       mkG(fontBodyBold, 31.5, colHull),
    italic:     mkG(fontBodyItal, 32.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 31.5, colCobalt),
    mono:       mkG(fontMonoBold, 28.0, colOrangeDeep),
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
        addFrame(sp, contentX + CONTENT_W - 1200, 82, 1200, 36, sb, `P${folioNum}_Head`);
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
        addFrame(sp, contentX, 3346, 140, 44, sbNum, `P${folioNum}_Folio`);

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
        addFrame(sp, contentX + fStarW + 16, 3350, 1050, 36, sbT, `P${folioNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX + CONTENT_W - 140, 3346, 140, 44, sbNum, `P${folioNum}_Folio`);
    }
}

// 6. Build Ordered Columns Across All Pages
const COLUMNS = [];
let pNum = 0;
for (let sIdx = 0; sIdx < spreads.length; sIdx++) {
    const sp = spreads[sIdx];
    doc.currentSpread = sp;
    if (sIdx === 0) {
        // Page 1 (Recto Chapter Opener)
        pNum++;
        const folio = START_FOLIO + pNum - 1;
        decoratePageChrome(sp, 0, false, folio, 'Chapter 1: Core Mechanics');
        const cx = M_GUTTER;
        COLUMNS.push({ sp, page: folio, col: 1, x: cx, topY: 418, botY: COL_BOT_Y });
        COLUMNS.push({ sp, page: folio, col: 2, x: cx + COL_W + COL_GAP, topY: 418, botY: COL_BOT_Y });
    } else {
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, 0, true, folio, 'Chapter 1: Core Mechanics');
            COLUMNS.push({ sp, page: folio, col: 1, x: M_OUTER, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, col: 2, x: M_OUTER + COL_W + COL_GAP, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, PW, false, folio, 'Chapter 1: Core Mechanics');
            const rx = PW + M_GUTTER;
            COLUMNS.push({ sp, page: folio, col: 1, x: rx, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, col: 2, x: rx + COL_W + COL_GAP, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
    }
}

// --- PAGE 1 HERO H1 CHAPTER 01 OPENER BANNER ---
{
    const sp = spreads[0];
    doc.currentSpread = sp;
    const bx = M_GUTTER, banY = 156, banH = 228;
    const bNode = addImage(sp, bx, banY, CONTENT_W, banH, bmBannerHull);
    applyDropShadow(bNode, colHull, 0.26, 28.0, 14.0, -0.85);

    const starH = 164;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const starNode = addImage(sp, bx + 74, banY + Math.round((banH - starH) / 2), starW, starH, bmStar);
    applyDropShadow(starNode, RGBA8(0, 0, 0), 0.40, 12.0, 5.0, -0.85);

    const numH = 128;
    const numW = Math.round(numH * (bmChapter01.width / bmChapter01.height));
    const numX = bx + 102 + starW;
    const numNode = addImage(sp, numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapter01);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(sp, numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 66, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('CORE MECHANICS');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 25, colSkyBright, 0.06));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('TESTS, DICE POOLS & ACTION ECONOMY');
    addFrame(sp, numX + numW + 58, banY + 68, CONTENT_W - (numX + numW + 58 - bx) - 100, 130, sb, 'Ch01_H1_Title');
}

// 7. Column Flow State Machine with Widow/Orphan & Lead-In Keep Rules
let colIdx = 0;
let curY = COLUMNS[0].topY;
let frameSeq = 0;

function curCol() { return COLUMNS[colIdx]; }

function nextCol() {
    recordColEnd();
    if (colIdx < COLUMNS.length - 1) {
        colIdx++;
        curY = COLUMNS[colIdx].topY;
        doc.currentSpread = COLUMNS[colIdx].sp;
    } else {
        console.log('WARN: Reached end of allocated columns!');
    }
}

function ensureSpace(neededH) {
    if (curY + neededH > curCol().botY && curY > curCol().topY + 10) {
        nextCol();
    }
}

function estimateLines(text, charsPerLine = 52) {
    if (!text) return 1;
    const words = text.split(/\s+/);
    let lines = 1, lineLen = 0;
    for (const w of words) {
        if (lineLen > 0 && lineLen + 1 + w.length > charsPerLine) {
            lines++;
            lineLen = w.length;
        } else {
            lineLen += (lineLen > 0 ? 1 : 0) + w.length;
        }
    }
    return lines;
}

function renderParagraphBlock(blk) {
    const lineH = 46.8;
    const totalLines = estimateLines(blk.text, 52);
    const estH = Math.ceil(totalLines * lineH + 14);
    const remH = curCol().botY - curY;

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setParagraphAtts(mkP(0, 0, 1.38));
    appendRuns(sb, blk.runs, BODY_STYLES);

    if (estH <= remH) {
        const c = curCol();
        doc.currentSpread = c.sp;
        addFrame(c.sp, c.x, curY, COL_W, estH, sb, `Para_${++frameSeq}`);
        curY += estH + 14;
        return;
    }

    // Check if we can thread cleanly across the column break (>= 3 lines here, >= 2 lines next col)
    const linesHere = Math.floor((remH - 6) / lineH);
    if (linesHere >= 3 && (totalLines - linesHere) >= 2) {
        const c1 = curCol();
        doc.currentSpread = c1.sp;
        const h1 = Math.ceil(linesHere * lineH + 4);
        doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: c1.x, y: curY, width: COL_W, height: h1 }, sb), c1.sp);
        const node1 = c1.sp.lastChild;
        curY += h1;

        nextCol();
        const c2 = curCol();
        doc.currentSpread = c2.sp;
        const remLines = totalLines - linesHere;
        const h2 = Math.ceil((remLines + 1) * lineH + 14);
        const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const node2 = addFrame(c2.sp, c2.x, curY, COL_W, Math.min(c2.botY - curY, h2), sb2, `ParaCont_${++frameSeq}`);
        doc.executeCommand(DocumentCommand.createLinkTextFrame(node1, node2));
        curY += h2 + 14;
        return;
    }

    nextCol();
    const c = curCol();
    doc.currentSpread = c.sp;
    addFrame(c.sp, c.x, curY, COL_W, Math.min(c.botY - curY, estH), sb, `Para_${++frameSeq}`);
    curY += estH + 14;
}

function renderListBlock(blk) {
    const lineH = 45.8;
    let topNum = 0;
    blk.items.forEach((item, idx) => {
        const isSub = (item.indent || 0) > 0;
        const mechIcons = (!blk.ordered && !isSub) ? getMechanicIconsForText(item.text) : [];
        const hasMechIcon = mechIcons.length > 0 && ICONS[mechIcons[0]];
        const indentPx = isSub ? 38 : (hasMechIcon ? 48 : 0);
        if (blk.ordered && !isSub) topNum++;
        const prefix = (blk.ordered && !isSub) ? `${String(topNum).padStart(2, '0')}. ` : (hasMechIcon ? '' : '◈  ');
        const cpl = Math.max(40, Math.floor(50 * ((COL_W - indentPx) / COL_W)));
        const totalLines = estimateLines(prefix + item.text, cpl);
        const estH = Math.ceil(totalLines * lineH + 10);
        const afterGap = (idx === blk.items.length - 1 ? 16 : 8);

        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setParagraphAtts(mkP(0, 0, 1.35));
        if (blk.ordered && !isSub) {
            sb.setGlyphAtts(mkG(fontMonoBold, 29, colCobalt));
            sb.addText(prefix);
        } else if (!hasMechIcon) {
            sb.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sb.addText(prefix);
        }
        appendRuns(sb, item.runs, BODY_STYLES);

        const remH = curCol().botY - curY;
        if (estH <= remH) {
            const c = curCol();
            doc.currentSpread = c.sp;
            if (hasMechIcon) addImage(c.sp, c.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
            addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, estH, sb, `List_${++frameSeq}`);
            curY += estH + afterGap;
            return;
        }

        // Thread long list items cleanly across column breaks (>= 3 lines here, >= 2 lines next col)
        const linesHere = Math.floor((remH - 6) / lineH);
        if (linesHere >= 3 && (totalLines - linesHere) >= 2) {
            const c1 = curCol();
            doc.currentSpread = c1.sp;
            if (hasMechIcon) addImage(c1.sp, c1.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
            const h1 = Math.ceil(linesHere * lineH + 4);
            doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: c1.x + indentPx, y: curY, width: COL_W - indentPx, height: h1 }, sb), c1.sp);
            const node1 = c1.sp.lastChild;
            curY += h1;

            nextCol();
            const c2 = curCol();
            doc.currentSpread = c2.sp;
            const remLines = totalLines - linesHere;
            const h2 = Math.ceil((remLines + 1) * lineH + 12);
            const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            const node2 = addFrame(c2.sp, c2.x + indentPx, curY, COL_W - indentPx, Math.min(c2.botY - curY, h2), sb2, `ListCont_${++frameSeq}`);
            doc.executeCommand(DocumentCommand.createLinkTextFrame(node1, node2));
            curY += h2 + afterGap;
            return;
        }

        nextCol();
        const c = curCol();
        doc.currentSpread = c.sp;
        if (hasMechIcon) addImage(c.sp, c.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
        addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, Math.min(c.botY - curY, estH), sb, `List_${++frameSeq}`);
        curY += estH + afterGap;
    });
}

// Track Col 1's ending Y on each page so full-width tables placed at bottom of Col 2 clear both columns
const pageCol1EndY = {};
function recordColEnd() {
    const c = curCol();
    if (c.col === 1) pageCol1EndY[c.page] = curY;
}

// Flatten child blocks of an Example into discrete renderable atoms so long 1-col examples can split cleanly at column bottom if needed
function flattenExampleAtoms(childBlocks) {
    const atoms = [];
    for (const blk of childBlocks) {
        if (blk.type === 'paragraph') {
            const lines = estimateLines(blk.text, 47);
            atoms.push({ kind: 'para', runs: blk.runs, h: Math.ceil(lines * 40.2 + 14) });
        } else if (blk.type === 'callout') {
            for (const pRuns of (blk.paragraphs || [])) {
                const txt = pRuns.map(r => r.text).join('');
                const lines = estimateLines(txt, 47);
                atoms.push({ kind: 'para', runs: pRuns, h: Math.ceil(lines * 40.2 + 14) });
            }
        } else if (blk.type === 'list') {
            let topNum = 0;
            for (const item of blk.items) {
                const isSub = (item.indent || 0) > 0;
                if (blk.ordered && !isSub) topNum++;
                const prefix = (blk.ordered && !isSub)
                    ? `${String(topNum).padStart(2, '0')}. `
                    : (isSub ? '   ◈  ' : '◈  ');
                const lines = estimateLines(prefix + item.text, 45);
                atoms.push({
                    kind: 'list_item',
                    ordered: blk.ordered && !isSub,
                    prefix,
                    runs: item.runs,
                    h: Math.ceil(lines * 39.6 + 10),
                });
            }
        }
    }
    return atoms;
}

// Draw a 1-Column 3-Sliced Ruggedized Crew Field Datapad Example Box (zero bezel distortion at any height)
function drawSingleDatapadSliceBox(c, boxY, titleText, atomsSlice) {
    doc.currentSpread = c.sp;
    const scaleX = COL_W / bmDpTop.width; // 1030 / 1045
    const topCapH = Math.round(bmDpTop.height * scaleX); // ~104 px
    const botCapH = Math.round(bmDpBot.height * scaleX); // ~84 px
    const safeX = c.x + 72;
    const safeW = COL_W - 144; // 886 px

    const headBlockH = 54;
    const atomsH = atomsSlice.reduce((s, a) => s + a.h, 0) + 12;
    const padInTop = 52;
    const padInBot = 48;
    const totalBoxH = Math.max(topCapH + botCapH + 40, padInTop + headBlockH + atomsH + padInBot);
    const midH = Math.max(10, totalBoxH - topCapH - botCapH);

    // Soft drop shadow carrier behind opaque datapad interior
    const shCarrier = addRect(c.sp, c.x + 14, boxY + 14, COL_W - 28, totalBoxH - 28, colWhite);
    applyDropShadow(shCarrier, colHull, 0.20, 22.0, 10.0, -0.85);

    // Assemble 3-sliced Ruggedized Datapad (1px overlap prevents subpixel seam lines)
    addImage(c.sp, c.x, boxY, COL_W, topCapH, bmDpTop);
    addImage(c.sp, c.x, boxY + topCapH - 1, COL_W, midH + 2, bmDpMid);
    addImage(c.sp, c.x, boxY + topCapH + midH, COL_W, botCapH, bmDpBot);

    // Header Title + Divider inside Datapad Screen
    const upTitle = titleText.toUpperCase();
    let hFs = 24;
    const estHW = upTitle.length * hFs * 0.80;
    if (estHW > safeW) hFs = Math.max(17.5, Math.floor(hFs * (safeW / estHW)));

    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbH.setGlyphAtts(mkG(fontHeroBold, hFs, colCobalt, 0.02));
    sbH.setParagraphAtts(mkP(0, 0, 1.05));
    sbH.addText(upTitle);
    addFrame(c.sp, safeX, boxY + padInTop, safeW, 38, sbH, `ExH_${++frameSeq}`);
    addRect(c.sp, safeX, boxY + padInTop + 40, safeW, 1.8, colBorder);

    // Populate body atoms
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    atomsSlice.forEach((a, idx) => {
        if (idx > 0) sb.addParagraphBreak();
        const isLast = (idx === atomsSlice.length - 1);
        sb.setParagraphAtts(mkP(0, isLast ? 0 : (a.kind === 'para' ? 12 : 8), 1.34));
        if (a.kind === 'list_item') {
            if (a.ordered) {
                sb.setGlyphAtts(mkG(fontMonoBold, 26, colCobalt));
            } else {
                sb.setGlyphAtts(mkG(fontBodyBold, 28, colOrange));
            }
            sb.addText(a.prefix);
        }
        appendRuns(sb, a.runs, DATAPAD_EX_STYLES);
    });
    addFrame(c.sp, safeX, boxY + padInTop + headBlockH, safeW, atomsH + 14, sb, `ExBody_${++frameSeq}`);
    return totalBoxH;
}

function renderOneColDatapadExample(rawTitle, childBlocks) {
    const baseTitle = /^example\b/i.test(rawTitle.trim()) ? rawTitle.trim() : `Example: ${rawTitle.trim()}`;
    const atoms = flattenExampleAtoms(childBlocks);
    if (!atoms.length) return;

    const fixedChromeH = 52 + 54 + 12 + 48; // padInTop + headBlockH + buffer + padInBot = 166
    const fullH = fixedChromeH + atoms.reduce((s, a) => s + a.h, 0);

    if (curY > curCol().topY + 16) curY += 8;
    const remH = curCol().botY - curY;

    // Case 1: Entire 1-column datapad fits cleanly in the current column
    if (fullH <= remH) {
        const usedH = drawSingleDatapadSliceBox(curCol(), curY, baseTitle, atoms);
        curY += usedH + 22;
        return;
    }

    // Case 2: Long multi-item example (> 1100 px) with substantial space (>= 680 px) remaining in current column -> split cleanly into Part 1 & (Cont.)
    if (fullH > 1100 && atoms.length >= 3 && remH >= 680) {
        let accH = fixedChromeH;
        let splitIdx = 0;
        for (let k = 0; k < atoms.length - 1; k++) {
            if (accH + atoms[k].h <= remH - 12) {
                accH += atoms[k].h;
                splitIdx = k + 1;
            } else {
                break;
            }
        }
        if (splitIdx >= 2 && (atoms.length - splitIdx) >= 1) {
            const used1 = drawSingleDatapadSliceBox(curCol(), curY, baseTitle, atoms.slice(0, splitIdx));
            curY += used1;
            nextCol();
            const used2 = drawSingleDatapadSliceBox(curCol(), curY, `${baseTitle} (Cont.)`, atoms.slice(splitIdx));
            curY += used2 + 22;
            return;
        }
    }

    // Case 3: Move the whole 1-column datapad cleanly to the top of the next column
    nextCol();
    const usedH = drawSingleDatapadSliceBox(curCol(), curY, baseTitle, atoms);
    curY += usedH + 22;
}

// Render a Compact 1-Column Inline Reference Table (`COL_W = 1030 px`) right next to the rules it references!
function renderOneColTable(tblBlk) {
    const numCols = tblBlk.headers.length;
    // Compute smart proportional column widths across COL_W = 1030 px
    let colWidths;
    if (numCols === 4) {
        // e.g. Tier | Die | Hit | Role  OR  Pacing | Round | Budget | Typical Scope
        const c1Max = Math.max(tblBlk.headers[1].length, ...tblBlk.rows.map(r => (r[1] || '').replace(/[*`]/g, '').length));
        const c2Max = Math.max(tblBlk.headers[2].length, ...tblBlk.rows.map(r => (r[2] || '').replace(/[*`]/g, '').length));
        const w0 = 285;
        const w1 = c1Max <= 5 ? 130 : 165;
        const w2 = c2Max <= 5 ? 120 : 145;
        colWidths = [w0, w1, w2, COL_W - w0 - w1 - w2];
    } else if (numCols === 3) {
        colWidths = [290, 260, COL_W - 550];
    } else {
        const eq = Math.floor(COL_W / numCols);
        colWidths = Array(numCols).fill(eq);
        colWidths[numCols - 1] = COL_W - eq * (numCols - 1);
    }

    const headH = 62;
    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = (cell || '').replace(/[*`]/g, '');
            const icons = (cIdx === 0) ? getMechanicIconsForText(clean) : [];
            const iconReserve = icons.length ? (icons.length * 32 + 12) : 0;
            const cpl = Math.max(8, Math.floor((colWidths[cIdx] - 28 - iconReserve) / 13.5));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(66, Math.ceil(maxLines * 35.0 + 28));
    });
    const tableH = headH + rowHeights.reduce((a, b) => a + b, 0);

    if (curY > curCol().topY + 12) curY += 8;
    ensureSpace(tableH + 18);
    const c = curCol();
    doc.currentSpread = c.sp;

    const shadowBase = addRect(c.sp, c.x, curY, COL_W, tableH, colWhite);
    applyDropShadow(shadowBase, colHull, 0.16, 18.0, 8.0, -0.85);

    addRect(c.sp, c.x, curY, COL_W, headH, makeLinearGrad(c.x, curY, COL_W, headH, colHull, colCobalt));
    let cx = c.x;
    for (let ci = 0; ci < numCols; ci++) {
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontDisplayBold, 22.5, colWhite, 0.04));
        sbH.setParagraphAtts(mkP(0, 0, 1.15));
        sbH.addText(tblBlk.headers[ci].toUpperCase());
        addFrame(c.sp, cx + 14, curY + 17, colWidths[ci] - 28, 34, sbH, null);
        cx += colWidths[ci];
    }

    let ry = curY + headH;
    tblBlk.rows.forEach((row, rIdx) => {
        const rh = rowHeights[rIdx];
        const bg = rIdx % 2 === 0 ? colCardGlass : colIceTint;
        addRect(c.sp, c.x, ry, COL_W, rh, bg, colBorder, 1.0);
        cx = c.x;
        for (let ci = 0; ci < numCols; ci++) {
            const rawCell = row[ci] || '';
            const cleanCell = rawCell.replace(/[*`]/g, '');
            const icons = (ci === 0) ? getMechanicIconsForText(cleanCell) : [];
            let padR = 12;
            if (icons.length > 0) {
                const icSz = 28;
                const icGap = 6;
                const totalIcW = icons.length * icSz + (icons.length - 1) * icGap;
                let ix = cx + colWidths[ci] - 12 - totalIcW;
                for (const k of icons) {
                    if (ICONS[k]) addImage(c.sp, ix, ry + 16, icSz, icSz, ICONS[k]);
                    ix += icSz + icGap;
                }
                padR = totalIcW + 18;
            }
            const sbC = StoryBuilder.create(); sbC.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbC.setParagraphAtts(mkP(0, 0, 1.28));
            appendRuns(sbC, parseCellRuns(rawCell), ONE_COL_TABLE_STYLES);
            addFrame(c.sp, cx + 14, ry + 15, colWidths[ci] - 14 - padR, rh - 20, sbC, `Tbl1C_${++frameSeq}`);
            cx += colWidths[ci];
        }
        ry += rh;
    });

    addRect(c.sp, c.x, curY + headH - 2, COL_W, 3.5, colOrange);
    addRect(c.sp, c.x, curY, COL_W, tableH, null, colCobalt, 2.0);
    curY = ry + 22;
}

// Render End-of-Chapter Full-Width Summary Tables (ONLY used at the end of the chapter, never mid-chapter!)
let inEndSummaryZone = false;
let summaryY = COL_TOP_Y;

function renderEndOfChapterSummaryTable(headingTitle, tblBlk) {
    const numCols = tblBlk.headers.length;
    const colWidths = numCols === 4
        ? [420, 260, 380, CONTENT_W - 420 - 260 - 380]
        : [420, 560, CONTENT_W - 420 - 560];
    const headH = 68;
    const bannerH = headingTitle ? 72 : 0;
    const bannerGap = headingTitle ? 16 : 0;

    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = (cell || '').replace(/[*`]/g, '');
            const icons = (cIdx === 0) ? getMechanicIconsForText(clean) : [];
            const iconReserve = icons.length ? (icons.length * 38 + 18) : 0;
            const cpl = Math.max(14, Math.floor((colWidths[cIdx] - 40 - iconReserve) / 14.5));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(72, Math.ceil(maxLines * 38.0 + 30));
    });
    const tableH = headH + rowHeights.reduce((a, b) => a + b, 0);
    const totalBlockH = bannerH + bannerGap + tableH;

    let c = curCol();
    if (!inEndSummaryZone) {
        inEndSummaryZone = true;
        // Close out the 2-column prose zone cleanly!
        if (c.col === 2) {
            summaryY = Math.max(pageCol1EndY[c.page] || c.topY, curY) + 34;
        } else {
            summaryY = (curY <= c.topY + 20) ? c.topY : (curY + 34);
        }
    }

    if (summaryY + totalBlockH > c.botY) {
        // Advance to the first column of the NEXT page
        if (c.col === 1) nextCol(); // skip Col 2 of current page
        nextCol(); // Col 1 of next page
        c = curCol();
        summaryY = COL_TOP_Y;
    }

    const pageX = (c.col === 1) ? c.x : (c.x - COL_W - COL_GAP);
    doc.currentSpread = c.sp;

    let y = summaryY;
    if (headingTitle) {
        y += addH2Banner(c.sp, pageX, y, CONTENT_W, headingTitle, `TblH_${++frameSeq}`, bannerH, 32) + bannerGap;
    }

    const shadowBase = addRect(c.sp, pageX, y, CONTENT_W, tableH, colWhite);
    applyDropShadow(shadowBase, colHull, 0.16, 20.0, 10.0, -0.85);

    addRect(c.sp, pageX, y, CONTENT_W, headH, makeLinearGrad(pageX, y, CONTENT_W, headH, colHull, colCobalt));
    let cx = pageX;
    for (let ci = 0; ci < numCols; ci++) {
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontDisplayBold, 25, colWhite, 0.05));
        sbH.setParagraphAtts(mkP(0, 0, 1.15));
        sbH.addText(tblBlk.headers[ci].toUpperCase());
        addFrame(c.sp, cx + 20, y + 19, colWidths[ci] - 40, 38, sbH, null);
        cx += colWidths[ci];
    }

    let ry = y + headH;
    tblBlk.rows.forEach((row, rIdx) => {
        const rh = rowHeights[rIdx];
        const bg = rIdx % 2 === 0 ? colCardGlass : colIceTint;
        addRect(c.sp, pageX, ry, CONTENT_W, rh, bg, colBorder, 1.0);
        cx = pageX;
        for (let ci = 0; ci < numCols; ci++) {
            const rawCell = row[ci] || '';
            const cleanCell = rawCell.replace(/[*`]/g, '');
            const icons = (ci === 0) ? getMechanicIconsForText(cleanCell) : [];
            let padR = 18;
            if (icons.length > 0) {
                const icSz = 34;
                const icGap = 8;
                const totalIcW = icons.length * icSz + (icons.length - 1) * icGap;
                let ix = cx + colWidths[ci] - 18 - totalIcW;
                for (const k of icons) {
                    if (ICONS[k]) addImage(c.sp, ix, ry + 15, icSz, icSz, ICONS[k]);
                    ix += icSz + icGap;
                }
                padR = totalIcW + 28;
            }
            const sbC = StoryBuilder.create(); sbC.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbC.setParagraphAtts(mkP(0, 0, 1.30));
            appendRuns(sbC, parseCellRuns(rawCell), TABLE_STYLES);
            addFrame(c.sp, cx + 20, ry + 16, colWidths[ci] - 20 - padR, rh - 22, sbC, `TblC_${++frameSeq}`);
            cx += colWidths[ci];
        }
        ry += rh;
    });

    addRect(c.sp, pageX, y + headH - 2, CONTENT_W, 4.0, colOrange);
    addRect(c.sp, pageX, y, CONTENT_W, tableH, null, colCobalt, 2.0);

    summaryY = ry + 34;
    curY = summaryY;
}

function calcCalloutHeight(blk) {
    const paras = blk.paragraphs || [];
    let totalLines = 0;
    for (const pRuns of paras) {
        totalLines += estimateLines(pRuns.map(r => r.text).join(''), 49);
    }
    const textH = Math.ceil((blk.title ? 44 : 0) + totalLines * 44.0 + Math.max(0, paras.length - 1) * 14 + 16);
    return { textH, boxH: textH + 52 };
}

function renderCalloutBlock(blk) {
    // Specimen L clean light glass callout card with Cobalt left bar (handles multi-paragraph quotes cleanly without bezel stretching)
    const paras = blk.paragraphs || [];
    const { textH, boxH } = calcCalloutHeight(blk);
    const padTop = 26;

    ensureSpace(boxH + 22);
    const c = curCol();
    doc.currentSpread = c.sp;

    const bg = addRect(c.sp, c.x, curY, COL_W, boxH, colCardGlass);
    applyDropShadow(bg, colHull, 0.12, 16.0, 6.0, -0.85);
    addRect(c.sp, c.x, curY, 10, boxH, colCobalt);
    addRect(c.sp, c.x + 10, curY, COL_W - 10, 2.0, colBorder);
    addRect(c.sp, c.x + 10, curY + boxH - 2.0, COL_W - 10, 2.0, colBorder);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (blk.title) {
        sb.setGlyphAtts(mkG(fontHeroBold, 24, colCobalt, 0.03));
        sb.setParagraphAtts(mkP(0, 10, 1.15));
        sb.addText(blk.title.toUpperCase());
        sb.addParagraphBreak();
    }
    paras.forEach((pRuns, pIdx) => {
        sb.setParagraphAtts(mkP(0, pIdx === paras.length - 1 ? 0 : 14, 1.35));
        appendRuns(sb, pRuns, CALLOUT_LIGHT_STYLES);
        if (pIdx < paras.length - 1) sb.addParagraphBreak();
    });
    addFrame(c.sp, c.x + 36, curY + padTop, COL_W - 64, textH, sb, `Callout_${++frameSeq}`);
    curY += boxH + 22;
}

function estimateBlockMinKeepH(blocks, startIdx) {
    const blk = blocks[startIdx];
    if (!blk) return 200;
    if (blk.type === 'callout') return calcCalloutHeight(blk).boxH + 24;
    if (blk.type === 'paragraph') {
        // Because long paragraphs and long list items thread across columns (>= 3 lines),
        // we only need space for this short lead-in paragraph + at least 3 lines (160 px) of the next block!
        const lines = estimateLines(blk.text, 52);
        let h = Math.ceil(Math.min(lines, 4) * 46.8 + 24);
        const nextBlk = blocks[startIdx + 1];
        if ((lines <= 3 || blk.text.trim().endsWith(':')) && nextBlk) {
            if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const firstLiLines = Math.min(3, estimateLines('◈  ' + nextBlk.items[0].text, 50));
                h = Math.ceil(lines * 46.8 + 24 + firstLiLines * 45.8 + 16);
            } else if (nextBlk.type === 'paragraph') {
                h = Math.ceil(lines * 46.8 + 24 + Math.min(3, estimateLines(nextBlk.text, 52)) * 46.8 + 16);
            }
        }
        return Math.max(h, 180);
    }
    if (blk.type === 'list' && blk.items && blk.items.length) {
        const firstLiLines = Math.min(4, estimateLines('◈  ' + blk.items[0].text, 50));
        return Math.max(Math.ceil(firstLiLines * 45.8 + 24), 180);
    }
    if (blk.type === 'heading') return 260;
    return 200;
}

// 8. Flow All 3 Sections Continuously Across Chapter 1
for (let sIdx = 0; sIdx < AST.sections.length; sIdx++) {
    const sec = AST.sections[sIdx];
    const blocks = sec.blocks;
    for (let i = 0; i < blocks.length; i++) {
        const blk = blocks[i];
        const nextBlk = blocks[i + 1] || null;
        if (blk.type === 'thematic_break') {
            if (curY > curCol().topY + 40 && curY < curCol().botY - 120) {
                addRect(curCol().sp, curCol().x, curY + 4, COL_W, 2.0, colBorder);
                addRect(curCol().sp, curCol().x, curY + 3, 120, 4.0, colOrange);
                curY += 24;
            }
            continue;
        }
        if (blk.type === 'heading') {
            if (blk.level === 1 && sIdx === 0) continue; // Already in Page 1 Hero Hull Banner
            // End-of-Chapter Summary Tables (ONLY headings starting with "Summary:" followed by a table span both columns at the end!)
            if (/^summary:/i.test(blk.text.trim()) && nextBlk && nextBlk.type === 'table') {
                renderEndOfChapterSummaryTable(blk.text, nextBlk);
                i++;
                continue;
            }
            // Play Examples (H3) render inside a 1-Column 3-Sliced Ruggedized Datapad Box!
            if (blk.level >= 3 && /\bexample\b/i.test(blk.text)) {
                const exBlocks = [];
                let j = i + 1;
                while (j < blocks.length && blocks[j].type !== 'heading' && blocks[j].type !== 'table' && blocks[j].type !== 'thematic_break') {
                    exBlocks.push(blocks[j]);
                    j++;
                }
                if (exBlocks.length > 0) {
                    renderOneColDatapadExample(blk.text, exBlocks);
                    i = j - 1;
                    continue;
                }
            }
            const nextMinH = estimateBlockMinKeepH(blocks, i + 1);
            if (blk.level <= 2) {
                if (curY > curCol().topY + 20) curY += 16;
                ensureSpace(74 + 18 + Math.max(nextMinH, 240) + 24);
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `H2_${++frameSeq}`, 74, 34) + 18;
                continue;
            }
            if (blk.level >= 3) {
                if (curY > curCol().topY + 20) curY += 10;
                ensureSpace(56 + 14 + nextMinH + 16);
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH3BlazeBanner(c.sp, c.x, curY, COL_W, blk.text, `H3_${++frameSeq}`, 56, 26) + 14;
                continue;
            }
        }
        if (blk.type === 'callout') {
            renderCalloutBlock(blk);
            continue;
        }
        if (blk.type === 'paragraph') {
            if (nextBlk && nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const pLines = estimateLines(blk.text, 52);
                if (pLines <= 3 || blk.text.trim().endsWith(':')) {
                    const pH = Math.ceil(pLines * 46.8 + 24);
                    const firstLiMinH = Math.ceil(Math.min(3, estimateLines('◈  ' + nextBlk.items[0].text, 50)) * 45.8 + 16);
                    ensureSpace(pH + firstLiMinH);
                }
            }
            renderParagraphBlock(blk);
            continue;
        }
        if (blk.type === 'list') {
            renderListBlock(blk);
            continue;
        }
        if (blk.type === 'table') {
            // Inline body tables render strictly inside 1 column next to the rules they reference!
            renderOneColTable(blk);
            continue;
        }
    }
    console.log(`AFTER_SEC_${sIdx}: colIdx=${colIdx} folio=${curCol().page} y=${Math.round(curY)}`);
}

// Closing Winged Split Corsair Star ornament centered cleanly in remaining space on final page
{
    const c = curCol();
    const remH = c.botY - curY;
    if (remH >= 260) {
        doc.currentSpread = c.sp;
        const pageX = (c.col === 1) ? c.x : (c.x - COL_W - COL_GAP);
        const fullSpan = inEndSummaryZone || (c.col === 1 && curY <= c.topY + 40);
        const ox = fullSpan ? pageX : c.x;
        const ow = fullSpan ? CONTENT_W : COL_W;
        const oy = curY + Math.round((remH - 200) / 2);
        const lineW = Math.min(340, Math.round((ow - 260) / 2));
        const starH = 175;
        const starW = Math.round(starH * (bmStar.width / bmStar.height));
        const cxMid = ox + ow / 2;
        addRect(c.sp, cxMid - starW / 2 - 28 - lineW, oy + 98, lineW, 2.5, colBorder);
        addRect(c.sp, cxMid + starW / 2 + 28, oy + 98, lineW, 2.5, colBorder);
        const stNode = addImage(c.sp, Math.round(cxMid - starW / 2), oy + 10, starW, starH, bmStar);
        applyDropShadow(stNode, colHull, 0.22, 16.0, 6.0, -0.85);
    }
}

// 9. Overflow Audit & Save
let overflowCount = 0;
for (const tf of trackedFrames) {
    try {
        const ov = tf.node.textFrameInterface.textFlow.getOverflowInfo();
        const st = ov.state.toString();
        if (st !== 'None' && st !== 'Safe') {
            console.log('OVERFLOW_DETECTED:', tf.label, st);
            overflowCount++;
        }
    } catch (e) {}
}
console.log('TOTAL_OVERFLOWS=' + overflowCount);

console.log('SESSION_UUID=' + doc.sessionUuid);
const savePath = Application.userDesktopPath + '/__SAVE_NAME__';
doc.saveAs(savePath);
console.log('SAVED=' + savePath);
"""


def run_affinity_mcp(js_code: str):
    q: queue.Queue = queue.Queue()
    url = "http://[::1]:6767/sse"
    req = urllib.request.Request(url, headers={"Accept": "text/event-stream"})

    def read_sse():
        with urllib.request.urlopen(req) as resp:
            for line in resp:
                s = line.decode("utf-8").strip()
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
        with urllib.request.urlopen(r):
            pass

    def wait_for(req_id, timeout=180):
        while True:
            item = q.get(timeout=timeout)
            if isinstance(item, dict) and item.get("id") == req_id:
                return item

    send_rpc({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "Antigravity", "version": "1.0.0"}}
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
    res = wait_for(3, timeout=240)
    content = res.get("result", {}).get("content", [])
    output = "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
    print("=== AFFINITY SCRIPT OUTPUT ===")
    print(output)
    if res.get("error") or res.get("result", {}).get("isError"):
        raise RuntimeError(f"Affinity script error: {res}")

    m_uuid = re.search(r"SESSION_UUID=([A-Fa-f0-9\-]+)", output)
    m_sp = re.search(r"SPREAD_COUNT=(\d+)", output)
    doc_uuid = m_uuid.group(1) if m_uuid else None
    spread_count = int(m_sp.group(1)) if m_sp else 7

    m_saved = re.search(r"SAVED=(.+)", output)
    desktop_afpub = Path(m_saved.group(1).strip()) if m_saved else (DESKTOP / "01_Core_Mechanics.afpub")
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    dest_afpub = CHAPTERS_DIR / "01_Core_Mechanics.afpub"
    if desktop_afpub.exists():
        shutil.copy2(desktop_afpub, dest_afpub)
        print(f"[OK] Copied {desktop_afpub} -> {dest_afpub}")

    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    if doc_uuid:
        for sp_idx in range(spread_count):
            send_rpc({
                "jsonrpc": "2.0", "id": 10 + sp_idx, "method": "tools/call",
                "params": {"name": "render_spread", "arguments": {"document_session_uuid": doc_uuid, "spread_index": sp_idx}}
            })
            sp_res = wait_for(10 + sp_idx, timeout=60)
            c_list = sp_res.get("result", {}).get("content", [])
            for item in c_list:
                if isinstance(item, dict) and item.get("data"):
                    out_jpg = PREVIEWS_DIR / f"ch01_spread_{sp_idx}.jpg"
                    out_jpg.write_bytes(base64.b64decode(item["data"]))
                    print(f"[OK] Rendered spread {sp_idx} -> {out_jpg}")
                    break


def main():
    ast = stage_assets()
    import time
    save_name = f"01_Core_Mechanics_{int(time.time())}.afpub"
    js_code = (
        JS_TEMPLATE
        .replace("__AST_JSON__", json.dumps(ast, ensure_ascii=False))
        .replace("__START_FOLIO__", "9")
        .replace("__PAGE_COUNT__", "9")
        .replace("__SAVE_NAME__", save_name)
    )
    JS_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    JS_OUT_PATH.write_text(js_code, encoding="utf-8")
    run_affinity_mcp(js_code)


if __name__ == "__main__":
    main()
