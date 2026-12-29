#!/usr/bin/env python3
"""
Builds `affinity/chapters/06_Starships.afpub` in the locked-in Specimen L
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
import time
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DESKTOP = Path(os.environ["USERPROFILE"]) / "Desktop"
DESKTOP_ASSETS = DESKTOP / "corsair_generated_assets"
JS_OUT_PATH = REPO_ROOT / "affinity" / "designs" / "scripts" / "build_chapter_06_specimen_l.js"
CHAPTERS_DIR = REPO_ROOT / "affinity" / "chapters"
PREVIEWS_DIR = REPO_ROOT / "affinity" / "previews"


def stage_assets() -> dict:
    DESKTOP_ASSETS.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [sys.executable, str(REPO_ROOT / "affinity" / "pipeline" / "md_to_ast.py"), "--chapter", "06_starships"],
        check=True,
    )

    bg_src = REPO_ROOT / "assets" / "images" / "backgrounds" / "bg_sphere.jfif"
    bg_dst = DESKTOP_ASSETS / "bg_sphere.jpg"
    if bg_src.exists() and not bg_dst.exists():
        shutil.copy2(bg_src, bg_dst)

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
    ch06 = hw_dir / "chapters" / "chapter_06.png"
    if ch06.exists():
        shutil.copy2(ch06, ch_dest / "chapter_06.png")

    icon_src = REPO_ROOT / "assets" / "images" / "icons" / "mechanical" / "png"
    icon_dest = DESKTOP_ASSETS / "icons"
    icon_dest.mkdir(parents=True, exist_ok=True)
    if icon_src.exists():
        for p in icon_src.glob("*.png"):
            shutil.copy2(p, icon_dest / p.name)

    ast_path = DESKTOP_ASSETS / "ast" / "06_starships.json"
    return json.loads(ast_path.read_text(encoding="utf-8"))


JS_TEMPLATE = r"""// ============================================================================
// CORSAIR CORE RULEBOOK — CHAPTER 06: STARSHIPS & SPACE COMBAT (SPECIMEN L)
// Auto-generated from compiled AST (`06_starships.json`) — 100% Verbatim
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

const AST = JSON.parse(File.readAll(Application.userDesktopPath + '/corsair_generated_assets/ast/06_starships.json').toString());
const START_FOLIO = __START_FOLIO__;
const PAGE_COUNT = __PAGE_COUNT__;

// Note: Do not call d.close() on previously open documents, as Affinity's GUI can block on a close/save prompt.

// 1. Load Specimen L Assets
const assetsDir    = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere   = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar       = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapter06  = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_06.png');
const bmBannerHull = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');
const bmDpTop      = Bitmap.loadFromFile(assetsDir + '/datapad_top.png');
const bmDpMid      = Bitmap.loadFromFile(assetsDir + '/datapad_mid.png');
const bmDpBot      = Bitmap.loadFromFile(assetsDir + '/datapad_bot.png');

// Load Mechanical Icons
const ICONS = {};
for (const k of [
    'hit', 'upgrade', 'downgrade', 'gambit', 'ap', 'chain', 'blocker', 'crit', 'push',
    'light_wound', 'aggravated_wound', 'light_stress', 'aggravated_stress'
]) {
    try { ICONS[k] = Bitmap.loadFromFile(assetsDir + '/icons/' + k + '.png'); } catch (e) {}
}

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
const colCardGlass  = RGBA8(255, 255, 255, 232);
const colIceTint    = RGBA8(228, 238, 249, 236);
const colHull       = RGBA8(11, 25, 46);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colSlate      = RGBA8(84, 102, 128);
const colBorder     = RGBA8(178, 198, 222);

// 4. Create Facing-Pages A4 Document (Starts on Recto Folio 97)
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

function addChamferRect(sp, x, y, w, h, fillOrDesc, cutTR = 11) {
    const s = Shape.create(ShapeType.Rectangle);
    s.useSingleRadius = false;
    s.setAbsoluteSizes(true, w, h);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.Straight;
    s.topRight.setRadius(cutTR, w, h);
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), toFillDesc(fillOrDesc), null, null, null), sp);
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
    if (t.includes('HULL RATING') || t.includes('CONDITION')) return ['light_wound', 'aggravated_wound'];
    if (t.includes('ARMOR (PROTECTION)')) return ['blocker'];
    if (t.includes('BRIDGE SEAT ACTIONS')) return ['ap'];
    if (t.includes('STARSHIP WEAPONS')) return ['crit', 'hit'];
    if (t.includes('INTERNAL MODULES')) return ['upgrade'];
    if (t.includes('MAINTENANCE') || t.includes('REPAIRS')) return ['light_wound'];
    if (t.includes('G-STRAIN')) return ['light_stress'];
    return [];
}

function drawBannerIcons(sp, rightEdgeX, y, visH, iconKeys, darkPill = false) {
    if (!iconKeys || !iconKeys.length) return 0;
    const sz = Math.min(40, Math.round(visH * 0.62));
    const gap = 10;
    const totalW = iconKeys.length * sz + (iconKeys.length - 1) * gap;
    let ix = rightEdgeX - 18 - totalW;
    if (darkPill) {
        addRect(sp, ix - 10, y + Math.round((visH - sz - 10) / 2), totalW + 20, sz + 10, RGBA8(11, 25, 46, 185));
    }
    for (const k of iconKeys) {
        if (ICONS[k]) {
            addImage(sp, ix, y + Math.round((visH - sz) / 2), sz, sz, ICONS[k]);
        }
        ix += sz + gap;
    }
    return totalW + 30;
}

function addH2Banner(sp, x, y, w, rawTitle, label, h = 76, baseFontSize = 35) {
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
    if (estW > availW) fontSize = Math.max(19, Math.floor(baseFontSize * (availW / estW)));
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 22, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

function addH3BlazeBanner(sp, x, y, w, rawTitle, label, h = 58, baseFontSize = 26.5) {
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
    if (estW > availW) fontSize = Math.max(16.5, Math.floor(baseFontSize * (availW / estW)));
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 18, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

function addH4BlazeTag(sp, x, y, rawTitle, label, h = 46, baseFontSize = 22.0, maxW = COL_W) {
    const title = rawTitle.toUpperCase();
    const ruleH = 2.5;
    let fontSize = baseFontSize;
    let estW = Math.ceil(title.length * fontSize * 0.80 + 48);
    const tagW = Math.min(maxW, Math.max(460, estW));
    const availW = tagW - 32;
    if (title.length * fontSize * 0.80 > availW) {
        fontSize = Math.max(15.5, Math.floor(baseFontSize * (availW / (title.length * fontSize * 0.80))));
    }
    const grad = makeLinearGrad(x, y, tagW, h, colOrangeDeep, colOrange);
    const tag = addChamferRect(sp, x, y, tagW, h, grad, 11);
    applyDropShadow(tag, colHull, 0.12, 8.0, 4.0, -0.85);
    addRect(sp, x, y + h - ruleH, tagW, ruleH, colHull);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 16, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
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

function makeTableStyles(bodyFs) {
    return {
        regular:    mkG(fontBody, bodyFs, colBodyInk),
        bold:       mkG(fontBodyBold, bodyFs, colHull),
        italic:     mkG(fontBodyItal, bodyFs + 1.0, colBodyInk),
        boldItalic: mkG(fontBodyBold, bodyFs, colCobalt),
        mono:       mkG(fontMonoBold, bodyFs - 2.0, colOrangeDeep),
    };
}

const DATAPAD_EX_STYLES = {
    regular:    mkG(fontBody, 29.5, colBodyInk),
    bold:       mkG(fontBodyBold, 29.5, colOrangeDeep),
    italic:     mkG(fontBodyItal, 30.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 29.5, colCobalt),
    mono:       mkG(fontMonoBold, 26.5, colCobalt),
};

const BODY_STYLES = {
    regular:    mkG(fontBody, 33.5, colBodyInk),
    bold:       mkG(fontBodyBold, 33.5, colHull),
    italic:     mkG(fontBodyItal, 34.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 33.5, colCobalt),
    mono:       mkG(fontMonoBold, 29.5, colOrangeDeep),
};

const CALLOUT_LIGHT_STYLES = {
    regular:    mkG(fontBody, 31.0, colBodyInk),
    bold:       mkG(fontBodyBold, 31.0, colHull),
    italic:     mkG(fontBodyItal, 32.0, colBodyInk),
    boldItalic: mkG(fontBodyBold, 31.0, colCobalt),
    mono:       mkG(fontMonoBold, 27.5, colOrangeDeep),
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
        addFrame(sp, contentX + CONTENT_W - 1350, 82, 1350, 36, sb, `P${folioNum}_Head`);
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
        addFrame(sp, contentX + fStarW + 16, 3350, 1250, 36, sbT, `P${folioNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX + CONTENT_W - 160, 3346, 160, 44, sbNum, `P${folioNum}_Folio`);
    }
}

// 6. Build Ordered Columns Across All Pages
const CHAPTER_HEAD_TITLE = 'Chapter 6: Starships & Space Combat';
const COLUMNS = [];
let pNum = 0;
for (let sIdx = 0; sIdx < spreads.length; sIdx++) {
    const sp = spreads[sIdx];
    setSpread(sp);
    if (sIdx === 0) {
        pNum++;
        const folio = START_FOLIO + pNum - 1;
        decoratePageChrome(sp, 0, false, folio, CHAPTER_HEAD_TITLE);
        const cx = M_GUTTER;
        COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 1, x: cx, pageX: cx, topY: 418, botY: COL_BOT_Y });
        COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 2, x: cx + COL_W + COL_GAP, pageX: cx, topY: 418, botY: COL_BOT_Y });
    } else {
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, 0, true, folio, CHAPTER_HEAD_TITLE);
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 1, x: M_OUTER, pageX: M_OUTER, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 2, x: M_OUTER + COL_W + COL_GAP, pageX: M_OUTER, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, PW, false, folio, CHAPTER_HEAD_TITLE);
            const rx = PW + M_GUTTER;
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 1, x: rx, pageX: rx, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 2, x: rx + COL_W + COL_GAP, pageX: rx, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
    }
}

// --- PAGE 1 HERO H1 CHAPTER 06 OPENER BANNER ---
{
    const sp = spreads[0];
    setSpread(sp);
    const bx = M_GUTTER, banY = 156, banH = 228;
    const bNode = addImage(sp, bx, banY, CONTENT_W, banH, bmBannerHull);
    applyDropShadow(bNode, colHull, 0.26, 28.0, 14.0, -0.85);

    const starH = 164;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const starNode = addImage(sp, bx + 74, banY + Math.round((banH - starH) / 2), starW, starH, bmStar);
    applyDropShadow(starNode, RGBA8(0, 0, 0), 0.40, 12.0, 5.0, -0.85);

    const numH = 128;
    const numW = Math.round(numH * (bmChapter06.width / bmChapter06.height));
    const numX = bx + 102 + starW;
    const numNode = addImage(sp, numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapter06);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(sp, numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 56, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('STARSHIPS & SPACE COMBAT');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 24, colSkyBright, 0.06));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('VOIDCRAFT, DUAL-SCALE COMBAT, WEAPONS, MODULES & HANGAR');
    addFrame(sp, numX + numW + 58, banY + 68, CONTENT_W - (numX + numW + 58 - bx) - 80, 134, sb, 'Ch06_H1_Title');
}

// 7. Column Flow State Machine with Synchronized Full-Width Catalog Zone Support
let colIdx = 0;
let curY = COLUMNS[0].topY;
let frameSeq = 0;
let overflowColsWarned = false;
const pageCol1EndY = {};
const pageFullWidthEndY = {};

function curCol() { return COLUMNS[colIdx]; }

function nextCol() {
    const c = curCol();
    if (c.col === 1) pageCol1EndY[c.page] = curY;
    if (colIdx < COLUMNS.length - 1) {
        colIdx++;
        curY = COLUMNS[colIdx].topY;
        setSpread(COLUMNS[colIdx].sp);
    } else if (!overflowColsWarned) {
        overflowColsWarned = true;
        console.log('WARN: Reached end of allocated columns!');
    }
}

function startNewPage() {
    const c = curCol();
    if (c.col === 1 && curY <= c.topY + 4 && !pageFullWidthEndY[c.page]) return;
    if (c.col === 1) pageCol1EndY[c.page] = curY;
    let target = colIdx + 1;
    while (target < COLUMNS.length && COLUMNS[target].col !== 1) {
        target++;
    }
    if (target < COLUMNS.length) {
        colIdx = target;
        curY = COLUMNS[colIdx].topY;
        setSpread(COLUMNS[colIdx].sp);
    } else if (!overflowColsWarned) {
        overflowColsWarned = true;
        console.log('WARN: Reached end of allocated pages!');
    }
}

function ensureSpace(neededH) {
    if (curY + neededH > curCol().botY && curY > curCol().topY + 10) {
        nextCol();
    }
}

function estimateLines(text, charsPerLine = 56) {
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
    const totalLines = estimateLines(blk.text, 55);
    const estH = Math.ceil(totalLines * lineH + 12);
    const remH = curCol().botY - curY;

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setParagraphAtts(mkP(0, 0, 1.38));
    appendRuns(sb, blk.runs, BODY_STYLES);

    if (estH <= remH) {
        const c = curCol();
        setSpread(c.sp);
        addFrame(c.sp, c.x, curY, COL_W, estH, sb, `Para_${++frameSeq}`);
        curY += estH + 14;
        return;
    }

    const linesHere = Math.floor((remH - 6) / lineH);
    if (linesHere >= 3 && (totalLines - linesHere) >= 3) {
        const c1 = curCol();
        setSpread(c1.sp);
        const h1 = Math.ceil(linesHere * lineH + 4);
        doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: c1.x, y: curY, width: COL_W, height: h1 }, sb), c1.sp);
        const node1 = c1.sp.lastChild;
        curY += h1;

        nextCol();
        const c2 = curCol();
        setSpread(c2.sp);
        const remLines = totalLines - linesHere;
        const h2 = Math.ceil((remLines + 1) * lineH + 12);
        const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const node2 = addFrame(c2.sp, c2.x, curY, COL_W, Math.min(c2.botY - curY, h2), sb2, `ParaCont_${++frameSeq}`);
        doc.executeCommand(DocumentCommand.createLinkTextFrame(node1, node2));
        curY += h2 + 14;
        return;
    }

    nextCol();
    const c = curCol();
    setSpread(c.sp);
    addFrame(c.sp, c.x, curY, COL_W, Math.min(c.botY - curY, estH), sb, `Para_${++frameSeq}`);
    curY += estH + 14;
}

function renderListBlock(blk) {
    const lineH = 45.8;
    let topNum = 0;
    blk.items.forEach((item, idx) => {
        const isSub = (item.indent || 0) > 0;
        const indentPx = isSub ? 42 : 0;
        if (blk.ordered && !isSub) topNum++;
        const prefix = (blk.ordered && !isSub)
            ? `${String(topNum).padStart(2, '0')}. `
            : (isSub ? '▪  ' : '◈  ');
        const cpl = Math.max(40, Math.floor(54 * ((COL_W - indentPx) / COL_W)));
        const totalLines = estimateLines(prefix + item.text, cpl);
        const estH = Math.ceil(totalLines * lineH + 14);
        const afterGap = (idx === blk.items.length - 1 ? 16 : 8);

        const nextItem = blk.items[idx + 1];
        if (!isSub && nextItem && (nextItem.indent || 0) > 0 && totalLines <= 3) {
            const subLines = Math.min(3, estimateLines('▪  ' + nextItem.text, 48));
            const subH = Math.ceil(subLines * lineH + 14);
            if (curY + estH + afterGap + subH > curCol().botY && curY > curCol().topY + 20) {
                nextCol();
            }
        }

        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setParagraphAtts(mkP(0, 0, 1.35));
        if (blk.ordered && !isSub) {
            sb.setGlyphAtts(mkG(fontMonoBold, 29, colCobalt));
            sb.addText(prefix);
        } else if (isSub) {
            sb.setGlyphAtts(mkG(fontBodyBold, 28, colCobalt));
            sb.addText(prefix);
        } else {
            sb.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sb.addText(prefix);
        }
        appendRuns(sb, item.runs, BODY_STYLES);

        const remH = curCol().botY - curY;
        if (estH <= remH) {
            const c = curCol();
            setSpread(c.sp);
            addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, estH, sb, `List_${++frameSeq}`);
            curY += estH + afterGap;
            return;
        }

        const linesHere = Math.floor((remH - 6) / lineH);
        if (linesHere >= 3 && (totalLines - linesHere) >= 3) {
            const c1 = curCol();
            setSpread(c1.sp);
            const h1 = Math.ceil(linesHere * lineH + 4);
            doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: c1.x + indentPx, y: curY, width: COL_W - indentPx, height: h1 }, sb), c1.sp);
            const node1 = c1.sp.lastChild;
            curY += h1;

            nextCol();
            const c2 = curCol();
            setSpread(c2.sp);
            const remLines = totalLines - linesHere;
            const h2 = Math.ceil((remLines + 1) * lineH + 14);
            const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            const node2 = addFrame(c2.sp, c2.x + indentPx, curY, COL_W - indentPx, Math.min(c2.botY - curY, h2), sb2, `ListCont_${++frameSeq}`);
            doc.executeCommand(DocumentCommand.createLinkTextFrame(node1, node2));
            curY += h2 + afterGap;
            return;
        }

        nextCol();
        const c = curCol();
        setSpread(c.sp);
        addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, Math.min(c.botY - curY, estH), sb, `List_${++frameSeq}`);
        curY += estH + afterGap;
    });
}

// Native Affinity Vector Diagram A: Primary Hull Integrity Track
function renderHullIntegrityDiagram() {
    const headH = 52;
    const bodyH = 196;
    const footH = 40;
    const boxH = headH + bodyH + footH;

    if (curY > curCol().topY + 12) curY += 8;
    ensureSpace(boxH + 20);
    const c = curCol();
    setSpread(c.sp);
    const x = c.x, y = curY;

    // Card shell & shadow
    const card = addRect(c.sp, x, y, COL_W, boxH, colCardGlass, colCobalt, 2.0);
    applyDropShadow(card, colHull, 0.16, 16.0, 7.0, -0.85);

    // Header bar
    addRect(c.sp, x, y, COL_W, headH, makeLinearGrad(x, y, COL_W, headH, colHull, colCobalt));
    addRect(c.sp, x, y + headH - 3.5, COL_W, 3.5, colOrange);
    drawBannerIcons(c.sp, x + COL_W, y, headH - 3.5, ['light_wound', 'aggravated_wound'], false);
    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbH.setGlyphAtts(mkG(fontHeroBold, 22.5, colWhite, 0.03));
    sbH.setParagraphAtts(mkP(0, 0, 1.05));
    sbH.addText('PRIMARY HULL INTEGRITY TRACK');
    addFrame(c.sp, x + 20, goldmanCenterY(y, headH - 3.5, 22.5), COL_W - 140, 34, sbH, `HullDiagH_${++frameSeq}`);

    // 4 Track Modules laid out horizontally with directional arrows
    const padX = 20;
    const gap = 22;
    const modW = Math.floor((COL_W - padX * 2 - gap * 3) / 4); // 231 px each
    const modY = y + headH + 16;
    const modH = bodyH - 32; // 164 px
    const tracks = [
        { num: 'TRACK 1', sub: '10 WOUNDS', pen: 'IMPAIRED ATTR.', isAlert: false },
        { num: 'TRACK 2', sub: '10 WOUNDS', pen: 'IMPAIRED ATTR.', isAlert: false },
        { num: 'TRACK 3', sub: '10 WOUNDS', pen: 'IMPAIRED ATTR.', isAlert: false },
        { num: 'TRACK 4', sub: '10 WOUNDS', pen: 'SHUTDOWN',       isAlert: true },
    ];

    tracks.forEach((tr, idx) => {
        const mx = x + padX + idx * (modW + gap);
        const accent = tr.isAlert ? colOrange : colCobalt;
        const topBg = tr.isAlert ? makeLinearGrad(mx, modY, modW, 34, colOrange, colOrangeDeep) : makeLinearGrad(mx, modY, modW, 34, colHull, colCobalt);

        addRect(c.sp, mx, modY, modW, modH, colIceTint, accent, 1.5);
        addRect(c.sp, mx, modY, modW, 34, topBg);

        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplayBold, 17.5, colWhite, 0.05));
        sbT.setParagraphAtts(mkP(0, 0, 1.05, ParagraphAlignXType.Centre));
        sbT.addText(tr.num);
        addFrame(c.sp, mx + 4, modY + 6, modW - 8, 24, sbT, `HullTrH_${++frameSeq}`);

        // 10 crisp Wound Segment pips (2 rows x 5 columns)
        const pipW = 32, pipH = 22, pipGapX = 8, pipGapY = 8;
        const gridW = 5 * pipW + 4 * pipGapX; // 192 px
        const startPX = mx + Math.round((modW - gridW) / 2);
        const startPY = modY + 46;
        for (let r = 0; r < 2; r++) {
            for (let col = 0; col < 5; col++) {
                const px = startPX + col * (pipW + pipGapX);
                const py = startPY + r * (pipH + pipGapY);
                addRect(c.sp, px, py, pipW, pipH, colWhite, tr.isAlert ? colOrangeDeep : colCobalt, 1.5);
            }
        }

        // Consequence footer pill
        const penY = modY + modH - 38;
        addRect(c.sp, mx + 8, penY, modW - 16, 30, tr.isAlert ? colOrangeDeep : colHull);
        const sbP = StoryBuilder.create(); sbP.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbP.setGlyphAtts(mkG(fontDisplayBold, 14.5, colWhite, 0.03));
        sbP.setParagraphAtts(mkP(0, 0, 1.05, ParagraphAlignXType.Centre));
        sbP.addText(tr.pen);
        addFrame(c.sp, mx + 10, penY + 5, modW - 20, 22, sbP, `HullTrP_${++frameSeq}`);

        // Directional connector arrow between tracks
        if (idx < 3) {
            const sbArr = StoryBuilder.create(); sbArr.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbArr.setGlyphAtts(mkG(fontBodyBold, 24, colOrange));
            sbArr.setParagraphAtts(mkP(0, 0, 1.0, ParagraphAlignXType.Centre));
            sbArr.addText('▸');
            addFrame(c.sp, mx + modW, modY + Math.round(modH / 2) - 16, gap, 30, sbArr, null);
        }
    });

    // Legend footer strip
    const footY = y + headH + bodyH;
    addRect(c.sp, x, footY, COL_W, footH, colIceTint, colBorder, 1.0);
    const sbF = StoryBuilder.create(); sbF.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbF.setGlyphAtts(mkG(fontDisplaySemi, 15.0, colHull, 0.02));
    sbF.setParagraphAtts(mkP(0, 0, 1.1, ParagraphAlignXType.Centre));
    sbF.addText('10 WOUNDS PER TRACK (EXAMPLE HULL RATING 10)   •   ALL TRACKS FULL = SYSTEM SHUTDOWN   •   ALL AGGRAVATED = RUPTURE');
    addFrame(c.sp, x + 10, footY + 10, COL_W - 20, 26, sbF, `HullDiagF_${++frameSeq}`);

    curY += boxH + 18;
}

// Native Affinity Vector Diagram B: Dogfight Scale (Positions 1–10)
function renderDogfightScaleDiagram() {
    const headH = 52;
    const bodyH = 192;
    const boxH = headH + bodyH;

    if (curY > curCol().topY + 12) curY += 8;
    ensureSpace(boxH + 20);
    const c = curCol();
    setSpread(c.sp);
    const x = c.x, y = curY;

    const card = addRect(c.sp, x, y, COL_W, boxH, colCardGlass, colCobalt, 2.0);
    applyDropShadow(card, colHull, 0.16, 16.0, 7.0, -0.85);

    addRect(c.sp, x, y, COL_W, headH, makeLinearGrad(x, y, COL_W, headH, colHull, colCobalt));
    addRect(c.sp, x, y + headH - 3.5, COL_W, 3.5, colOrange);
    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbH.setGlyphAtts(mkG(fontHeroBold, 22.5, colWhite, 0.03));
    sbH.setParagraphAtts(mkP(0, 0, 1.05));
    sbH.addText('DOGFIGHT SCALE — POSITIONS 1 TO 10');
    addFrame(c.sp, x + 20, goldmanCenterY(y, headH - 3.5, 22.5), COL_W - 40, 34, sbH, `DogDiagH_${++frameSeq}`);

    const padX = 20;
    const gap = 24;
    const zoneY = y + headH + 16;
    const zoneH = bodyH - 32; // 160 px
    const colTeal = RGBA8(12, 118, 148);
    const colTealLight = RGBA8(224, 245, 250);
    const colOrangeLight = RGBA8(254, 239, 228);

    const zones = [
        { label: 'DISADVANTAGE', sub: 'Enemy on your Tail',    nums: [1, 2, 3],    w: 294, c1: colOrange,  c2: colOrangeDeep, bg: colOrangeLight },
        { label: 'NEUTRAL',      sub: 'Crossing Passes',       nums: [4, 5, 6, 7], w: 354, c1: colHull,    c2: colCobalt,     bg: colIceTint },
        { label: 'ADVANTAGE',    sub: 'You are on their Tail', nums: [8, 9, 10],   w: 294, c1: colTeal,    c2: colCerulean,   bg: colTealLight },
    ];

    let zx = x + padX;
    zones.forEach((z, idx) => {
        addRect(c.sp, zx, zoneY, z.w, zoneH, z.bg, z.c1, 1.5);
        addRect(c.sp, zx, zoneY, z.w, 34, makeLinearGrad(zx, zoneY, z.w, 34, z.c1, z.c2));

        const sbZ = StoryBuilder.create(); sbZ.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbZ.setGlyphAtts(mkG(fontHeroBold, 17.5, colWhite, 0.04));
        sbZ.setParagraphAtts(mkP(0, 0, 1.05, ParagraphAlignXType.Centre));
        sbZ.addText(z.label);
        addFrame(c.sp, zx + 4, goldmanCenterY(zoneY, 34, 17.5), z.w - 8, 26, sbZ, `DogZH_${++frameSeq}`);

        // Numbered position pips connected by horizontal track line
        const pipW = 60, pipH = 48, pipGap = 16;
        const rowW = z.nums.length * pipW + (z.nums.length - 1) * pipGap;
        const startX = zx + Math.round((z.w - rowW) / 2);
        const pipY = zoneY + 52;
        addRect(c.sp, startX + 10, pipY + Math.round(pipH / 2) - 2, rowW - 20, 4, z.c1);

        z.nums.forEach((n, ni) => {
            const px = startX + ni * (pipW + pipGap);
            addChamferRect(c.sp, px, pipY, pipW, pipH, colWhite, 7);
            addRect(c.sp, px, pipY, pipW, pipH, null, z.c1, 2.0);
            const sbN = StoryBuilder.create(); sbN.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbN.setGlyphAtts(mkG(fontHeroBold, 24.0, z.c2, 0.01));
            sbN.setParagraphAtts(mkP(0, 0, 1.0, ParagraphAlignXType.Centre));
            sbN.addText(String(n));
            addFrame(c.sp, px + 2, goldmanCenterY(pipY, pipH, 24.0), pipW - 4, 34, sbN, `DogN_${++frameSeq}`);
        });

        // Zone caption
        const sbSub = StoryBuilder.create(); sbSub.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbSub.setGlyphAtts(mkG(fontBodyBold, 21.5, colHull));
        sbSub.setParagraphAtts(mkP(0, 0, 1.1, ParagraphAlignXType.Centre));
        sbSub.addText(z.sub);
        addFrame(c.sp, zx + 8, zoneY + 116, z.w - 16, 30, sbSub, `DogSub_${++frameSeq}`);

        if (idx < 2) {
            const sbArr = StoryBuilder.create(); sbArr.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbArr.setGlyphAtts(mkG(fontBodyBold, 26, colOrange));
            sbArr.setParagraphAtts(mkP(0, 0, 1.0, ParagraphAlignXType.Centre));
            sbArr.addText('▸');
            addFrame(c.sp, zx + z.w, zoneY + Math.round(zoneH / 2) - 16, gap, 32, sbArr, null);
        }
        zx += z.w + gap;
    });

    curY += boxH + 18;
}

// Specimen L Telemetry Schematic Dispatcher (`code_block` diagrams)
function renderSchematicBlock(blk) {
    const txt = (blk.text || '');
    if (/PRIMARY HULL INTEGRITY TRACK/i.test(txt)) {
        renderHullIntegrityDiagram();
        return;
    }
    if (/Disadvantage/i.test(txt) && /Advantage/i.test(txt)) {
        renderDogfightScaleDiagram();
        return;
    }
    const rawLines = txt.replace(/\r/g, '').split('\n');
    while (rawLines.length && !rawLines[0].trim()) rawLines.shift();
    while (rawLines.length && !rawLines[rawLines.length - 1].trim()) rawLines.pop();
    const maxChars = Math.max(20, ...rawLines.map(l => l.length));
    const innerW = COL_W - 52;
    const fs = Math.min(22.0, Math.max(15.5, Math.floor((innerW / (maxChars * 0.57)) * 2) / 2));
    const lineH = fs * 1.38;
    const textH = Math.ceil(rawLines.length * lineH + 16);
    const boxH = textH + 44;

    if (curY > curCol().topY + 12) curY += 6;
    ensureSpace(boxH + 18);
    const c = curCol();
    setSpread(c.sp);

    const card = addRect(c.sp, c.x, curY, COL_W, boxH, colHull, colCobalt, 2.0);
    applyDropShadow(card, colHull, 0.20, 16.0, 8.0, -0.85);
    addRect(c.sp, c.x, curY, 10, boxH, colOrange);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    rawLines.forEach((line, idx) => {
        if (idx > 0) sb.addParagraphBreak();
        sb.setParagraphAtts(mkP(0, 0, 1.32));
        sb.setGlyphAtts(mkG(fontMonoBold, fs, colWhite));
        sb.addText(line);
    });
    addFrame(c.sp, c.x + 28, curY + 22, innerW, textH, sb, `Schem_${++frameSeq}`);
    curY += boxH + 18;
}

// ============================================================================
// 1-COLUMN 3-SLICED RUGGEDIZED DATAPAD EXAMPLE RENDERER (Multi-Column Split!)
// ============================================================================
function flattenExampleAtoms(childBlocks) {
    const atoms = [];
    for (const blk of childBlocks) {
        if (blk.type === 'heading') {
            const tLines = estimateLines(blk.text.toUpperCase(), 40);
            atoms.push({ kind: 'subhead', text: blk.text.toUpperCase(), h: Math.ceil(tLines * 36.0 + 18) });
        } else if (blk.type === 'paragraph') {
            const lines = estimateLines(blk.text, 50);
            atoms.push({ kind: 'para', runs: blk.runs, h: Math.ceil(lines * 40.5 + 14) });
        } else if (blk.type === 'list') {
            let topNum = 0;
            for (const item of blk.items) {
                const isSub = (item.indent || 0) > 0;
                if (blk.ordered && !isSub) topNum++;
                const prefix = (blk.ordered && !isSub)
                    ? `${String(topNum).padStart(2, '0')}. `
                    : (isSub ? '   ▪  ' : '◈  ');
                const lines = estimateLines(prefix + item.text, 47);
                atoms.push({
                    kind: 'list_item',
                    ordered: blk.ordered && !isSub,
                    prefix,
                    runs: item.runs,
                    h: Math.ceil(lines * 40.0 + 12),
                });
            }
        }
    }
    return atoms;
}

function drawSingleDatapadSliceBox(c, boxY, titleText, atomsSlice) {
    setSpread(c.sp);
    const scaleX = COL_W / bmDpTop.width;
    const topCapH = Math.round(bmDpTop.height * scaleX);
    const botCapH = Math.round(bmDpBot.height * scaleX);
    const safeX = c.x + 72;
    const safeW = COL_W - 144;

    const headBlockH = 54;
    const atomsH = atomsSlice.reduce((s, a) => s + a.h, 0) + 18;
    const padInTop = 52;
    const padInBot = 48;
    const totalBoxH = Math.max(topCapH + botCapH + 40, padInTop + headBlockH + atomsH + padInBot);
    const midH = Math.max(10, totalBoxH - topCapH - botCapH);

    const shCarrier = addRect(c.sp, c.x + 14, boxY + 14, COL_W - 28, totalBoxH - 28, colWhite);
    applyDropShadow(shCarrier, colHull, 0.20, 22.0, 10.0, -0.85);

    addImage(c.sp, c.x, boxY, COL_W, topCapH, bmDpTop);
    addImage(c.sp, c.x, boxY + topCapH - 1, COL_W, midH + 2, bmDpMid);
    addImage(c.sp, c.x, boxY + topCapH + midH, COL_W, botCapH, bmDpBot);

    const upTitle = titleText.toUpperCase();
    let hFs = 23.0;
    const estHW = upTitle.length * hFs * 0.80;
    if (estHW > safeW) hFs = Math.max(15.5, Math.floor(hFs * (safeW / estHW)));

    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbH.setGlyphAtts(mkG(fontHeroBold, hFs, colCobalt, 0.02));
    sbH.setParagraphAtts(mkP(0, 0, 1.05));
    sbH.addText(upTitle);
    addFrame(c.sp, safeX, boxY + padInTop, safeW, 38, sbH, `ExH_${++frameSeq}`);
    addRect(c.sp, safeX, boxY + padInTop + 40, safeW, 1.8, colBorder);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    atomsSlice.forEach((a, idx) => {
        if (idx > 0) sb.addParagraphBreak();
        const isLast = (idx === atomsSlice.length - 1);
        if (a.kind === 'subhead') {
            sb.setParagraphAtts(mkP(idx === 0 ? 0 : 10, 6, 1.15));
            sb.setGlyphAtts(mkG(fontHeroBold, 20.5, colCobalt, 0.025));
            sb.addText(a.text);
        } else {
            sb.setParagraphAtts(mkP(0, isLast ? 0 : (a.kind === 'para' ? 12 : 8), 1.34));
            if (a.kind === 'list_item') {
                if (a.ordered) sb.setGlyphAtts(mkG(fontMonoBold, 26, colCobalt));
                else sb.setGlyphAtts(mkG(fontBodyBold, 28, colOrange));
                sb.addText(a.prefix);
            }
            appendRuns(sb, a.runs, DATAPAD_EX_STYLES);
        }
    });
    addFrame(c.sp, safeX, boxY + padInTop + headBlockH, safeW, atomsH + 20, sb, `ExBody_${++frameSeq}`);
    return totalBoxH;
}

function renderOneColDatapadExample(rawTitle, childBlocks) {
    const baseTitle = rawTitle.trim();
    const atoms = flattenExampleAtoms(childBlocks);
    if (!atoms.length) return;

    const fixedChromeH = 52 + 54 + 18 + 48;
    if (curY > curCol().topY + 16) curY += 8;
    if (curCol().botY - curY < 720) nextCol();

    let cursor = 0;
    let partIdx = 0;
    while (cursor < atoms.length) {
        const c = curCol();
        const availH = c.botY - curY;
        let accH = fixedChromeH;
        let endIdx = cursor;
        while (endIdx < atoms.length) {
            // Keep subhead glued to at least its first following atom
            const nextAtom = atoms[endIdx];
            const extraNeed = (nextAtom.kind === 'subhead' && endIdx + 1 < atoms.length) ? (nextAtom.h + atoms[endIdx + 1].h) : nextAtom.h;
            if (endIdx > cursor && accH + extraNeed > availH - 12) break;
            accH += nextAtom.h;
            endIdx++;
        }
        if (endIdx === cursor) endIdx = cursor + 1;
        const sliceTitle = (partIdx === 0) ? baseTitle : `${baseTitle} (Cont.)`;
        const usedH = drawSingleDatapadSliceBox(c, curY, sliceTitle, atoms.slice(cursor, endIdx));
        curY += usedH + 20;
        cursor = endIdx;
        partIdx++;
        if (cursor < atoms.length) nextCol();
    }
}

// Specimen L Light Callout Card (`> [!NOTE]` / `callout` blocks)
function calcCalloutHeight(blk) {
    const paras = blk.paragraphs || [];
    let totalLines = 0;
    for (const pRuns of paras) {
        totalLines += estimateLines(pRuns.map(r => r.text).join(''), 52);
    }
    const textH = Math.ceil((blk.title ? 44 : 0) + totalLines * 43.0 + Math.max(0, paras.length - 1) * 14 + 16);
    return { textH, boxH: textH + 52 };
}

function renderCalloutBlock(blk) {
    const paras = blk.paragraphs || [];
    const { textH, boxH } = calcCalloutHeight(blk);
    const padTop = 26;

    if (curY > curCol().topY + 12) curY += 6;
    ensureSpace(boxH + 20);
    const c = curCol();
    setSpread(c.sp);

    const bg = addRect(c.sp, c.x, curY, COL_W, boxH, colCardGlass);
    applyDropShadow(bg, colHull, 0.12, 16.0, 6.0, -0.85);
    addRect(c.sp, c.x, curY, 10, boxH, colCobalt);
    addRect(c.sp, c.x + 10, curY, COL_W - 10, 2.0, colBorder);
    addRect(c.sp, c.x + 10, curY + boxH - 2.0, COL_W - 10, 2.0, colBorder);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (blk.title) {
        sb.setGlyphAtts(mkG(fontHeroBold, 23, colCobalt, 0.03));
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
    curY += boxH + 20;
}

// ============================================================================
// FULL-WIDTH STARSHIP CATALOG TABLE ENGINE (`CONTENT_W = 2130 px`)
// Supports 5-col Modules, 11-col Starship Weapons, and 13-col Ship Comparison
// ============================================================================
function getCatalogTableSpec(headers) {
    const n = headers.length;
    if (n === 13) {
        // Starship Comparison Table (13 cols)
        return {
            colWidths: [235, 130, 130, 105, 145, 175, 115, 145, 185, 315, 135, 135, CONTENT_W - 1950], // 180
            headFs: 15.0,
            bodyFs: 20.0,
            charPx: 9.8,
            linePx: 27.0,
            cellPadX: 8,
        };
    }
    if (n === 11) {
        // Master Starship Weapons Catalog (11 cols)
        return {
            colWidths: [375, 115, 140, 195, 220, 80, 85, 145, 105, 480, CONTENT_W - 1940], // 190
            headFs: 16.5,
            bodyFs: 21.5,
            charPx: 10.6,
            linePx: 29.0,
            cellPadX: 9,
        };
    }
    if (n === 5) {
        // Master Internal Modules Table (5 cols)
        return {
            colWidths: [310, 680, 740, 130, CONTENT_W - 1860], // 270
            headFs: 20.5,
            bodyFs: 25.0,
            charPx: 12.2,
            linePx: 33.5,
            cellPadX: 12,
        };
    }
    const eq = Math.floor(CONTENT_W / n);
    const arr = Array(n).fill(eq);
    arr[n - 1] = CONTENT_W - eq * (n - 1);
    return { colWidths: arr, headFs: 19.0, bodyFs: 24.0, charPx: 11.8, linePx: 32.0, cellPadX: 10 };
}

function measureCatalogTable(tblBlk) {
    const numCols = tblBlk.headers.length;
    const spec = getCatalogTableSpec(tblBlk.headers);
    const { colWidths, headFs, bodyFs, charPx, linePx, cellPadX } = spec;

    let maxHeadLines = 1;
    for (let ci = 0; ci < numCols; ci++) {
        const hCpl = Math.max(4, Math.floor((colWidths[ci] - cellPadX * 2) / (headFs * 0.70)));
        maxHeadLines = Math.max(maxHeadLines, estimateLines(tblBlk.headers[ci].toUpperCase(), hCpl));
    }
    const headH = Math.max(58, Math.ceil(maxHeadLines * (headFs * 1.34) + 26));

    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = (cell || '').replace(/[*`]/g, '');
            const cpl = Math.max(4, Math.floor((colWidths[cIdx] - cellPadX * 2) / charPx));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(52, Math.ceil(maxLines * linePx + 20));
    });
    const totalH = headH + rowHeights.reduce((a, b) => a + b, 0);
    return { numCols, colWidths, headFs, bodyFs, cellPadX, headH, rowHeights, totalH };
}

function setPageColumnsStartY(pageIdxVal, newTopY) {
    for (let k = 0; k < COLUMNS.length; k++) {
        if (COLUMNS[k].pageIdx === pageIdxVal) {
            COLUMNS[k].topY = newTopY;
        }
    }
}

function moveToCol1OfCurrentPage(newY) {
    const curPageIdx = curCol().pageIdx;
    for (let k = 0; k < COLUMNS.length; k++) {
        if (COLUMNS[k].pageIdx === curPageIdx && COLUMNS[k].col === 1) {
            colIdx = k;
            curY = newY;
            setSpread(COLUMNS[k].sp);
            return;
        }
    }
}

function renderFullWidthCatalogTable(headingBlk, tblBlk, introParaBlk = null) {
    const m = measureCatalogTable(tblBlk);
    const cellStyles = makeTableStyles(m.bodyFs);
    const hLevel = headingBlk ? headingBlk.level : 0;
    const hTitle = headingBlk ? headingBlk.text : '';
    const banH = hLevel === 2 ? 76 : (hLevel === 3 ? 58 : (hLevel >= 4 ? 46 : 0));
    const banGap = banH > 0 ? 12 : 0;
    const introLines = introParaBlk ? estimateLines(introParaBlk.text, 118) : 0;
    const introH = introParaBlk ? Math.ceil(introLines * 44.5 + 14) : 0;
    const introGap = introParaBlk ? 10 : 0;

    let c = curCol();
    let startY;
    if (c.col === 1 && curY <= c.topY + 12) {
        startY = curY;
    } else if (c.col === 2) {
        startY = Math.max(pageCol1EndY[c.page] || c.topY, curY) + 24;
    } else if (c.col === 1 && curY <= c.topY + 1200 && (curY + 24 + banH + banGap + introH + introGap + m.totalH <= c.botY - 350)) {
        startY = curY + 24;
    } else {
        startNewPage();
        c = curCol();
        startY = curY;
    }

    const minRowsToFit = Math.min(tblBlk.rows.length, tblBlk.rows.length <= 6 ? tblBlk.rows.length : 5);
    const minNeededH = banH + banGap + introH + introGap + m.headH + m.rowHeights.slice(0, minRowsToFit).reduce((a, b) => a + b, 0) + 16;
    if (startY + minNeededH > c.botY && startY > COL_TOP_Y + 20) {
        startNewPage();
        c = curCol();
        startY = curY;
    }

    let y = startY;
    let rowCursor = 0;
    let isFirstChunk = true;

    while (rowCursor < tblBlk.rows.length) {
        c = curCol();
        setSpread(c.sp);
        const pageX = c.pageX;

        if (isFirstChunk && headingBlk) {
            if (hLevel === 2) {
                y += addH2Banner(c.sp, pageX, y, CONTENT_W, hTitle, `CatH2_${++frameSeq}`, 76, 35) + banGap;
            } else if (hLevel === 3) {
                y += addH3BlazeBanner(c.sp, pageX, y, CONTENT_W, hTitle, `CatH3_${++frameSeq}`, 58, 26.5) + banGap;
            } else {
                y += addH4BlazeTag(c.sp, pageX, y, hTitle, `CatH4_${++frameSeq}`, 46, 22.0, CONTENT_W) + banGap;
            }
        }
        if (isFirstChunk && introParaBlk) {
            const sbIntro = StoryBuilder.create(); sbIntro.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbIntro.setParagraphAtts(mkP(0, 0, 1.34));
            appendRuns(sbIntro, introParaBlk.runs, BODY_STYLES);
            addFrame(c.sp, pageX, y, CONTENT_W, introH, sbIntro, `CatIntro_${++frameSeq}`);
            y += introH + introGap;
        }

        let chunkEnd = rowCursor;
        let chunkRowsH = 0;
        const availH = c.botY - y - m.headH - 8;
        while (chunkEnd < tblBlk.rows.length) {
            if (chunkEnd > rowCursor && chunkRowsH + m.rowHeights[chunkEnd] > availH) break;
            chunkRowsH += m.rowHeights[chunkEnd];
            chunkEnd++;
        }

        const chunkTableH = m.headH + chunkRowsH;
        const shadowBase = addRect(c.sp, pageX, y, CONTENT_W, chunkTableH, colWhite);
        applyDropShadow(shadowBase, colHull, 0.15, 18.0, 8.0, -0.85);

        addRect(c.sp, pageX, y, CONTENT_W, m.headH, makeLinearGrad(pageX, y, CONTENT_W, m.headH, colHull, colCobalt));
        let cx = pageX;
        for (let ci = 0; ci < m.numCols; ci++) {
            const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbH.setGlyphAtts(mkG(fontDisplayBold, m.headFs, colWhite, 0.02));
            sbH.setParagraphAtts(mkP(0, 0, 1.15));
            const hLabel = (!isFirstChunk && ci === 0) ? (tblBlk.headers[ci].toUpperCase() + ' (CONT.)') : tblBlk.headers[ci].toUpperCase();
            sbH.addText(hLabel);
            addFrame(c.sp, cx + m.cellPadX, y + 10, m.colWidths[ci] - m.cellPadX * 2, m.headH - 12, sbH, `CatTH_${++frameSeq}`);
            cx += m.colWidths[ci];
        }

        let ry = y + m.headH;
        for (let rIdx = rowCursor; rIdx < chunkEnd; rIdx++) {
            const row = tblBlk.rows[rIdx];
            const rh = m.rowHeights[rIdx];
            const bg = (rIdx % 2 === 0) ? colCardGlass : colIceTint;
            addRect(c.sp, pageX, ry, CONTENT_W, rh, bg, colBorder, 1.0);
            cx = pageX;
            const preRunsRow = (tblBlk.cell_runs && tblBlk.cell_runs[rIdx]) ? tblBlk.cell_runs[rIdx] : null;
            for (let ci = 0; ci < m.numCols; ci++) {
                const rawCell = row[ci] || '';
                const sbC = StoryBuilder.create(); sbC.setToFrameTextDefaultStyle(doc.dpi, doc.format);
                sbC.setParagraphAtts(mkP(0, 0, 1.24));
                const runs = (preRunsRow && preRunsRow[ci]) ? preRunsRow[ci] : parseCellRuns(rawCell);
                appendRuns(sbC, runs, cellStyles);
                addFrame(c.sp, cx + m.cellPadX, ry + 10, m.colWidths[ci] - m.cellPadX * 2, rh - 14, sbC, `CatTC_${++frameSeq}`);
                cx += m.colWidths[ci];
            }
            ry += rh;
        }

        addRect(c.sp, pageX, y + m.headH - 2, CONTENT_W, 3.5, colOrange);
        addRect(c.sp, pageX, y, CONTENT_W, chunkTableH, null, colCobalt, 2.0);

        rowCursor = chunkEnd;
        isFirstChunk = false;
        y = ry + 26;
        pageFullWidthEndY[c.page] = y;

        if (rowCursor < tblBlk.rows.length) {
            startNewPage();
            y = curY;
        } else {
            if (c.botY - y >= 380) {
                setPageColumnsStartY(c.pageIdx, y);
                moveToCol1OfCurrentPage(y);
            } else {
                startNewPage();
            }
        }
    }
}

function estimateListMinKeepH(listBlk) {
    if (!listBlk || !listBlk.items || !listBlk.items.length) return 150;
    const l0 = Math.min(3, estimateLines('◈  ' + listBlk.items[0].text, 54));
    let h = Math.ceil(l0 * 45.8 + 18);
    if (l0 <= 1 && listBlk.items.length >= 2) {
        const l1 = Math.min(2, estimateLines('◈  ' + listBlk.items[1].text, 54));
        h += Math.ceil(l1 * 45.8 + 12);
    }
    return h;
}

function estimateBlockMinKeepH(blocks, startIdx) {
    const blk = blocks[startIdx];
    if (!blk) return 200;
    if (blk.type === 'callout') return calcCalloutHeight(blk).boxH + 24;
    if (blk.type === 'code_block') return 260;
    if (blk.type === 'paragraph') {
        const lines = estimateLines(blk.text, 55);
        let h = Math.ceil(Math.min(lines, 9) * 46.8 + 20);
        const nextBlk = blocks[startIdx + 1];
        if ((lines <= 3 || blk.text.trim().endsWith(':')) && nextBlk) {
            if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                h = Math.ceil(lines * 46.8 + 20 + estimateListMinKeepH(nextBlk));
            } else if (nextBlk.type === 'paragraph') {
                h = Math.ceil(lines * 46.8 + 20 + Math.min(3, estimateLines(nextBlk.text, 55)) * 46.8 + 16);
            }
        }
        return Math.max(h, 210);
    }
    if (blk.type === 'list' && blk.items && blk.items.length) {
        return Math.max(estimateListMinKeepH(blk) + 12, 190);
    }
    if (blk.type === 'heading') {
        if (blk.level === 4) return 60 + estimateBlockMinKeepH(blocks, startIdx + 1);
        return 260;
    }
    return 200;
}

// 8. Flow All 4 Sections Continuously Across Chapter 6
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
                curY += 22;
            }
            continue;
        }

        if (blk.type === 'heading') {
            if (blk.level === 1 && sIdx === 0) continue;

            // Combat Walkthrough Example -> 1-Col 3-Sliced Ruggedized Datapad (collecting all sub-turns until next H2!)
            if (blk.level === 2 && /^combat walkthrough:/i.test(blk.text.trim())) {
                const exBlocks = [];
                let j = i + 1;
                while (j < blocks.length && !(blocks[j].type === 'heading' && blocks[j].level <= 2)) {
                    if (blocks[j].type !== 'thematic_break') exBlocks.push(blocks[j]);
                    j++;
                }
                if (exBlocks.length > 0) {
                    renderOneColDatapadExample(blk.text, exBlocks);
                    i = j - 1;
                    continue;
                }
            }

            // Start "Starships of the Sphere (The Hangar Bay)" cleanly on a fresh page with full-width H2 + intro + unsplit table!
            if (blk.level === 2 && /hangar bay/i.test(blk.text)) {
                startNewPage();
                const c = curCol();
                setSpread(c.sp);
                curY += addH2Banner(c.sp, c.pageX, curY, CONTENT_W, blk.text, `H2_${++frameSeq}`, 76, 35) + 14;
                if (nextBlk && nextBlk.type === 'paragraph') {
                    const pLines = estimateLines(nextBlk.text, 118);
                    const pH = Math.ceil(pLines * 44.5 + 14);
                    const sbIntro = StoryBuilder.create(); sbIntro.setToFrameTextDefaultStyle(doc.dpi, doc.format);
                    sbIntro.setParagraphAtts(mkP(0, 0, 1.36));
                    appendRuns(sbIntro, nextBlk.runs, BODY_STYLES);
                    addFrame(c.sp, c.pageX, curY, CONTENT_W, pH, sbIntro, `HangarIntro_${++frameSeq}`);
                    curY += pH + 16;
                    i++;
                }
                setPageColumnsStartY(c.pageIdx, curY);
                continue;
            }

            // Heading directly followed by a Full-Width Catalog Table
            if (nextBlk && nextBlk.type === 'table') {
                renderFullWidthCatalogTable(blk, nextBlk, null);
                i++;
                continue;
            }

            // Heading followed by a short intro paragraph + Full-Width Catalog Table
            const nextNextBlk = blocks[i + 2] || null;
            if (nextBlk && nextBlk.type === 'paragraph' && nextNextBlk && nextNextBlk.type === 'table') {
                renderFullWidthCatalogTable(blk, nextNextBlk, nextBlk);
                i += 2;
                continue;
            }

            const nextMinH = estimateBlockMinKeepH(blocks, i + 1);
            if (blk.level <= 2) {
                if (curY > curCol().topY + 20) curY += 16;
                ensureSpace(76 + 18 + Math.max(nextMinH, 280) + 20);
                const c = curCol();
                setSpread(c.sp);
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `H2_${++frameSeq}`, 76, 35) + 18;
                continue;
            }
            if (blk.level === 3) {
                if (curY > curCol().topY + 20) curY += 12;
                ensureSpace(58 + 16 + nextMinH + 14);
                const c = curCol();
                setSpread(c.sp);
                curY += addH3BlazeBanner(c.sp, c.x, curY, COL_W, blk.text, `H3_${++frameSeq}`, 58, 26.5) + 16;
                continue;
            }
            if (blk.level >= 4) {
                if (curY > curCol().topY + 20) curY += 10;
                ensureSpace(46 + 14 + nextMinH + 12);
                const c = curCol();
                setSpread(c.sp);
                curY += addH4BlazeTag(c.sp, c.x, curY, blk.text, `H4_${++frameSeq}`, 46, 22.0) + 14;
                continue;
            }
        }

        if (blk.type === 'table') {
            renderFullWidthCatalogTable(null, blk, null);
            continue;
        }
        if (blk.type === 'code_block') {
            renderSchematicBlock(blk);
            continue;
        }
        if (blk.type === 'callout') {
            renderCalloutBlock(blk);
            continue;
        }
        if (blk.type === 'paragraph') {
            if (nextBlk) {
                const pLines = estimateLines(blk.text, 55);
                if (pLines <= 3 || blk.text.trim().endsWith(':')) {
                    const pH = Math.ceil(pLines * 46.8 + 20);
                    if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                        ensureSpace(pH + estimateListMinKeepH(nextBlk));
                    } else if (nextBlk.type === 'code_block') {
                        ensureSpace(pH + 260);
                    }
                }
            }
            renderParagraphBlock(blk);
            continue;
        }
        if (blk.type === 'list') {
            renderListBlock(blk);
            continue;
        }
    }
    console.log(`AFTER_SEC_${sIdx}: colIdx=${colIdx} pageIdx=${curCol().pageIdx} folio=${curCol().page} y=${Math.round(curY)}`);
}

console.log('USED_PAGES=' + curCol().pageIdx);

// Closing Winged Split Corsair Star ornament centered cleanly across the page in remaining space
{
    const c = curCol();
    const maxUsedY = (c.col === 2) ? Math.max(pageCol1EndY[c.page] || c.topY, curY) : curY;
    const remH = c.botY - maxUsedY;
    if (remH >= 250) {
        setSpread(c.sp);
        const ox = c.pageX;
        const ow = CONTENT_W;
        const oy = maxUsedY + Math.round((remH - 200) / 2);
        const lineW = Math.min(480, Math.round((ow - 260) / 2));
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


def run_affinity_mcp(js_code: str, render_previews: bool = True) -> dict:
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

    def wait_for(req_id, timeout=360):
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
    res = wait_for(3, timeout=360)
    content = res.get("result", {}).get("content", [])
    output = "\n".join(c.get("text", "") for c in content if isinstance(c, dict))
    print("=== AFFINITY SCRIPT OUTPUT ===")
    print(output)
    if res.get("error") or res.get("result", {}).get("isError"):
        raise RuntimeError(f"Affinity script error: {res}")

    m_uuid = re.search(r"SESSION_UUID=([A-Fa-f0-9\-]+)", output)
    m_sp = re.search(r"SPREAD_COUNT=(\d+)", output)
    m_used = re.search(r"USED_PAGES=(\d+)", output)
    m_ov = re.search(r"TOTAL_OVERFLOWS=(\d+)", output)
    doc_uuid = m_uuid.group(1) if m_uuid else None
    spread_count = int(m_sp.group(1)) if m_sp else 14
    used_pages = int(m_used.group(1)) if m_used else PAGE_COUNT_DEFAULT
    overflows = int(m_ov.group(1)) if m_ov else -1

    m_saved = re.search(r"SAVED=(.+)", output)
    desktop_afpub = Path(m_saved.group(1).strip()) if m_saved else (DESKTOP / "06_Starships.afpub")
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    dest_afpub = CHAPTERS_DIR / "06_Starships.afpub"
    if render_previews and desktop_afpub.exists():
        shutil.copy2(desktop_afpub, dest_afpub)
        print(f"[OK] Copied {desktop_afpub} -> {dest_afpub}")

    if render_previews and doc_uuid:
        PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
        for old_p in PREVIEWS_DIR.glob("ch06_spread_*.jpg"):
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
                    out_jpg = PREVIEWS_DIR / f"ch06_spread_{sp_idx}.jpg"
                    out_jpg.write_bytes(base64.b64decode(item["data"]))
                    print(f"[OK] Rendered spread {sp_idx} -> {out_jpg}")
                    break

    return {"used_pages": used_pages, "overflows": overflows, "output": output}


PAGE_COUNT_DEFAULT = 18


def build_js(page_count: int, save_name: str) -> str:
    return (
        JS_TEMPLATE
        .replace("__START_FOLIO__", "101")
        .replace("__PAGE_COUNT__", str(page_count))
        .replace("__SAVE_NAME__", save_name)
    )


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage-only", action="store_true", help="Stage assets and write JS script without running Affinity MCP.")
    ap.add_argument("--pages", type=int, default=PAGE_COUNT_DEFAULT, help="Page count for Chapter 6 (starts at folio 101).")
    ap.add_argument("--no-previews", action="store_true", help="Run layout pass without rendering spread previews (for exact page sizing).")
    args = ap.parse_args()

    stage_assets()
    save_name = f"06_Starships_{int(time.time() * 1000)}.afpub"
    js_code = build_js(args.pages, save_name)
    JS_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    JS_OUT_PATH.write_text(js_code, encoding="utf-8")
    shutil.copy2(JS_OUT_PATH, DESKTOP_ASSETS / "build_chapter_06_specimen_l.js")
    print(f"[OK] Staged assets and wrote {JS_OUT_PATH} ({len(js_code)} bytes, pages={args.pages}, save={save_name})")
    if args.stage_only:
        return

    run_affinity_mcp(js_code, render_previews=(not args.no_previews))


if __name__ == "__main__":
    main()
