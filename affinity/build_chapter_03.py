#!/usr/bin/env python3
"""
Builds `affinity/chapters/03_Classes.afpub` in the locked-in Specimen L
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
JS_OUT_PATH = REPO_ROOT / "affinity" / "designs" / "scripts" / "build_chapter_03_specimen_l.js"
CHAPTERS_DIR = REPO_ROOT / "affinity" / "chapters"
PREVIEWS_DIR = REPO_ROOT / "affinity" / "previews"


def stage_assets() -> dict:
    DESKTOP_ASSETS.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [sys.executable, str(REPO_ROOT / "affinity" / "pipeline" / "md_to_ast.py"), "--chapter", "03_classes"],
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
    ch03 = hw_dir / "chapters" / "chapter_03.png"
    if ch03.exists():
        shutil.copy2(ch03, ch_dest / "chapter_03.png")

    icon_src = REPO_ROOT / "assets" / "images" / "icons" / "mechanical" / "png"
    icon_dest = DESKTOP_ASSETS / "icons"
    icon_dest.mkdir(parents=True, exist_ok=True)
    if icon_src.exists():
        for p in icon_src.glob("*.png"):
            shutil.copy2(p, icon_dest / p.name)

    for cls_key in ["conduit", "hazard", "pilot"]:
        art_p = REPO_ROOT / "assets" / "images" / "classes" / f"class_{cls_key}_cutout.png"
        if art_p.exists():
            shutil.copy2(art_p, DESKTOP_ASSETS / f"class_{cls_key}_cutout.png")
        ct_p = REPO_ROOT / "assets" / "images" / "classes" / f"class_{cls_key}_contour.json"
        if ct_p.exists():
            shutil.copy2(ct_p, DESKTOP_ASSETS / f"class_{cls_key}_contour.json")

    ast_path = DESKTOP_ASSETS / "ast" / "03_classes.json"
    return json.loads(ast_path.read_text(encoding="utf-8"))


JS_TEMPLATE = r"""// ============================================================================
// CORSAIR CORE RULEBOOK — CHAPTER 03: CLASSES & THE MANTLE SYSTEM (SPECIMEN L)
// Auto-generated from compiled AST (`03_classes.json`) — 100% Verbatim
// ============================================================================

const { Application } = require('/application.js');
const { Document, NewDocumentOptions, RasterFormat, ColourSpaceType } = require('/document.js');
const { FontFamily } = require('/fonts.js');
const { GlyphAtts } = require('/glyphatts.js');
const { ParagraphAtts, ParagraphAlignXType } = require('/paragraphatts.js');
const { StoryBuilder } = require('/storybuilder.js');
const { Bitmap } = require('/rasterobject.js');
const { Rectangle, Transform, CurveBuilder, PolyCurve } = require('/geometry.js');
const { Shape, ShapeType, ShapeCornerType } = require('/shapes.js');
const { ShapeNodeDefinition, FrameTextNodeDefinition, PolyCurveTextNodeDefinition, ImageNodeDefinition } = require('/nodes.js');
const { RGBA8, Gradient, ColourStop } = require('/colours.js');
const { FillDescriptor, GradientFill, GradientFillType, BlendMode } = require('/fills.js');
const { OuterShadowLayerEffect } = require('/layereffects.js');
const { Selection } = require('/selections.js');
const { DocumentCommand } = require('/commands.js');
const { LTRB } = require('/documentproperties.js');
const { File } = require('/fs.js');

const AST = JSON.parse(File.readAll(Application.userDesktopPath + '/corsair_generated_assets/ast/03_classes.json').toString());
const START_FOLIO = __START_FOLIO__;
const PAGE_COUNT = __PAGE_COUNT__;

// Note: Do not call d.close() on previously open documents, as Affinity's GUI can block on a close/save prompt.

// 1. Load Specimen L Assets
const assetsDir    = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere   = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar       = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapter03    = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_03.png');
const bmBannerHull   = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');
let bmClassConduit   = null;
let conduitContour   = null;
let bmClassHazard    = null;
let hazardContour    = null;
let bmClassPilot     = null;
let pilotContour     = null;
try { bmClassConduit = Bitmap.loadFromFile(assetsDir + '/class_conduit_cutout.png'); } catch (e) {}
try { conduitContour = JSON.parse(File.readAll(assetsDir + '/class_conduit_contour.json').toString()); } catch (e) {}
try { bmClassHazard  = Bitmap.loadFromFile(assetsDir + '/class_hazard_cutout.png'); } catch (e) {}
try { hazardContour  = JSON.parse(File.readAll(assetsDir + '/class_hazard_contour.json').toString()); } catch (e) {}
try { bmClassPilot   = Bitmap.loadFromFile(assetsDir + '/class_pilot_cutout.png'); } catch (e) {}
try { pilotContour   = JSON.parse(File.readAll(assetsDir + '/class_pilot_contour.json').toString()); } catch (e) {}

// Load Mechanical & Class Chassis Icons
const ICONS = {};
for (const k of [
    'hit', 'upgrade', 'downgrade', 'gambit', 'ap', 'chain', 'blocker', 'crit', 'push',
    'light_wound', 'aggravated_wound', 'light_stress', 'aggravated_stress',
    'conduit_charge', 'hazard_pressure', 'pilot_battery', 'vanguard_boost', 'weaver_reserve'
]) {
    ICONS[k] = Bitmap.loadFromFile(assetsDir + '/icons/' + k + '.png');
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
const colOrangeTint = RGBA8(254, 239, 228, 238);
const colHull       = RGBA8(11, 25, 46);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colSlate      = RGBA8(84, 102, 128);
const colBorder     = RGBA8(178, 198, 222);

// 4. Create Facing-Pages A4 Document (Starts on Recto Folio 37)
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

// Track current class context for banner & mod card iconography
let activeClassIcon = null;

function getHeadingIcons(title) {
    const t = title.replace(/`/g, '').trim().toUpperCase();
    if (t.includes('FIVE BESPOKE CHASSIS')) return ['conduit_charge', 'hazard_pressure', 'pilot_battery', 'vanguard_boost', 'weaver_reserve'];
    if (t === 'CLASS: THE CONDUIT') return ['conduit_charge'];
    if (t === 'CLASS: THE HAZARD') return ['hazard_pressure'];
    if (t === 'CLASS: THE PILOT') return ['pilot_battery'];
    if (t === 'CLASS: THE VANGUARD') return ['vanguard_boost'];
    if (t === 'CLASS: THE WEAVER') return ['weaver_reserve'];
    if (t.includes('CHARGE ENGINE')) return ['conduit_charge'];
    if (t.includes('CATALYST CHAMBER') || t.includes('PRESSURE ENGINE')) return ['hazard_pressure'];
    if (t.includes('RUPTURE RESOLUTION')) return ['light_wound', 'hazard_pressure'];
    if (t.includes('BATTERY POWER CELLS')) return ['pilot_battery'];
    if (t.includes('BOOSTS & FORM MOMENTUM')) return ['vanguard_boost'];
    if (t.includes('NANITE RESERVOIR')) return ['weaver_reserve'];
    if (t === 'EFFECT SYNERGIES') return ['crit', 'blocker', 'chain'];
    if (t === 'CLASS MODS' && activeClassIcon) return [activeClassIcon];
    if (t === 'PROGRESSION' && activeClassIcon) return [activeClassIcon];
    return [];
}

function getMechanicIconsForText(text) {
    const t = text.replace(/\*/g, '').trim();
    if (/^The Conduit\s*:/i.test(t)) return ['conduit_charge'];
    if (/^The Hazard\s*:/i.test(t)) return ['hazard_pressure'];
    if (/^The Pilot\s*:/i.test(t)) return ['pilot_battery'];
    if (/^The Vanguard\s*:/i.test(t)) return ['vanguard_boost'];
    if (/^The Weaver\s*:/i.test(t)) return ['weaver_reserve'];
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
    const title = rawTitle.replace(/`/g, '').toUpperCase();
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

function addH3BlazeBanner(sp, x, y, w, rawTitle, label, h = 56, baseFontSize = 25.5) {
    const title = rawTitle.replace(/`/g, '').toUpperCase();
    const icons = getHeadingIcons(rawTitle);
    const ruleH = 3.5;
    const bar = addRect(sp, x, y, w, h, makeLinearGrad(x, y, w, h, colOrange, colOrangeDeep));
    applyDropShadow(bar, colHull, 0.14, 12.0, 6.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colHull);
    const iconReserve = drawBannerIcons(sp, x + w, y, h - ruleH, icons, true);
    let fontSize = baseFontSize;
    const availW = w - 36 - iconReserve;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) fontSize = Math.max(17.5, Math.floor(baseFontSize * (availW / estW)));
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 18, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

function addH4BlazeTag(sp, x, y, rawTitle, label, h = 46, baseFontSize = 22.0) {
    const title = rawTitle.replace(/`/g, '').toUpperCase();
    const icons = getHeadingIcons(rawTitle);
    const ruleH = 2.5;
    let fontSize = baseFontSize;
    const iconExtra = icons.length ? (icons.length * 36 + 26) : 0;
    let estW = Math.ceil(title.length * fontSize * 0.80 + 52 + iconExtra);
    const tagW = Math.min(COL_W, Math.max(480, estW));
    const grad = makeLinearGrad(x, y, tagW, h, colOrangeDeep, colOrange);
    const tag = addChamferRect(sp, x, y, tagW, h, grad, 11);
    applyDropShadow(tag, colHull, 0.12, 8.0, 4.0, -0.85);
    addRect(sp, x, y + h - ruleH, tagW, ruleH, colHull);
    const iconReserve = drawBannerIcons(sp, x + tagW - 8, y, h - ruleH, icons, true);
    const availW = tagW - 32 - iconReserve;
    if (title.length * fontSize * 0.80 > availW) {
        fontSize = Math.max(16.5, Math.floor(baseFontSize * (availW / (title.length * fontSize * 0.80))));
    }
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

const ONE_COL_TABLE_STYLES = {
    regular:    mkG(fontBody, 25.5, colBodyInk),
    bold:       mkG(fontBodyBold, 25.5, colHull),
    italic:     mkG(fontBodyItal, 26.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 25.5, colCobalt),
    mono:       mkG(fontMonoBold, 23.5, colOrangeDeep),
};

const BODY_STYLES = {
    regular:    mkG(fontBody, 33.5, colBodyInk),
    bold:       mkG(fontBodyBold, 33.5, colHull),
    italic:     mkG(fontBodyItal, 34.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 33.5, colCobalt),
    mono:       mkG(fontMonoBold, 29.5, colOrangeDeep),
};

const MOD_BODY_STYLES = {
    regular:    mkG(fontBody, 30.5, colBodyInk),
    bold:       mkG(fontBodyBold, 30.5, colHull),
    italic:     mkG(fontBodyItal, 31.5, colSlate),
    boldItalic: mkG(fontBodyBold, 30.5, colCobalt),
    mono:       mkG(fontMonoBold, 27.5, colOrangeDeep),
};

const FOOTNOTE_STYLES = {
    regular:    mkG(fontBodyItal, 27.5, colSlate),
    bold:       mkG(fontBodyBold, 26.5, colHull),
    italic:     mkG(fontBodyItal, 27.5, colSlate),
    boldItalic: mkG(fontBodyBold, 26.5, colCobalt),
    mono:       mkG(fontMonoBold, 24.5, colOrangeDeep),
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
        addFrame(sp, contentX + CONTENT_W - 1250, 82, 1250, 36, sb, `P${folioNum}_Head`);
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
        addFrame(sp, contentX + fStarW + 16, 3350, 1200, 36, sbT, `P${folioNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(folioNum).padStart(2, '0'));
        addFrame(sp, contentX + CONTENT_W - 140, 3346, 140, 44, sbNum, `P${folioNum}_Folio`);
    }
}

// 6. Build Ordered Columns Across All Pages
const CHAPTER_HEAD_TITLE = 'Chapter 3: Classes & The MANTLE System';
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
        COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 1, x: cx, topY: 418, botY: COL_BOT_Y });
        COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 2, x: cx + COL_W + COL_GAP, topY: 418, botY: COL_BOT_Y });
    } else {
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, 0, true, folio, CHAPTER_HEAD_TITLE);
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 1, x: M_OUTER, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 2, x: M_OUTER + COL_W + COL_GAP, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
        if (pNum < PAGE_COUNT) {
            pNum++;
            const folio = START_FOLIO + pNum - 1;
            decoratePageChrome(sp, PW, false, folio, CHAPTER_HEAD_TITLE);
            const rx = PW + M_GUTTER;
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 1, x: rx, topY: COL_TOP_Y, botY: COL_BOT_Y });
            COLUMNS.push({ sp, page: folio, pageIdx: pNum, col: 2, x: rx + COL_W + COL_GAP, topY: COL_TOP_Y, botY: COL_BOT_Y });
        }
    }
}

// --- PAGE 1 HERO H1 CHAPTER 03 OPENER BANNER ---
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
    const numW = Math.round(numH * (bmChapter03.width / bmChapter03.height));
    const numX = bx + 102 + starW;
    const numNode = addImage(sp, numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapter03);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(sp, numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 58, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('CLASSES & THE MANTLE SYSTEM');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 25, colSkyBright, 0.06));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('CHASSIS ARCHITECTURES, ABILITIES, MODS & PROGRESSION');
    addFrame(sp, numX + numW + 58, banY + 68, CONTENT_W - (numX + numW + 58 - bx) - 80, 134, sb, 'Ch03_H1_Title');
}

// 7. Column Flow State Machine with Widow/Orphan & Lead-In Keep Rules
let colIdx = 0;
let curY = COLUMNS[0].topY;
let frameSeq = 0;
let overflowColsWarned = false;

function curCol() { return COLUMNS[colIdx]; }

function nextCol() {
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
    // Already at top of column 1 on an unused page
    if (c.col === 1 && curY <= c.topY + 4) return;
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

function renderClassDoubleColOpener(classTitle, descTitle, descParas, artBitmap, contourData, artSide = 'right') {
    startNewPage();
    const c = curCol();
    setSpread(c.sp);
    const pageX = c.x; // Always Col 1 on a fresh page

    // 1. Full Double-Column Class H2 Banner (`CONTENT_W = 2130 px`)
    const banH = addH2Banner(c.sp, pageX, curY, CONTENT_W, classTitle, `ClsH2_${++frameSeq}`, 86, 40);
    curY += banH + 18;

    // 2A. Cutout Character Illustration + Organic Contour Text-Wrap (Left or Right side!)
    if (artBitmap && contourData && descParas && descParas.length > 0) {
        const artTopY = curY - 4;
        const imgH = 1360;
        const imgW = Math.round(imgH * (artBitmap.width / artBitmap.height));
        const isLeft = (artSide === 'left');
        const imgX = isLeft ? (pageX - 34) : (pageX + CONTENT_W - imgW + 34);

        // Place transparent class cutout (no background box!)
        addImage(c.sp, imgX, artTopY, imgW, imgH, artBitmap);

        const headH = 42;
        const textTopY = curY + 6 + headH + 18;
        const textBotY = artTopY + imgH + 36;
        const wrapPad = 30;
        const bands = contourData.bands;

        if (!isLeft) {
            // Art on RIGHT -> DESCRIPTION & text on LEFT wrapping along character's LEFT edge
            const headW = Math.min(1260, Math.round(imgX + contourData.bands[0].left * imgW - pageX - 36));
            addRect(c.sp, pageX, curY + 6, headW, headH, colIceTint, colBorder, 1.0);
            addRect(c.sp, pageX, curY + 6, 8, headH, colCobalt);
            addRect(c.sp, pageX + 8, curY + 6 + headH - 2.5, headW - 8, 2.5, colOrange);
            const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbH.setGlyphAtts(mkG(fontHeroBold, 22.0, colHull, 0.03));
            sbH.setParagraphAtts(mkP(0, 0, 1.05));
            sbH.addText((descTitle || 'DESCRIPTION').toUpperCase());
            addFrame(c.sp, pageX + 24, goldmanCenterY(curY + 6, headH - 2, 22.0), headW - 40, 34, sbH, `ClsDescH_${++frameSeq}`);

            const rightEdgePts = [];
            for (let bi = 0; bi < bands.length; bi++) {
                const b = bands[bi];
                const by0 = artTopY + b.y0 * imgH;
                const by1 = artTopY + b.y1 * imgH;
                if (by1 <= textTopY) continue;
                let minL = b.left;
                if (bi > 0) minL = Math.min(minL, bands[bi - 1].left);
                if (bi < bands.length - 1) minL = Math.min(minL, bands[bi + 1].left);
                const rx = Math.max(pageX + 900, Math.min(pageX + CONTENT_W, Math.round(imgX + minL * imgW - wrapPad)));
                const cy = Math.max(textTopY, Math.min(textBotY, Math.round((by0 + by1) / 2)));
                rightEdgePts.push({ x: rx, y: cy });
            }

            const cb = new CurveBuilder();
            cb.beginXY(pageX, textTopY);
            const firstRx = rightEdgePts.length ? rightEdgePts[0].x : (pageX + 1200);
            cb.lineToXY(firstRx, textTopY);
            for (const pt of rightEdgePts) cb.lineToXY(pt.x, pt.y);
            const lastRx = rightEdgePts.length ? rightEdgePts[rightEdgePts.length - 1].x : (pageX + 1200);
            cb.lineToXY(lastRx, textBotY);
            cb.lineToXY(pageX, textBotY);
            cb.close();
            const polyCurve = PolyCurve.create();
            polyCurve.addCurve(cb.createCurve());

            const sbB = StoryBuilder.create(); sbB.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            descParas.forEach((p, idx) => {
                if (idx > 0) sbB.addParagraphBreak();
                sbB.setParagraphAtts(mkP(0, idx < descParas.length - 1 ? 18 : 0, 1.38));
                appendRuns(sbB, p.runs, BODY_STYLES);
            });
            doc.addNode(PolyCurveTextNodeDefinition.createFromStoryBuilder(polyCurve, sbB), c.sp);
            trackedFrames.push({ label: `ClsDescWrap_${++frameSeq}`, node: c.sp.lastChild });
        } else {
            // Art on LEFT -> DESCRIPTION & text on RIGHT wrapping along character's RIGHT edge
            const rightBound = pageX + CONTENT_W;
            const headStartX = Math.max(pageX + 860, Math.round(imgX + contourData.bands[0].right * imgW + 36));
            const headW = Math.max(600, rightBound - headStartX);
            addRect(c.sp, headStartX, curY + 6, headW, headH, colIceTint, colBorder, 1.0);
            addRect(c.sp, headStartX, curY + 6, 8, headH, colCobalt);
            addRect(c.sp, headStartX + 8, curY + 6 + headH - 2.5, headW - 8, 2.5, colOrange);
            const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbH.setGlyphAtts(mkG(fontHeroBold, 22.0, colHull, 0.03));
            sbH.setParagraphAtts(mkP(0, 0, 1.05));
            sbH.addText((descTitle || 'DESCRIPTION').toUpperCase());
            addFrame(c.sp, headStartX + 24, goldmanCenterY(curY + 6, headH - 2, 22.0), headW - 40, 34, sbH, `ClsDescH_${++frameSeq}`);

            const leftEdgePts = [];
            for (let bi = 0; bi < bands.length; bi++) {
                const b = bands[bi];
                const by0 = artTopY + b.y0 * imgH;
                const by1 = artTopY + b.y1 * imgH;
                if (by1 <= textTopY) continue;
                let maxR = b.right;
                if (bi > 0) maxR = Math.max(maxR, bands[bi - 1].right);
                if (bi < bands.length - 1) maxR = Math.max(maxR, bands[bi + 1].right);
                const lx = Math.min(rightBound - 880, Math.max(pageX, Math.round(imgX + maxR * imgW + wrapPad)));
                const cy = Math.max(textTopY, Math.min(textBotY, Math.round((by0 + by1) / 2)));
                leftEdgePts.push({ x: lx, y: cy });
            }

            const cb = new CurveBuilder();
            const firstLx = leftEdgePts.length ? leftEdgePts[0].x : (rightBound - 1150);
            cb.beginXY(firstLx, textTopY);
            cb.lineToXY(rightBound, textTopY);
            cb.lineToXY(rightBound, textBotY);
            const lastLx = leftEdgePts.length ? leftEdgePts[leftEdgePts.length - 1].x : (rightBound - 1150);
            cb.lineToXY(lastLx, textBotY);
            for (let pi = leftEdgePts.length - 1; pi >= 0; pi--) {
                cb.lineToXY(leftEdgePts[pi].x, leftEdgePts[pi].y);
            }
            cb.close();
            const polyCurve = PolyCurve.create();
            polyCurve.addCurve(cb.createCurve());

            const sbB = StoryBuilder.create(); sbB.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            descParas.forEach((p, idx) => {
                if (idx > 0) sbB.addParagraphBreak();
                sbB.setParagraphAtts(mkP(0, idx < descParas.length - 1 ? 18 : 0, 1.38));
                appendRuns(sbB, p.runs, BODY_STYLES);
            });
            doc.addNode(PolyCurveTextNodeDefinition.createFromStoryBuilder(polyCurve, sbB), c.sp);
            trackedFrames.push({ label: `ClsDescWrap_${++frameSeq}`, node: c.sp.lastChild });
        }

        curY = Math.max(textBotY, artTopY + imgH) + 18;
        // Subtle horizontal rule separating the wrapped opener from the 2-column rules below
        addRect(c.sp, pageX, curY - 6, CONTENT_W, 2.0, colBorder);
        addRect(c.sp, isLeft ? (pageX + CONTENT_W - 220) : pageX, curY - 7, 220, 4.0, colOrange);
        curY += 16;
    } else if (descParas && descParas.length > 0) {
        // 2B. Full Double-Column Class Description Deck (`CONTENT_W = 2130 px`)
        const deckTextW = CONTENT_W - 76;
        const cplWide = 104;
        const lineH = 46.5;
        let bodyH = 0;
        descParas.forEach((p, idx) => {
            const lines = estimateLines(p.text, cplWide);
            bodyH += Math.ceil(lines * lineH) + (idx < descParas.length - 1 ? 16 : 6);
        });
        const headH = 44;
        const padTop = 16;
        const padBot = 18;
        const boxH = headH + padTop + bodyH + padBot;

        const deck = addRect(c.sp, pageX, curY, CONTENT_W, boxH, colCardGlass, colBorder, 1.5);
        applyDropShadow(deck, colHull, 0.12, 16.0, 6.0, -0.85);
        addRect(c.sp, pageX, curY, CONTENT_W, headH, colIceTint, colBorder, 1.0);
        addRect(c.sp, pageX, curY, 10, boxH, colCobalt);
        addRect(c.sp, pageX + 10, curY + headH - 2.0, CONTENT_W - 10, 2.5, colOrange);

        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontHeroBold, 22.0, colHull, 0.03));
        sbH.setParagraphAtts(mkP(0, 0, 1.05));
        sbH.addText((descTitle || 'DESCRIPTION').toUpperCase());
        addFrame(c.sp, pageX + 28, goldmanCenterY(curY, headH - 2, 22.0), 600, 34, sbH, `ClsDescH_${++frameSeq}`);

        const sbB = StoryBuilder.create(); sbB.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        descParas.forEach((p, idx) => {
            if (idx > 0) sbB.addParagraphBreak();
            sbB.setParagraphAtts(mkP(0, idx < descParas.length - 1 ? 16 : 0, 1.38));
            appendRuns(sbB, p.runs, BODY_STYLES);
        });
        addFrame(c.sp, pageX + 36, curY + headH + padTop, deckTextW, bodyH + 16, sbB, `ClsDescB_${++frameSeq}`);

        curY += boxH + 24;
    }

    // Lock both Col 1 and Col 2 of this Class opener page to start cleanly below the full-width opener
    COLUMNS[colIdx].topY = curY;
    if (colIdx + 1 < COLUMNS.length && COLUMNS[colIdx + 1].page === c.page) {
        COLUMNS[colIdx + 1].topY = curY;
    }
}

function ensureSpace(neededH) {
    if (curY + neededH > curCol().botY && curY > curCol().topY + 10) {
        nextCol();
    }
}

function estimateLines(text, charsPerLine = 50) {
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

function renderParagraphBlock(blk, customStyles = null, customLineH = 46.8, customCpl = 50) {
    const styles = customStyles || BODY_STYLES;
    const lineH = customLineH;
    const totalLines = estimateLines(blk.text, customCpl);
    const estH = Math.ceil(totalLines * lineH + 16);
    const remH = curCol().botY - curY;

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setParagraphAtts(mkP(0, 0, 1.38));
    appendRuns(sb, blk.runs, styles);

    if (estH <= remH) {
        const c = curCol();
        setSpread(c.sp);
        addFrame(c.sp, c.x, curY, COL_W, estH, sb, `Para_${++frameSeq}`);
        curY += estH + 12;
        return;
    }

    const linesHere = Math.floor((remH - 6) / lineH);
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
        const h2 = Math.ceil((remLines + 1) * lineH + 16);
        const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const node2 = addFrame(c2.sp, c2.x, curY, COL_W, Math.min(c2.botY - curY, h2), sb2, `ParaCont_${++frameSeq}`);
        doc.executeCommand(DocumentCommand.createLinkTextFrame(node1, node2));
        curY += h2 + 12;
        return;
    }

    nextCol();
    const c = curCol();
    setSpread(c.sp);
    addFrame(c.sp, c.x, curY, COL_W, Math.min(c.botY - curY, estH), sb, `Para_${++frameSeq}`);
    curY += estH + 12;
}

function renderListBlock(blk) {
    const lineH = 45.8;
    let topNum = 0;
    blk.items.forEach((item, idx) => {
        const ind = item.indent || 0;
        const isSub1 = (ind === 1);
        const isSub2 = (ind >= 2);
        const mechIcons = (!blk.ordered && ind === 0) ? getMechanicIconsForText(item.text) : [];
        const hasMechIcon = mechIcons.length > 0 && ICONS[mechIcons[0]];
        const indentPx = isSub2 ? 78 : (isSub1 ? 40 : (hasMechIcon ? 48 : 0));
        if (blk.ordered && ind === 0) topNum++;
        const prefix = (blk.ordered && ind === 0)
            ? `${String(topNum).padStart(2, '0')}. `
            : (isSub2 ? '◦  ' : (isSub1 ? '▪  ' : (hasMechIcon ? '' : '◈  ')));
        const cpl = Math.max(36, Math.floor(52 * ((COL_W - indentPx) / COL_W)));
        const totalLines = estimateLines(prefix + item.text, cpl);
        const estH = Math.ceil(totalLines * lineH + 10);
        const afterGap = (idx === blk.items.length - 1 ? 14 : 4);

        // Keep short parent bullet attached to its first nested sub-bullet
        const nextItem = blk.items[idx + 1];
        if (nextItem && (nextItem.indent || 0) > ind && totalLines <= 3) {
            const subLines = Math.min(3, estimateLines('▪  ' + nextItem.text, Math.max(35, cpl - 4)));
            const subH = Math.ceil(subLines * lineH + 14);
            if (curY + estH + afterGap + subH > curCol().botY && curY > curCol().topY + 20) {
                nextCol();
            }
        }

        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setParagraphAtts(mkP(0, 0, 1.35));
        if (blk.ordered && ind === 0) {
            sb.setGlyphAtts(mkG(fontMonoBold, 29, colCobalt));
            sb.addText(prefix);
        } else if (isSub2) {
            sb.setGlyphAtts(mkG(fontBodyBold, 27, colOrangeDeep));
            sb.addText(prefix);
        } else if (isSub1) {
            sb.setGlyphAtts(mkG(fontBodyBold, 28, colCobalt));
            sb.addText(prefix);
        } else if (!hasMechIcon) {
            sb.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sb.addText(prefix);
        }
        appendRuns(sb, item.runs, BODY_STYLES);

        const remH = curCol().botY - curY;
        if (estH <= remH) {
            const c = curCol();
            setSpread(c.sp);
            if (hasMechIcon) addImage(c.sp, c.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
            addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, estH, sb, `List_${++frameSeq}`);
            curY += estH + afterGap;
            return;
        }

        const linesHere = Math.floor((remH - 6) / lineH);
        if (linesHere >= 3 && (totalLines - linesHere) >= 2) {
            const c1 = curCol();
            setSpread(c1.sp);
            if (hasMechIcon) addImage(c1.sp, c1.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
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
        if (hasMechIcon) addImage(c.sp, c.x + 2, curY + 4, 36, 36, ICONS[mechIcons[0]]);
        addFrame(c.sp, c.x + indentPx, curY, COL_W - indentPx, Math.min(c.botY - curY, estH), sb, `List_${++frameSeq}`);
        curY += estH + afterGap;
    });
}

// Specimen L Ability Sub-Header Bar (`Amped Shot [Rider]`, `Blast Burst [Action]`, etc.)
function parseAbilityHeader(blk, nextBlk) {
    if (!blk || blk.type !== 'paragraph' || !nextBlk || nextBlk.type !== 'list') return null;
    const m = blk.text.trim().match(/^(.+?)\s*(\[(?:Action|Rider|Reaction|Free Action|Passive|Rider \/ Action)\])$/);
    if (!m) return null;
    return { name: m[1].trim(), tag: m[2].trim() };
}

function estimateAbilityMinKeepH(listBlk) {
    if (!listBlk || !listBlk.items || !listBlk.items.length) return 180;
    let h = 0;
    const maxItems = Math.min(listBlk.items.length, 3);
    for (let k = 0; k < maxItems; k++) {
        const it = listBlk.items[k];
        const lines = Math.min(3, estimateLines('◈  ' + it.text, 48));
        h += Math.ceil(lines * 45.8 + 12) + 6;
        if (h >= 190) break;
    }
    return Math.max(h, 160);
}

function renderAbilityHeaderBar(name, tag, nextListBlk) {
    const barH = 44;
    const minKeepH = barH + 12 + estimateAbilityMinKeepH(nextListBlk);
    if (curY > curCol().topY + 14) curY += 10;
    ensureSpace(minKeepH);

    const c = curCol();
    setSpread(c.sp);

    const isOrangeTag = /rider|reaction|free action/i.test(tag);
    const accentCol = isOrangeTag ? colOrange : colCobalt;
    const pillGrad1 = isOrangeTag ? colOrange : colHull;
    const pillGrad2 = isOrangeTag ? colOrangeDeep : colCobalt;

    addRect(c.sp, c.x, curY, COL_W, barH, colIceTint, colBorder, 1.2);
    addRect(c.sp, c.x, curY, 8, barH, accentCol);
    addRect(c.sp, c.x + 8, curY + barH - 2.0, COL_W - 8, 2.0, accentCol);

    const tagUp = tag.toUpperCase();
    const pillW = Math.max(150, Math.min(280, Math.ceil(tagUp.length * 13.8 + 28)));
    const pillH = 28;
    const pillX = c.x + COL_W - pillW - 10;
    const pillY = curY + Math.round((barH - pillH) / 2);
    addChamferRect(c.sp, pillX, pillY, pillW, pillH, makeLinearGrad(pillX, pillY, pillW, pillH, pillGrad1, pillGrad2), 7);

    const sbTag = StoryBuilder.create(); sbTag.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbTag.setGlyphAtts(mkG(fontDisplayBold, 17.5, colWhite, 0.04));
    sbTag.setParagraphAtts(mkP(0, 0, 1.05, ParagraphAlignXType.Centre));
    sbTag.addText(tagUp);
    addFrame(c.sp, pillX + 6, pillY + 4, pillW - 12, 24, sbTag, `AbTag_${++frameSeq}`);

    const nameUp = name.toUpperCase();
    let nameFs = 21.5;
    const availW = COL_W - pillW - 44;
    if (nameUp.length * nameFs * 0.78 > availW) {
        nameFs = Math.max(16.0, Math.floor(nameFs * (availW / (nameUp.length * nameFs * 0.78))));
    }
    const sbName = StoryBuilder.create(); sbName.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbName.setGlyphAtts(mkG(fontHeroBold, nameFs, colHull, 0.02));
    sbName.setParagraphAtts(mkP(0, 0, 1.05));
    sbName.addText(nameUp);
    addFrame(c.sp, c.x + 22, goldmanCenterY(curY, barH - 2, nameFs), availW, 34, sbName, `AbName_${++frameSeq}`);

    curY += barH + 10;
}

// Specimen L Class Mod Card (handles all 3 markdown variants across the 5 classes, 100% verbatim)
function detectClassModTuple(blocks, idx, inClassMods) {
    if (!inClassMods) return null;
    const b0 = blocks[idx];
    if (!b0 || b0.type !== 'heading' || b0.level !== 4) return null;
    const b1 = blocks[idx + 1];
    const b2 = blocks[idx + 2];
    if (!b1) return null;

    // Pattern A (Conduit & Hazard): H4 + italic flavor paragraph + 1-item list (Rule Override)
    if (b1.type === 'paragraph' && b2 && b2.type === 'list' && b2.items && b2.items.length === 1) {
        return {
            title: b0.text.trim(),
            flavorRuns: b1.runs,
            flavorText: b1.text,
            ruleRuns: b2.items[0].runs,
            ruleText: b2.items[0].text,
            advance: 2,
        };
    }
    // Pattern B (Pilot & Weaver): H4 + italic flavor paragraph + Effect paragraph
    if (b1.type === 'paragraph' && b2 && b2.type === 'paragraph' && /^Effect\s*:/i.test(b2.text.trim())) {
        return {
            title: b0.text.trim(),
            flavorRuns: b1.runs,
            flavorText: b1.text,
            ruleRuns: b2.runs,
            ruleText: b2.text,
            advance: 2,
        };
    }
    // Pattern C (Vanguard): H4 + Effect paragraph
    if (b1.type === 'paragraph' && /^Effect\s*:/i.test(b1.text.trim())) {
        return {
            title: b0.text.trim(),
            flavorRuns: null,
            flavorText: '',
            ruleRuns: b1.runs,
            ruleText: b1.text,
            advance: 1,
        };
    }
    return null;
}

function calcModCardHeight(mod) {
    const headH = 44;
    const flavorLines = mod.flavorText ? estimateLines(mod.flavorText, 53) : 0;
    const flavorH = flavorLines ? Math.ceil(flavorLines * 39.0 + 10) : 0;
    const ruleLines = estimateLines(mod.ruleText, 53);
    const ruleH = Math.ceil(ruleLines * 39.5 + 14);
    const bodyTextH = flavorH + ruleH + 4;
    const boxH = headH + 12 + bodyTextH + 10;
    return { headH, bodyTextH, boxH };
}

function renderClassModCard(mod) {
    const { headH, bodyTextH, boxH } = calcModCardHeight(mod);
    ensureSpace(boxH + 14);
    const c = curCol();
    setSpread(c.sp);

    const base = addRect(c.sp, c.x, curY, COL_W, boxH, colCardGlass, colBorder, 1.5);
    applyDropShadow(base, colHull, 0.11, 14.0, 5.0, -0.85);
    addRect(c.sp, c.x, curY, COL_W, headH, colIceTint, colBorder, 1.0);
    addRect(c.sp, c.x, curY, 8, boxH, colCobalt);
    addRect(c.sp, c.x + 8, curY + headH - 1.5, COL_W - 8, 2.0, colBorder);

    // Optional class chassis icon on right of header strip
    let iconReserve = 18;
    if (activeClassIcon && ICONS[activeClassIcon]) {
        const icSz = 28;
        addImage(c.sp, c.x + COL_W - 14 - icSz, curY + Math.round((headH - icSz) / 2), icSz, icSz, ICONS[activeClassIcon]);
        iconReserve = icSz + 26;
    }

    const titleUp = mod.title.toUpperCase();
    let titleFs = 22.0;
    const availW = COL_W - 26 - iconReserve;
    if (titleUp.length * titleFs * 0.78 > availW) {
        titleFs = Math.max(16.5, Math.floor(titleFs * (availW / (titleUp.length * titleFs * 0.78))));
    }
    const sbName = StoryBuilder.create(); sbName.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbName.setGlyphAtts(mkG(fontHeroBold, titleFs, colHull, 0.02));
    sbName.setParagraphAtts(mkP(0, 0, 1.05));
    sbName.addText(titleUp);
    addFrame(c.sp, c.x + 24, goldmanCenterY(curY, headH, titleFs), availW, 34, sbName, `ModName_${++frameSeq}`);

    const sbBody = StoryBuilder.create(); sbBody.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (mod.flavorRuns) {
        sbBody.setParagraphAtts(mkP(0, 10, 1.32));
        appendRuns(sbBody, mod.flavorRuns, MOD_BODY_STYLES);
        sbBody.addParagraphBreak();
    }
    sbBody.setParagraphAtts(mkP(0, 0, 1.35));
    appendRuns(sbBody, mod.ruleRuns, MOD_BODY_STYLES);
    addFrame(c.sp, c.x + 26, curY + headH + 13, COL_W - 48, bodyTextH, sbBody, `ModBody_${++frameSeq}`);

    curY += boxH + 14;
}

// Measure & Render 1-Column Progression Table (`COL_W = 1030 px`)
function measureOneColTable(tblBlk) {
    const numCols = tblBlk.headers.length;
    const charPx = 13.0;
    const linePx = 34.5;
    const headFs = 21.0;

    let colWidths;
    if (numCols === 3) {
        colWidths = [155, 615, COL_W - 770];
    } else {
        const eq = Math.floor(COL_W / numCols);
        colWidths = Array(numCols).fill(eq);
        colWidths[numCols - 1] = COL_W - eq * (numCols - 1);
    }

    let maxHeadLines = 1;
    for (let ci = 0; ci < numCols; ci++) {
        const hCpl = Math.max(7, Math.floor((colWidths[ci] - 22) / (headFs * 0.62)));
        maxHeadLines = Math.max(maxHeadLines, estimateLines(tblBlk.headers[ci].toUpperCase(), hCpl));
    }
    const headH = Math.max(60, Math.ceil(maxHeadLines * (headFs * 1.25) + 26));

    const rowHeights = tblBlk.rows.map(row => {
        let maxLines = 1;
        row.forEach((cell, cIdx) => {
            const clean = (cell || '').replace(/[*`]/g, '');
            const cpl = Math.max(7, Math.floor((colWidths[cIdx] - 24) / charPx));
            maxLines = Math.max(maxLines, estimateLines(clean, cpl));
        });
        return Math.max(60, Math.ceil(maxLines * linePx + 24));
    });
    const tableH = headH + rowHeights.reduce((a, b) => a + b, 0);
    return { numCols, headFs, colWidths, headH, rowHeights, tableH };
}

function renderOneColTable(tblBlk) {
    const { numCols, headFs, colWidths, headH, rowHeights, tableH } = measureOneColTable(tblBlk);

    if (curY > curCol().topY + 12) curY += 8;
    ensureSpace(tableH + 18);
    const c = curCol();
    setSpread(c.sp);

    const shadowBase = addRect(c.sp, c.x, curY, COL_W, tableH, colWhite);
    applyDropShadow(shadowBase, colHull, 0.16, 18.0, 8.0, -0.85);

    addRect(c.sp, c.x, curY, COL_W, headH, makeLinearGrad(c.x, curY, COL_W, headH, colHull, colCobalt));
    let cx = c.x;
    for (let ci = 0; ci < numCols; ci++) {
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontDisplayBold, headFs, colWhite, 0.03));
        sbH.setParagraphAtts(mkP(0, 0, 1.15));
        sbH.addText(tblBlk.headers[ci].toUpperCase());
        addFrame(c.sp, cx + 11, curY + 13, colWidths[ci] - 22, headH - 18, sbH, `Tbl1CH_${++frameSeq}`);
        cx += colWidths[ci];
    }

    let ry = curY + headH;
    tblBlk.rows.forEach((row, rIdx) => {
        const rh = rowHeights[rIdx];
        const bg = rIdx % 2 === 0 ? colCardGlass : colIceTint;
        addRect(c.sp, c.x, ry, COL_W, rh, bg, colBorder, 1.0);
        cx = c.x;
        const preRunsRow = (tblBlk.cell_runs && tblBlk.cell_runs[rIdx]) ? tblBlk.cell_runs[rIdx] : null;
        for (let ci = 0; ci < numCols; ci++) {
            const rawCell = row[ci] || '';
            const sbC = StoryBuilder.create(); sbC.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbC.setParagraphAtts(mkP(0, 0, 1.28));
            const runs = (preRunsRow && preRunsRow[ci]) ? preRunsRow[ci] : parseCellRuns(rawCell);
            appendRuns(sbC, runs, ONE_COL_TABLE_STYLES);
            addFrame(c.sp, cx + 12, ry + 12, colWidths[ci] - 24, rh - 16, sbC, `Tbl1C_${++frameSeq}`);
            cx += colWidths[ci];
        }
        ry += rh;
    });

    addRect(c.sp, c.x, curY + headH - 2, COL_W, 3.5, colOrange);
    addRect(c.sp, c.x, curY, COL_W, tableH, null, colCobalt, 2.0);
    curY = ry + 14;
}

function estimateListMinKeepH(listBlk) {
    if (!listBlk || !listBlk.items || !listBlk.items.length) return 150;
    const l0 = Math.min(3, estimateLines('◈  ' + listBlk.items[0].text, 48));
    let h = Math.ceil(l0 * 45.8 + 18);
    if (l0 <= 1 && listBlk.items.length >= 2) {
        const l1 = Math.min(2, estimateLines('◈  ' + listBlk.items[1].text, 48));
        h += Math.ceil(l1 * 45.8 + 12);
    }
    return h;
}

function estimateBlockMinKeepH(blocks, startIdx, inClassMods) {
    const blk = blocks[startIdx];
    if (!blk) return 200;
    const mod = detectClassModTuple(blocks, startIdx, inClassMods);
    if (mod) return calcModCardHeight(mod).boxH + 20;
    if (blk.type === 'table') return measureOneColTable(blk).tableH + 26;
    const ab = parseAbilityHeader(blk, blocks[startIdx + 1]);
    if (ab) return 44 + 12 + estimateAbilityMinKeepH(blocks[startIdx + 1]);
    if (blk.type === 'paragraph') {
        const lines = estimateLines(blk.text, 50);
        let h = Math.ceil(Math.min(lines, 5) * 46.8 + 20);
        const nextBlk = blocks[startIdx + 1];
        if (nextBlk && nextBlk.type === 'table') {
            h = Math.ceil(lines * 46.8 + 24 + measureOneColTable(nextBlk).tableH + 24);
        } else if ((lines <= 3 || blk.text.trim().endsWith(':')) && nextBlk) {
            if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                h = Math.ceil(lines * 46.8 + 20 + estimateListMinKeepH(nextBlk));
            } else if (nextBlk.type === 'paragraph') {
                h = Math.ceil(lines * 46.8 + 20 + Math.min(3, estimateLines(nextBlk.text, 50)) * 46.8 + 16);
            }
        }
        return Math.max(h, 210);
    }
    if (blk.type === 'list' && blk.items && blk.items.length) {
        return Math.max(estimateListMinKeepH(blk) + 12, 175);
    }
    if (blk.type === 'heading') {
        if (blk.level === 3) return 70 + estimateBlockMinKeepH(blocks, startIdx + 1, inClassMods);
        if (blk.level === 4) return 60 + estimateBlockMinKeepH(blocks, startIdx + 1, inClassMods);
        return 260;
    }
    return 200;
}

// 8. Flow All 6 Sections Continuously Across Chapter 3
for (let sIdx = 0; sIdx < AST.sections.length; sIdx++) {
    const sec = AST.sections[sIdx];
    const blocks = sec.blocks;
    let inClassMods = false;

    if (sec.source_file.includes('02_conduit')) activeClassIcon = 'conduit_charge';
    else if (sec.source_file.includes('03_hazard')) activeClassIcon = 'hazard_pressure';
    else if (sec.source_file.includes('04_pilot')) activeClassIcon = 'pilot_battery';
    else if (sec.source_file.includes('05_vanguard')) activeClassIcon = 'vanguard_boost';
    else if (sec.source_file.includes('06_weaver')) activeClassIcon = 'weaver_reserve';
    else activeClassIcon = null;

    let startBlockIdx = 0;
    if (sIdx >= 1 && blocks.length > 0 && blocks[0].type === 'heading' && blocks[0].level === 2) {
        const classTitle = blocks[0].text;
        let descTitle = 'Description';
        const descParas = [];
        let k = 1;
        if (k < blocks.length && blocks[k].type === 'heading' && blocks[k].level === 3 && /^description$/i.test(blocks[k].text.trim())) {
            descTitle = blocks[k].text.trim();
            k++;
            while (k < blocks.length && blocks[k].type === 'paragraph') {
                descParas.push(blocks[k]);
                k++;
            }
        }
        let artBm = null, artCt = null, artSide = 'right';
        if (sec.source_file.includes('02_conduit')) {
            artBm = bmClassConduit; artCt = conduitContour; artSide = 'right';
        } else if (sec.source_file.includes('03_hazard')) {
            artBm = bmClassHazard; artCt = hazardContour; artSide = 'left';
        } else if (sec.source_file.includes('04_pilot')) {
            artBm = bmClassPilot; artCt = pilotContour; artSide = 'right';
        }
        renderClassDoubleColOpener(classTitle, descTitle, descParas, artBm, artCt, artSide);
        startBlockIdx = k;
    }

    for (let i = startBlockIdx; i < blocks.length; i++) {
        const blk = blocks[i];
        const prevBlk = blocks[i - 1] || null;
        const nextBlk = blocks[i + 1] || null;

        if (blk.type === 'thematic_break') {
            if (curY > curCol().topY + 40 && curY < curCol().botY - 120) {
                addRect(curCol().sp, curCol().x, curY + 4, COL_W, 2.0, colBorder);
                addRect(curCol().sp, curCol().x, curY + 3, 120, 4.0, colOrange);
                curY += 20;
            }
            continue;
        }

        if (blk.type === 'heading') {
            if (blk.level === 1 && sIdx === 0) continue;

            if (blk.level === 3) {
                inClassMods = (blk.text.trim().toLowerCase() === 'class mods');
            } else if (blk.level <= 2) {
                inClassMods = false;
            }

            // Class Mod Card Tuple
            const modTuple = detectClassModTuple(blocks, i, inClassMods);
            if (modTuple) {
                renderClassModCard(modTuple);
                i += modTuple.advance;
                continue;
            }

            const nextMinH = estimateBlockMinKeepH(blocks, i + 1, inClassMods);
            if (blk.level <= 2) {
                if (curY > curCol().topY + 20) curY += 16;
                ensureSpace(76 + 18 + Math.max(nextMinH, 560) + 20);
                const c = curCol();
                setSpread(c.sp);
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `H2_${++frameSeq}`, 76, 35) + 16;
                continue;
            }
            if (blk.level === 3) {
                if (curY > curCol().topY + 20) curY += 12;
                ensureSpace(56 + 14 + nextMinH + 14);
                const c = curCol();
                setSpread(c.sp);
                curY += addH3BlazeBanner(c.sp, c.x, curY, COL_W, blk.text, `H3_${++frameSeq}`, 56, 25.5) + 14;
                continue;
            }
            if (blk.level >= 4) {
                if (curY > curCol().topY + 20) curY += 10;
                ensureSpace(46 + 12 + nextMinH + 12);
                const c = curCol();
                setSpread(c.sp);
                curY += addH4BlazeTag(c.sp, c.x, curY, blk.text, `H4_${++frameSeq}`, 46, 22.0) + 12;
                continue;
            }
        }

        // Ability Sub-Header Bar (`Ability Name [Tag]`)
        const ab = parseAbilityHeader(blk, nextBlk);
        if (ab) {
            renderAbilityHeaderBar(ab.name, ab.tag, nextBlk);
            continue;
        }

        if (blk.type === 'paragraph') {
            // Progression table footnote immediately after a table
            if (prevBlk && prevBlk.type === 'table' && blk.text.trim().startsWith('*')) {
                renderParagraphBlock(blk, FOOTNOTE_STYLES, 38.0, 58);
                continue;
            }
            if (nextBlk) {
                const pLines = estimateLines(blk.text, 50);
                const pH = Math.ceil(pLines * 46.8 + 20);
                if (nextBlk.type === 'table') {
                    ensureSpace(pH + measureOneColTable(nextBlk).tableH + 26);
                } else if (pLines <= 3 || blk.text.trim().endsWith(':')) {
                    if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                        ensureSpace(pH + estimateListMinKeepH(nextBlk));
                    }
                }
            }
            renderParagraphBlock(blk);
            continue;
        }

        if (blk.type === 'list') {
            // Vanguard footnote was parsed as a 1-item bullet list because markdown used `* This cost...`
            if (prevBlk && prevBlk.type === 'table' && blk.items && blk.items.length === 1 && /only applicable/i.test(blk.items[0].text)) {
                const fnBlk = {
                    text: '* ' + blk.items[0].text,
                    runs: [{ style: 'italic', text: '* ' }].concat(blk.items[0].runs),
                };
                renderParagraphBlock(fnBlk, FOOTNOTE_STYLES, 38.0, 58);
                continue;
            }
            renderListBlock(blk);
            continue;
        }

        if (blk.type === 'table') {
            renderOneColTable(blk);
            continue;
        }
    }
    console.log(`AFTER_SEC_${sIdx}: colIdx=${colIdx} pageIdx=${curCol().pageIdx} folio=${curCol().page} y=${Math.round(curY)}`);
}

console.log('USED_PAGES=' + curCol().pageIdx);

// Closing Winged Split Corsair Star ornament centered cleanly in remaining space on final page
{
    const c = curCol();
    const remH = c.botY - curY;
    if (remH >= 250) {
        setSpread(c.sp);
        const pageX = (c.col === 1) ? c.x : (c.x - COL_W - COL_GAP);
        const fullSpan = (c.col === 1);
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
    res = wait_for(3, timeout=480)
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
    desktop_afpub = Path(m_saved.group(1).strip()) if m_saved else (DESKTOP / "03_Classes.afpub")
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    dest_afpub = CHAPTERS_DIR / "03_Classes.afpub"
    if render_previews and desktop_afpub.exists():
        shutil.copy2(desktop_afpub, dest_afpub)
        print(f"[OK] Copied {desktop_afpub} -> {dest_afpub}")

    if render_previews and doc_uuid:
        PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
        for old_p in PREVIEWS_DIR.glob("ch03_spread_*.jpg"):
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
                    out_jpg = PREVIEWS_DIR / f"ch03_spread_{sp_idx}.jpg"
                    out_jpg.write_bytes(base64.b64decode(item["data"]))
                    print(f"[OK] Rendered spread {sp_idx} -> {out_jpg}")
                    break

    return {"used_pages": used_pages, "overflows": overflows, "output": output}


PAGE_COUNT_DEFAULT = 29


def build_js(page_count: int, save_name: str) -> str:
    return (
        JS_TEMPLATE
        .replace("__START_FOLIO__", "37")
        .replace("__PAGE_COUNT__", str(page_count))
        .replace("__SAVE_NAME__", save_name)
    )


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage-only", action="store_true", help="Stage assets and write JS script without running Affinity MCP.")
    ap.add_argument("--pages", type=int, default=PAGE_COUNT_DEFAULT, help="Page count for Chapter 3 (starts at folio 37).")
    ap.add_argument("--no-previews", action="store_true", help="Run layout pass without rendering spread previews (for exact page sizing).")
    args = ap.parse_args()

    stage_assets()
    save_name = f"03_Classes_{int(time.time() * 1000)}.afpub"
    js_code = build_js(args.pages, save_name)
    JS_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    JS_OUT_PATH.write_text(js_code, encoding="utf-8")
    shutil.copy2(JS_OUT_PATH, DESKTOP_ASSETS / "build_chapter_03_specimen_l.js")
    print(f"[OK] Staged assets and wrote {JS_OUT_PATH} ({len(js_code)} bytes, pages={args.pages}, save={save_name})")
    if args.stage_only:
        return

    run_affinity_mcp(js_code, render_previews=(not args.no_previews))


if __name__ == "__main__":
    main()
