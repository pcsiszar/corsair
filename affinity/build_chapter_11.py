#!/usr/bin/env python3
"""
Builds `affinity/chapters/11_GM_Threats_and_Rewards.afpub` in the locked-in
Specimen L ("Corsair Hull & Datapad") house style via Affinity Publisher MCP.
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
JS_OUT_PATH = REPO_ROOT / "affinity" / "designs" / "scripts" / "build_chapter_11_specimen_l.js"
CHAPTERS_DIR = REPO_ROOT / "affinity" / "chapters"
PREVIEWS_DIR = REPO_ROOT / "affinity" / "previews"


def stage_assets() -> dict:
    DESKTOP_ASSETS.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [sys.executable, str(REPO_ROOT / "affinity" / "pipeline" / "md_to_ast.py"), "--chapter", "11_gm_threats_and_rewards"],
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

    ch_dest = DESKTOP_ASSETS / "chapters"
    ch_dest.mkdir(parents=True, exist_ok=True)
    ch11 = hw_dir / "chapters" / "chapter_11.png"
    if ch11.exists():
        shutil.copy2(ch11, ch_dest / "chapter_11.png")

    icon_src = REPO_ROOT / "assets" / "images" / "icons" / "mechanical" / "png"
    icon_dest = DESKTOP_ASSETS / "icons"
    icon_dest.mkdir(parents=True, exist_ok=True)
    if icon_src.exists():
        for p in icon_src.glob("*.png"):
            shutil.copy2(p, icon_dest / p.name)

    ast_path = DESKTOP_ASSETS / "ast" / "11_gm_threats_and_rewards.json"
    return json.loads(ast_path.read_text(encoding="utf-8"))


JS_TEMPLATE = r"""// ============================================================================
// CORSAIR CORE RULEBOOK — CHAPTER 11: ADVERSARIES, CONTRACTS & EXOTIC HARDWARE
// Auto-generated from compiled AST (`11_gm_threats_and_rewards.json`) — Verbatim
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

const AST = JSON.parse(File.readAll(Application.userDesktopPath + '/corsair_generated_assets/ast/11_gm_threats_and_rewards.json').toString());
const START_FOLIO = __START_FOLIO__;
const PAGE_COUNT = __PAGE_COUNT__;

// Note: Do not call d.close() on previously open documents, as Affinity's GUI can block on a close/save prompt.

// 1. Load Specimen L Assets
const assetsDir    = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere   = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar       = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapter11  = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_11.png');
const bmBannerHull = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');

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

// 4. Create Facing-Pages A4 Document (Starts on Recto Folio 209)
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

function estimateLines(text, charsPerLine = 54) {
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

function cleanHeadingTitle(rawTitle) {
    return (rawTitle || '').replace(/\*/g, '').trim().toUpperCase();
}

function getHeadingIcons(title) {
    const t = title.trim().toUpperCase();
    if (t.includes('BESTIARY') || t.includes('NON-FACTION')) return ['hit'];
    if (t.includes('VOIDCRAFT')) return ['crit'];
    if (t.includes('EXOTIC HARDWARE')) return ['upgrade'];
    if (t.includes('MISSION GENERATOR')) return ['gambit'];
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

function measureH2Banner(rawTitle, w = COL_W, baseFontSize = 34) {
    const title = cleanHeadingTitle(rawTitle);
    const iconReserve = getHeadingIcons(rawTitle).length ? 74 : 0;
    const availW = w - 44 - iconReserve;
    const estSingleW = title.length * baseFontSize * 0.80;
    if (estSingleW <= availW) {
        return { h: 76, fontSize: baseFontSize, multiLine: false };
    }
    const shrunk = Math.floor(baseFontSize * (availW / estSingleW));
    if (shrunk >= 22) {
        return { h: 76, fontSize: shrunk, multiLine: false };
    }
    const fs2 = 25.5;
    const cpl = Math.floor(availW / (fs2 * 0.80));
    const lines = Math.max(2, estimateLines(title, cpl));
    const h = Math.ceil(lines * (fs2 * 1.32) + 32);
    return { h, fontSize: fs2, multiLine: true };
}

function addH2Banner(sp, x, y, w, rawTitle, label) {
    const title = cleanHeadingTitle(rawTitle);
    const icons = getHeadingIcons(rawTitle);
    const m = measureH2Banner(rawTitle, w, 34);
    const ruleH = 4.0;
    const bar = addRect(sp, x, y, w, m.h, makeLinearGrad(x, y, w, m.h, colHull, colCobalt));
    applyDropShadow(bar, colHull, 0.18, 16.0, 8.0, -0.85);
    addRect(sp, x, y + m.h - ruleH, w, ruleH, colOrange);
    const iconReserve = drawBannerIcons(sp, x + w, y, m.h - ruleH, icons, false);

    const availW = w - 44 - iconReserve;
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, m.fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, m.multiLine ? 1.18 : 1.05));
    sb.addText(title);
    if (m.multiLine) {
        addFrame(sp, x + 22, y + 14, availW, m.h - ruleH - 16, sb, label);
    } else {
        addFrame(sp, x + 22, goldmanCenterY(y, m.h - ruleH, m.fontSize), availW, Math.ceil(m.fontSize * 1.45), sb, label);
    }
    return m.h;
}

function measureH3Banner(rawTitle, w = COL_W, baseFontSize = 26) {
    const title = cleanHeadingTitle(rawTitle);
    const availW = w - 36;
    const estSingleW = title.length * baseFontSize * 0.82;
    if (estSingleW <= availW) {
        return { h: 58, fontSize: baseFontSize, multiLine: false };
    }
    const shrunk = Math.floor(baseFontSize * (availW / estSingleW));
    if (shrunk >= 21.0) {
        return { h: 58, fontSize: shrunk, multiLine: false };
    }
    const fs2 = 22.0;
    const cpl = Math.floor(availW / (fs2 * 0.82));
    const lines = Math.max(2, estimateLines(title, cpl));
    const h = Math.ceil(lines * (fs2 * 1.32) + 26);
    return { h, fontSize: fs2, multiLine: true };
}

function addH3BlazeBanner(sp, x, y, w, rawTitle, label) {
    const title = cleanHeadingTitle(rawTitle);
    const m = measureH3Banner(rawTitle, w, 26);
    const ruleH = 3.5;
    const bar = addRect(sp, x, y, w, m.h, makeLinearGrad(x, y, w, m.h, colOrange, colOrangeDeep));
    applyDropShadow(bar, colHull, 0.14, 12.0, 6.0, -0.85);
    addRect(sp, x, y + m.h - ruleH, w, ruleH, colHull);

    const availW = w - 36;
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, m.fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, m.multiLine ? 1.18 : 1.05));
    sb.addText(title);
    if (m.multiLine) {
        addFrame(sp, x + 18, y + 12, availW, m.h - ruleH - 14, sb, label);
    } else {
        addFrame(sp, x + 18, goldmanCenterY(y, m.h - ruleH, m.fontSize), availW, Math.ceil(m.fontSize * 1.45), sb, label);
    }
    return m.h;
}

function measureH4Tag(rawTitle, maxW = COL_W, baseFontSize = 21.5) {
    const title = cleanHeadingTitle(rawTitle);
    const estSingleW = Math.ceil(title.length * baseFontSize * 0.82 + 48);
    if (estSingleW <= maxW) {
        return { h: 46, tagW: Math.max(460, estSingleW), fontSize: baseFontSize, multiLine: false };
    }
    const availW = maxW - 36;
    const shrunk = Math.floor(baseFontSize * (availW / (title.length * baseFontSize * 0.82)));
    if (shrunk >= 19.0) {
        return { h: 46, tagW: maxW, fontSize: shrunk, multiLine: false };
    }
    const fs2 = 19.5;
    const cpl = Math.floor(availW / (fs2 * 0.82));
    const lines = Math.max(2, estimateLines(title, cpl));
    const h = Math.ceil(lines * (fs2 * 1.32) + 22);
    return { h, tagW: maxW, fontSize: fs2, multiLine: true };
}

function addH4BlazeTag(sp, x, y, rawTitle, label, maxW = COL_W) {
    const title = cleanHeadingTitle(rawTitle);
    const m = measureH4Tag(rawTitle, maxW, 21.5);
    const ruleH = 2.5;
    const grad = makeLinearGrad(x, y, m.tagW, m.h, colOrangeDeep, colOrange);
    const tag = addChamferRect(sp, x, y, m.tagW, m.h, grad, 11);
    applyDropShadow(tag, colHull, 0.12, 8.0, 4.0, -0.85);
    addRect(sp, x, y + m.h - ruleH, m.tagW, ruleH, colHull);

    const availW = m.tagW - 36;
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, m.fontSize, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 0, m.multiLine ? 1.16 : 1.05));
    sb.addText(title);
    if (m.multiLine) {
        addFrame(sp, x + 16, y + 10, availW, m.h - ruleH - 12, sb, label);
    } else {
        addFrame(sp, x + 16, goldmanCenterY(y, m.h - ruleH, m.fontSize), availW, Math.ceil(m.fontSize * 1.45), sb, label);
    }
    return m.h;
}

function addH5Subhead(sp, x, y, w, rawTitle, label) {
    const title = cleanHeadingTitle(rawTitle);
    const availW = w - 24;
    let fs = 21.5;
    const estW = title.length * fs * 0.82;
    const multi = estW > availW && (fs * (availW / estW)) < 17.0;
    if (!multi && estW > availW) {
        fs = Math.max(17.0, Math.floor(fs * (availW / estW)));
    }
    const h = multi ? 66 : 42;
    addRect(sp, x, y + 4, 7, h - 10, colOrange);
    addRect(sp, x + 7, y + h - 2.0, w - 7, 2.0, colBorder);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, multi ? 19.5 : fs, colCobalt, 0.02));
    sb.setParagraphAtts(mkP(0, 0, multi ? 1.16 : 1.05));
    sb.addText(title);
    if (multi) {
        addFrame(sp, x + 18, y + 8, availW, h - 10, sb, label);
    } else {
        addFrame(sp, x + 18, goldmanCenterY(y, h - 4, fs), availW, Math.ceil(fs * 1.45), sb, label);
    }
    return h;
}

function cleanLatexText(s) {
    return (s || '')
        .replace(/\$\s*([^$]+?)\s*\$/g, (_, inner) => inner.replace(/\\text\{([^}]*)\}/g, '$1').replace(/\\&/g, '&').replace(/\\/g, '').trim())
        .replace(/\\text\{([^}]*)\}/g, '$1')
        .replace(/\\&/g, '&');
}

function parseCellRuns(raw) {
    const cleaned = cleanLatexText(raw);
    const runs = [];
    const re = /(\*\*\*[^*]+\*\*\*|\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g;
    let pos = 0, m;
    while ((m = re.exec(cleaned)) !== null) {
        if (m.index > pos) runs.push({ style: 'regular', text: cleaned.slice(pos, m.index) });
        const tok = m[0];
        if (tok.startsWith('***')) runs.push({ style: 'bold_italic', text: tok.slice(3, -3) });
        else if (tok.startsWith('**')) runs.push({ style: 'bold', text: tok.slice(2, -2) });
        else if (tok.startsWith('*')) runs.push({ style: 'italic', text: tok.slice(1, -1) });
        else if (tok.startsWith('`')) runs.push({ style: 'mono', text: tok.slice(1, -1) });
        pos = m.index + tok.length;
    }
    if (pos < cleaned.length) runs.push({ style: 'regular', text: cleaned.slice(pos) });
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

const BODY_STYLES = {
    regular:    mkG(fontBody, 33.5, colBodyInk),
    bold:       mkG(fontBodyBold, 33.5, colHull),
    italic:     mkG(fontBodyItal, 34.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 33.5, colCobalt),
    mono:       mkG(fontMonoBold, 29.5, colOrangeDeep),
};

const CALLOUT_LIGHT_STYLES = {
    regular:    mkG(fontBody, 30.5, colBodyInk),
    bold:       mkG(fontBodyBold, 30.5, colHull),
    italic:     mkG(fontBodyItal, 31.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 30.5, colCobalt),
    mono:       mkG(fontMonoBold, 27.0, colOrangeDeep),
};

function appendRuns(sb, runs, styles) {
    for (const r of runs) {
        const st = r.style || 'regular';
        if (st === 'bold') sb.setGlyphAtts(styles.bold);
        else if (st === 'italic') sb.setGlyphAtts(styles.italic);
        else if (st === 'bold_italic') sb.setGlyphAtts(styles.boldItalic);
        else if (st === 'mono') sb.setGlyphAtts(styles.mono);
        else sb.setGlyphAtts(styles.regular);
        sb.addText(cleanLatexText(r.text));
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
        addFrame(sp, contentX + fStarW + 16, 3350, 1400, 36, sbT, `P${folioNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX + CONTENT_W - 160, 3346, 160, 44, sbNum, `P${folioNum}_Folio`);
    }
}

// 6. Build Ordered Columns Across All Pages
const CHAPTER_HEAD_TITLE = 'Chapter 11: Adversaries, Contracts & Exotic Hardware';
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

// --- PAGE 1 HERO H1 CHAPTER 11 OPENER BANNER ---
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
    const numW = Math.round(numH * (bmChapter11.width / bmChapter11.height));
    const numX = bx + 102 + starW;
    const numNode = addImage(sp, numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapter11);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(sp, numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 44, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('ADVERSARIES, CONTRACTS & EXOTIC HARDWARE');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 22.5, colSkyBright, 0.05));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('BESTIARY, VOIDCRAFT, TIERED EXOTIC GEAR & MISSION GENERATOR');
    addFrame(sp, numX + numW + 58, banY + 72, CONTENT_W - (numX + numW + 58 - bx) - 70, 134, sb, 'Ch11_H1_Title');
}

// 7. Column Flow State Machine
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

function setPageColumnsStartY(pageIdxVal, newTopY) {
    for (let k = 0; k < COLUMNS.length; k++) {
        if (COLUMNS[k].pageIdx === pageIdxVal) {
            COLUMNS[k].topY = newTopY;
            COLUMNS[k].botY = COL_BOT_Y;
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

function ensureSpace(neededH) {
    if (curY + neededH > curCol().botY && curY > curCol().topY + 10) {
        nextCol();
    }
}

// ============================================================================
// 1-COLUMN TABLE ENGINE (`COL_W = 1030 px` — Roll Tables & Rarity Ladder)
// ============================================================================
function getOneColTableSpec(headers) {
    const n = headers.length;
    const h0 = (headers[0] || '').toLowerCase().trim();
    if (n === 2 && /^d\d+$/.test(h0)) {
        return {
            colWidths: [92, COL_W - 92], // 938
            headFs: 17.0,
            bodyFs: 23.0,
            charPx: 12.2,
            linePx: 32.0,
            cellPadX: 10,
        };
    }
    if (n === 3 && /^d\d+$/.test(h0)) {
        return {
            colWidths: [86, 265, COL_W - 351], // 679
            headFs: 16.5,
            bodyFs: 22.5,
            charPx: 12.0,
            linePx: 31.5,
            cellPadX: 9,
        };
    }
    if (n === 4 && h0.includes('tier')) {
        return {
            colWidths: [145, 225, 200, COL_W - 570], // 460
            headFs: 15.5,
            bodyFs: 21.5,
            charPx: 11.6,
            linePx: 30.5,
            cellPadX: 8,
        };
    }
    const eq = Math.floor(COL_W / n);
    const arr = Array(n).fill(eq);
    arr[n - 1] = COL_W - eq * (n - 1);
    return { colWidths: arr, headFs: 16.5, bodyFs: 22.0, charPx: 11.8, linePx: 31.0, cellPadX: 9 };
}

function measureOneColTable(tblBlk) {
    const numCols = tblBlk.headers.length;
    const spec = getOneColTableSpec(tblBlk.headers);
    const { colWidths, headFs, bodyFs, charPx, linePx, cellPadX } = spec;

    let maxHeadLines = 1;
    for (let ci = 0; ci < numCols; ci++) {
        const hCpl = Math.max(4, Math.floor((colWidths[ci] - cellPadX * 2) / (headFs * 0.72)));
        maxHeadLines = Math.max(maxHeadLines, estimateLines(tblBlk.headers[ci].toUpperCase(), hCpl));
    }
    const headH = Math.max(50, Math.ceil(maxHeadLines * (headFs * 1.36) + 22));

    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = cleanLatexText(cell || '').replace(/[*`]/g, '');
            const cpl = Math.max(4, Math.floor((colWidths[cIdx] - cellPadX * 2) / charPx));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(48, Math.ceil(maxLines * linePx + 22));
    });
    const totalH = headH + rowHeights.reduce((a, b) => a + b, 0);
    return { numCols, colWidths, headFs, bodyFs, cellPadX, headH, rowHeights, totalH };
}

function renderOneColTable(tblBlk) {
    const m = measureOneColTable(tblBlk);
    const cellStyles = makeTableStyles(m.bodyFs);
    if (curY > curCol().topY + 12) curY += 8;

    if (m.totalH + 20 <= (curCol().botY - curCol().topY)) {
        ensureSpace(m.totalH + 20);
        const c = curCol();
        setSpread(c.sp);
        drawOneColTableChunk(c, curY, tblBlk, m, cellStyles, 0, tblBlk.rows.length, true);
        curY += m.totalH + 18;
        return;
    }

    let rowCursor = 0;
    let isFirst = true;
    while (rowCursor < tblBlk.rows.length) {
        if (curY + m.headH + m.rowHeights[rowCursor] + 24 > curCol().botY && curY > curCol().topY + 20) {
            nextCol();
        }
        const c = curCol();
        setSpread(c.sp);
        const availH = c.botY - curY - m.headH - 10;
        let endIdx = rowCursor;
        let sumH = 0;
        while (endIdx < tblBlk.rows.length) {
            if (endIdx > rowCursor && sumH + m.rowHeights[endIdx] > availH) break;
            sumH += m.rowHeights[endIdx];
            endIdx++;
        }
        drawOneColTableChunk(c, curY, tblBlk, m, cellStyles, rowCursor, endIdx, isFirst);
        curY += m.headH + sumH + 18;
        rowCursor = endIdx;
        isFirst = false;
        if (rowCursor < tblBlk.rows.length) nextCol();
    }
}

function drawOneColTableChunk(c, startY, tblBlk, m, cellStyles, rowStart, rowEnd, isFirst) {
    const x = c.x;
    const y = startY;
    const rowsH = m.rowHeights.slice(rowStart, rowEnd).reduce((a, b) => a + b, 0);
    const totalH = m.headH + rowsH;

    const shadowBase = addRect(c.sp, x, y, COL_W, totalH, colWhite);
    applyDropShadow(shadowBase, colHull, 0.15, 16.0, 7.0, -0.85);

    addRect(c.sp, x, y, COL_W, m.headH, makeLinearGrad(x, y, COL_W, m.headH, colHull, colCobalt));
    let cx = x;
    for (let ci = 0; ci < m.numCols; ci++) {
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontDisplayBold, m.headFs, colWhite, 0.02));
        sbH.setParagraphAtts(mkP(0, 0, 1.15));
        const hLabel = (!isFirst && ci === 0) ? (tblBlk.headers[ci].toUpperCase() + ' (CONT.)') : tblBlk.headers[ci].toUpperCase();
        sbH.addText(hLabel);
        addFrame(c.sp, cx + m.cellPadX, y + 9, m.colWidths[ci] - m.cellPadX * 2, m.headH - 10, sbH, `OneCTH_${++frameSeq}`);
        cx += m.colWidths[ci];
    }

    let ry = y + m.headH;
    for (let rIdx = rowStart; rIdx < rowEnd; rIdx++) {
        const row = tblBlk.rows[rIdx];
        const rh = m.rowHeights[rIdx];
        const bg = (rIdx % 2 === 0) ? colCardGlass : colIceTint;
        addRect(c.sp, x, ry, COL_W, rh, bg, colBorder, 1.0);
        cx = x;
        const preRunsRow = (tblBlk.cell_runs && tblBlk.cell_runs[rIdx]) ? tblBlk.cell_runs[rIdx] : null;
        for (let ci = 0; ci < m.numCols; ci++) {
            const rawCell = row[ci] || '';
            const sbC = StoryBuilder.create(); sbC.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbC.setParagraphAtts(mkP(0, 0, 1.24));
            const runs = (preRunsRow && preRunsRow[ci]) ? preRunsRow[ci] : parseCellRuns(rawCell);
            appendRuns(sbC, runs, cellStyles);
            addFrame(c.sp, cx + m.cellPadX, ry + 8, m.colWidths[ci] - m.cellPadX * 2, rh - 10, sbC, `OneCTC_${++frameSeq}`);
            cx += m.colWidths[ci];
        }
        ry += rh;
    }

    addRect(c.sp, x, y + m.headH - 2, COL_W, 3.0, colOrange);
    addRect(c.sp, x, startY, COL_W, totalH, null, colCobalt, 1.8);
}

// ============================================================================
// FULL-WIDTH CATALOG TABLE ENGINE (`CONTENT_W = 2130 px`)
// Used for Adversary Starship Comparison (10 cols) & Exotic Hardware Catalog (6x29)
// ============================================================================
function getCatalogTableSpec(headers) {
    const n = headers.length;
    const h0 = (headers[0] || '').toLowerCase();
    if (n === 10 && h0.includes('vessel')) {
        // Adversary Starship Comparison Table (10 cols)
        return {
            colWidths: [250, 165, 125, 195, 115, 105, 105, 225, 315, CONTENT_W - 1600], // 530
            headFs: 15.5,
            bodyFs: 20.5,
            charPx: 11.2,
            linePx: 29.0,
            cellPadX: 8,
        };
    }
    if (n === 6 && h0.includes('item')) {
        // Catalog of Exotic Hardware (6 cols x 29 rows)
        return {
            colWidths: [350, 110, 290, 130, 195, CONTENT_W - 1075], // 1055
            headFs: 18.0,
            bodyFs: 22.5,
            charPx: 11.8,
            linePx: 31.0,
            cellPadX: 10,
        };
    }
    const eq = Math.floor(CONTENT_W / n);
    const arr = Array(n).fill(eq);
    arr[n - 1] = CONTENT_W - eq * (n - 1);
    return { colWidths: arr, headFs: 18.0, bodyFs: 22.5, charPx: 11.8, linePx: 31.0, cellPadX: 10 };
}

function measureCatalogTable(tblBlk) {
    const numCols = tblBlk.headers.length;
    const spec = getCatalogTableSpec(tblBlk.headers);
    const { colWidths, headFs, bodyFs, charPx, linePx, cellPadX } = spec;

    let maxHeadLines = 1;
    for (let ci = 0; ci < numCols; ci++) {
        const hCpl = Math.max(4, Math.floor((colWidths[ci] - cellPadX * 2) / (headFs * 0.72)));
        maxHeadLines = Math.max(maxHeadLines, estimateLines(tblBlk.headers[ci].toUpperCase(), hCpl));
    }
    const headH = Math.max(54, Math.ceil(maxHeadLines * (headFs * 1.36) + 24));

    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = cleanLatexText(cell || '').replace(/[*`]/g, '');
            const cpl = Math.max(4, Math.floor((colWidths[cIdx] - cellPadX * 2) / charPx));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(50, Math.ceil(maxLines * linePx + 20));
    });
    const totalH = headH + rowHeights.reduce((a, b) => a + b, 0);
    return { numCols, colWidths, headFs, bodyFs, cellPadX, headH, rowHeights, totalH };
}

function renderFullWidthCatalogTable(headingBlk, tblBlk, introParaBlk = null) {
    const m = measureCatalogTable(tblBlk);
    const cellStyles = makeTableStyles(m.bodyFs);
    const hLevel = headingBlk ? headingBlk.level : 0;
    const hTitle = headingBlk ? headingBlk.text : '';
    const banH = hLevel === 2 ? 76 : (hLevel === 3 ? 58 : (hLevel >= 4 ? 46 : 0));
    const banGap = banH > 0 ? 12 : 0;
    const introLines = introParaBlk ? estimateLines(cleanLatexText(introParaBlk.text), 116) : 0;
    const introH = introParaBlk ? Math.ceil(introLines * 45.0 + 16) : 0;
    const introGap = introParaBlk ? 10 : 0;

    let c = curCol();
    let startY;
    if (c.col === 1 && curY <= c.topY + 12) {
        startY = curY;
    } else if (c.col === 2) {
        startY = Math.max(pageCol1EndY[c.page] || c.topY, curY) + 24;
    } else {
        startNewPage();
        c = curCol();
        startY = curY;
    }

    const minRows = Math.min(tblBlk.rows.length, tblBlk.rows.length <= 7 ? tblBlk.rows.length : 8);
    const minNeededH = banH + banGap + introH + introGap + m.headH + m.rowHeights.slice(0, minRows).reduce((a, b) => a + b, 0) + 16;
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
                y += addH2Banner(c.sp, pageX, y, CONTENT_W, hTitle, `CatH2_${++frameSeq}`) + banGap;
            } else if (hLevel === 3) {
                y += addH3BlazeBanner(c.sp, pageX, y, CONTENT_W, hTitle, `CatH3_${++frameSeq}`) + banGap;
            } else {
                y += addH4BlazeTag(c.sp, pageX, y, hTitle, `CatH4_${++frameSeq}`, CONTENT_W) + banGap;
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
                addFrame(c.sp, cx + m.cellPadX, ry + 9, m.colWidths[ci] - m.cellPadX * 2, rh - 12, sbC, `CatTC_${++frameSeq}`);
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

// ============================================================================
// CALLOUT CARD RENDERER
// ============================================================================
function calcCalloutHeight(blk) {
    const paras = blk.paragraphs || [];
    let totalLines = 0;
    for (const pRuns of paras) {
        totalLines += estimateLines(cleanLatexText(pRuns.map(r => r.text).join('')), 50);
    }
    const textH = Math.ceil((blk.title ? 46 : 0) + totalLines * 43.0 + Math.max(0, paras.length - 1) * 14 + 20);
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
        sb.setGlyphAtts(mkG(fontHeroBold, 22.0, colCobalt, 0.025));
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
    curY += boxH + 18;
}

function renderParagraphBlock(blk) {
    const lineH = 46.8;
    const totalLines = estimateLines(cleanLatexText(blk.text), 54);
    const estH = Math.ceil(totalLines * lineH + 16);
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

    const rawLinesHere = Math.floor((remH - 6) / lineH);
    const linesHere = (totalLines >= 5) ? Math.min(rawLinesHere, totalLines - 2) : rawLinesHere;
    if (linesHere >= 3 && (totalLines - linesHere) >= 2) {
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
        const h2 = Math.ceil((remLines + 1) * lineH + 14);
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
        const cpl = Math.max(38, Math.floor(53 * ((COL_W - indentPx) / COL_W)));
        const totalLines = estimateLines(prefix + cleanLatexText(item.text), cpl);
        const estH = Math.ceil(totalLines * lineH + 16);
        const afterGap = (idx === blk.items.length - 1 ? 16 : 8);

        const nextItem = blk.items[idx + 1];
        if (!isSub && nextItem && (nextItem.indent || 0) > 0 && totalLines <= 3) {
            const subLines = Math.min(3, estimateLines('▪  ' + cleanLatexText(nextItem.text), 47));
            const subH = Math.ceil(subLines * lineH + 16);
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

        const rawLinesHere = Math.floor((remH - 6) / lineH);
        const linesHere = (totalLines >= 5) ? Math.min(rawLinesHere, totalLines - 2) : rawLinesHere;
        if (linesHere >= 3 && (totalLines - linesHere) >= 2) {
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
            const h2 = Math.ceil((remLines + 1) * lineH + 16);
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

function estimateListMinKeepH(listBlk) {
    if (!listBlk || !listBlk.items || !listBlk.items.length) return 150;
    const l0 = Math.min(3, estimateLines('◈  ' + cleanLatexText(listBlk.items[0].text), 53));
    let h = Math.ceil(l0 * 45.8 + 18);
    if (l0 <= 1 && listBlk.items.length >= 2) {
        const l1 = Math.min(2, estimateLines('◈  ' + cleanLatexText(listBlk.items[1].text), 53));
        h += Math.ceil(l1 * 45.8 + 12);
    }
    return h;
}

function isWideTable(tblBlk) {
    return tblBlk && tblBlk.type === 'table' && (tblBlk.headers.length >= 6 || tblBlk.rows.length >= 20);
}

function estimateBlockMinKeepH(blocks, startIdx) {
    const blk = blocks[startIdx];
    if (!blk) return 200;
    if (blk.type === 'table') return Math.min(measureOneColTable(blk).totalH + 24, 420);
    if (blk.type === 'callout') return Math.min(calcCalloutHeight(blk).boxH + 20, 420);
    if (blk.type === 'paragraph') {
        const lines = estimateLines(cleanLatexText(blk.text), 54);
        let h = Math.ceil(Math.min(lines, 6) * 46.8 + 20);
        const nextBlk = blocks[startIdx + 1];
        if ((lines <= 3 || blk.text.trim().endsWith(':')) && nextBlk) {
            if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                h = Math.ceil(lines * 46.8 + 20 + estimateListMinKeepH(nextBlk));
            } else if (nextBlk.type === 'table' && !isWideTable(nextBlk)) {
                h = Math.ceil(lines * 46.8 + 24 + Math.min(measureOneColTable(nextBlk).totalH, 360));
            } else if (nextBlk.type === 'paragraph') {
                h = Math.ceil(lines * 46.8 + 20 + Math.min(3, estimateLines(cleanLatexText(nextBlk.text), 54)) * 46.8 + 16);
            }
        }
        return Math.max(h, 210);
    }
    if (blk.type === 'list' && blk.items && blk.items.length) {
        return Math.max(estimateListMinKeepH(blk) + 12, 190);
    }
    if (blk.type === 'heading') {
        if (blk.level === 3) return measureH3Banner(blk.text).h + 16 + estimateBlockMinKeepH(blocks, startIdx + 1);
        if (blk.level === 4) return measureH4Tag(blk.text).h + 14 + estimateBlockMinKeepH(blocks, startIdx + 1);
        if (blk.level >= 5) return 56 + estimateBlockMinKeepH(blocks, startIdx + 1);
        return 260;
    }
    return 200;
}

// 8. Flow All 5 Sections Continuously in Smooth 2-Column Flow
for (let sIdx = 0; sIdx < AST.sections.length; sIdx++) {
    const sec = AST.sections[sIdx];
    const blocks = sec.blocks;
    for (let i = 0; i < blocks.length; i++) {
        const blk = blocks[i];
        const nextBlk = blocks[i + 1] || null;
        const nextNextBlk = blocks[i + 2] || null;

        if (blk.type === 'thematic_break') {
            if (nextBlk && nextBlk.type === 'heading' && nextBlk.level <= 3) {
                continue;
            }
            if (curY > curCol().topY + 40 && curY < curCol().botY - 160) {
                addRect(curCol().sp, curCol().x, curY + 4, COL_W, 2.0, colBorder);
                addRect(curCol().sp, curCol().x, curY + 3, 120, 4.0, colOrange);
                curY += 22;
            }
            continue;
        }

        if (blk.type === 'heading') {
            if (blk.level === 1 && sIdx === 0) continue;

            // Attach wide catalog tables (Adversary Voidcraft 10-col, Exotic Hardware 6x29) cleanly to their heading
            if (nextBlk && nextBlk.type === 'paragraph' && nextNextBlk && isWideTable(nextNextBlk)) {
                renderFullWidthCatalogTable(blk, nextNextBlk, nextBlk);
                i += 2;
                continue;
            }
            if (nextBlk && isWideTable(nextBlk)) {
                renderFullWidthCatalogTable(blk, nextBlk, null);
                i++;
                continue;
            }

            const nextMinH = estimateBlockMinKeepH(blocks, i + 1);
            if (blk.level <= 2) {
                const mh = measureH2Banner(blk.text).h;
                if (curY > curCol().topY + 20) curY += 18;
                ensureSpace(mh + 18 + Math.max(220, Math.min(nextMinH, 420)) + 20);
                const c = curCol();
                setSpread(c.sp);
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `H2_${++frameSeq}`) + 18;
                continue;
            }
            if (blk.level === 3) {
                const mh = measureH3Banner(blk.text).h;
                if (curY > curCol().topY + 20) curY += 14;
                const keepH = (nextBlk && nextBlk.type === 'paragraph' && nextNextBlk && nextNextBlk.type === 'table' && !isWideTable(nextNextBlk))
                    ? Math.min(nextMinH, 600)
                    : Math.min(nextMinH, 360);
                ensureSpace(mh + 16 + keepH + 14);
                const c = curCol();
                setSpread(c.sp);
                curY += addH3BlazeBanner(c.sp, c.x, curY, COL_W, blk.text, `H3_${++frameSeq}`) + 16;
                continue;
            }
            if (blk.level === 4) {
                const mh = measureH4Tag(blk.text).h;
                if (curY > curCol().topY + 20) curY += 12;
                ensureSpace(mh + 14 + Math.min(nextMinH, 300) + 12);
                const c = curCol();
                setSpread(c.sp);
                curY += addH4BlazeTag(c.sp, c.x, curY, blk.text, `H4_${++frameSeq}`) + 14;
                continue;
            }
            if (blk.level >= 5) {
                if (curY > curCol().topY + 20) curY += 10;
                ensureSpace(48 + 12 + Math.min(nextMinH, 240) + 12);
                const c = curCol();
                setSpread(c.sp);
                curY += addH5Subhead(c.sp, c.x, curY, COL_W, blk.text, `H5_${++frameSeq}`) + 12;
                continue;
            }
        }

        if (blk.type === 'table') {
            if (isWideTable(blk)) {
                renderFullWidthCatalogTable(null, blk, null);
            } else {
                renderOneColTable(blk);
            }
            continue;
        }

        if (blk.type === 'callout') {
            renderCalloutBlock(blk);
            continue;
        }

        if (blk.type === 'paragraph') {
            if (nextBlk) {
                const pLines = estimateLines(cleanLatexText(blk.text), 54);
                if (pLines <= 3 || blk.text.trim().endsWith(':')) {
                    const pH = Math.ceil(pLines * 46.8 + 20);
                    if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                        ensureSpace(pH + estimateListMinKeepH(nextBlk));
                    } else if (nextBlk.type === 'table' && !isWideTable(nextBlk)) {
                        ensureSpace(pH + Math.min(measureOneColTable(nextBlk).totalH, 360));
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

// Closing Winged Split Corsair Star ornament centered cleanly on the final page (or final column)
{
    const c = curCol();
    const maxUsedY = (c.col === 2) ? Math.max(pageCol1EndY[c.page] || c.topY, curY) : curY;
    const fullRemH = c.botY - maxUsedY;
    const colRemH = c.botY - curY;
    if (fullRemH >= 250) {
        setSpread(c.sp);
        const ox = c.pageX;
        const ow = CONTENT_W;
        const oy = maxUsedY + Math.round((fullRemH - 200) / 2);
        const lineW = Math.min(480, Math.round((ow - 260) / 2));
        const starH = 175;
        const starW = Math.round(starH * (bmStar.width / bmStar.height));
        const cxMid = ox + ow / 2;
        addRect(c.sp, cxMid - starW / 2 - 28 - lineW, oy + 98, lineW, 2.5, colBorder);
        addRect(c.sp, cxMid + starW / 2 + 28, oy + 98, lineW, 2.5, colBorder);
        const stNode = addImage(c.sp, Math.round(cxMid - starW / 2), oy + 10, starW, starH, bmStar);
        applyDropShadow(stNode, colHull, 0.22, 16.0, 6.0, -0.85);
    } else if (colRemH >= 250) {
        setSpread(c.sp);
        const ox = c.x;
        const ow = COL_W;
        const oy = curY + Math.round((colRemH - 180) / 2);
        const starH = 155;
        const starW = Math.round(starH * (bmStar.width / bmStar.height));
        const lineW = Math.min(280, Math.round((ow - starW - 56) / 2));
        const cxMid = ox + ow / 2;
        addRect(c.sp, cxMid - starW / 2 - 24 - lineW, oy + 86, lineW, 2.5, colBorder);
        addRect(c.sp, cxMid + starW / 2 + 24, oy + 86, lineW, 2.5, colBorder);
        const stNode = addImage(c.sp, Math.round(cxMid - starW / 2), oy + 8, starW, starH, bmStar);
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

    def wait_for(req_id, timeout=600):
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
    res = wait_for(3, timeout=600)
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
    spread_count = int(m_sp.group(1)) if m_sp else 20
    used_pages = int(m_used.group(1)) if m_used else PAGE_COUNT_DEFAULT
    overflows = int(m_ov.group(1)) if m_ov else -1

    m_saved = re.search(r"SAVED=(.+)", output)
    desktop_afpub = Path(m_saved.group(1).strip()) if m_saved else (DESKTOP / "11_GM_Threats_and_Rewards.afpub")
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    dest_afpub = CHAPTERS_DIR / "11_GM_Threats_and_Rewards.afpub"
    if render_previews and desktop_afpub.exists():
        shutil.copy2(desktop_afpub, dest_afpub)
        print(f"[OK] Copied {desktop_afpub} -> {dest_afpub}")

    if render_previews and doc_uuid:
        PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
        for old_p in PREVIEWS_DIR.glob("ch11_spread_*.jpg"):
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
                    out_jpg = PREVIEWS_DIR / f"ch11_spread_{sp_idx}.jpg"
                    out_jpg.write_bytes(base64.b64decode(item["data"]))
                    print(f"[OK] Rendered spread {sp_idx} -> {out_jpg}")
                    break

    return {"used_pages": used_pages, "overflows": overflows, "output": output}


PAGE_COUNT_DEFAULT = 28


def build_js(page_count: int, save_name: str) -> str:
    return (
        JS_TEMPLATE
        .replace("__START_FOLIO__", "209")
        .replace("__PAGE_COUNT__", str(page_count))
        .replace("__SAVE_NAME__", save_name)
    )


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage-only", action="store_true", help="Stage assets and write JS script without running Affinity MCP.")
    ap.add_argument("--pages", type=int, default=PAGE_COUNT_DEFAULT, help="Page count for Chapter 11 (starts at folio 209).")
    ap.add_argument("--no-previews", action="store_true", help="Run layout pass without rendering spread previews.")
    args = ap.parse_args()

    stage_assets()
    save_name = f"11_GM_Threats_and_Rewards_{int(time.time() * 1000)}.afpub"
    js_code = build_js(args.pages, save_name)
    JS_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    JS_OUT_PATH.write_text(js_code, encoding="utf-8")
    shutil.copy2(JS_OUT_PATH, DESKTOP_ASSETS / "build_chapter_11_specimen_l.js")
    print(f"[OK] Staged assets and wrote {JS_OUT_PATH} ({len(js_code)} bytes, pages={args.pages}, save={save_name})")
    if args.stage_only:
        return

    run_affinity_mcp(js_code, render_previews=(not args.no_previews))


if __name__ == "__main__":
    main()
