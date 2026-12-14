#!/usr/bin/env python3
"""
Builds `affinity/chapters/00_Front_Matter.afpub` in the locked-in Specimen L
("Corsair Hull & Datapad") house style via Affinity Publisher MCP.

1. Compiles & stages the Front Matter AST + TOC bundle (`front_matter_bundle.json`).
2. Stages required Specimen L hardware plates, chapter badges, and cover art to Desktop.
3. Emits `affinity/designs/scripts/build_front_matter_specimen_l.js`.
4. Executes via Affinity MCP (mandatory preamble handshake), copies the resulting
   `.afpub` to `affinity/chapters/00_Front_Matter.afpub`, and renders every spread
   preview to `affinity/previews/fm_spread_*.jpg` for visual QA.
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
JS_OUT_PATH = REPO_ROOT / "affinity" / "designs" / "scripts" / "build_front_matter_specimen_l.js"
CHAPTERS_DIR = REPO_ROOT / "affinity" / "chapters"
PREVIEWS_DIR = REPO_ROOT / "affinity" / "previews"


def stage_assets() -> dict:
    """Ensure AST bundle and Specimen L hardware/background assets are staged on Desktop."""
    subprocess.run(
        [sys.executable, str(REPO_ROOT / "affinity" / "pipeline" / "md_to_ast.py"), "--chapter", "00_front_matter"],
        check=True,
    )
    subprocess.run(
        [sys.executable, str(REPO_ROOT / "affinity" / "pipeline" / "stage_front_matter_data.py")],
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

    ch_dest = DESKTOP_ASSETS / "chapters"
    ch_dest.mkdir(parents=True, exist_ok=True)
    ch00 = hw_dir / "chapters" / "chapter_00.png"
    if ch00.exists():
        shutil.copy2(ch00, ch_dest / "chapter_00.png")

    cover_src = REPO_ROOT / "assets" / "images" / "covers" / "cover_var_4f_mantle_crew.jpg"
    if cover_src.exists():
        shutil.copy2(cover_src, DESKTOP_ASSETS / "cover_active.jpg")

    bundle_path = DESKTOP_ASSETS / "ast" / "front_matter_bundle.json"
    return json.loads(bundle_path.read_text(encoding="utf-8"))


JS_TEMPLATE = r"""// ============================================================================
// CORSAIR CORE RULEBOOK — 00 FRONT MATTER (SPECIMEN L: CORSAIR HULL & DATAPAD)
// Auto-generated from compiled AST (`front_matter_bundle.json`) for 100% verbatim fidelity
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

const BUNDLE = __BUNDLE_JSON__;

// Close any existing documents to keep session clean
for (const d of Array.from(Document.all)) {
    try { d.close(); } catch (e) {}
}

// ----------------------------------------------------------------------------
// 1. LOAD ASSETS FROM DESKTOP SANDBOX
// ----------------------------------------------------------------------------
const assetsDir     = Application.userDesktopPath + '/corsair_generated_assets';
const bmCover       = Bitmap.loadFromFile(assetsDir + '/cover_active.jpg');
const bmBgSphere    = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar        = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapter00   = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_00.png');
const bmBannerHull  = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');
const bmCallout     = Bitmap.loadFromFile(assetsDir + '/panel_hull_breach_callout.png');
const bmDiagOrbits  = Bitmap.loadFromFile(assetsDir + '/diag_orbits_atlas.png');

// ----------------------------------------------------------------------------
// 2. RESOLVE SPECIMEN L TYPOGRAPHY
// ----------------------------------------------------------------------------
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

if (!fontHeroBold || !fontDisplayBold || !fontDisplaySemi || !fontBody || !fontBodySemi || !fontBodyBold || !fontBodyItal || !fontMono || !fontMonoBold) {
    throw new Error('Missing required Specimen L font family');
}

// ----------------------------------------------------------------------------
// 3. SPECIMEN L PALETTE TOKENS
// ----------------------------------------------------------------------------
const colGlacier    = RGBA8(238, 243, 249);
const colSphereVeil = RGBA8(242, 247, 253, 145);
const colWhite      = RGBA8(255, 255, 255);
const colCardGlass  = RGBA8(255, 255, 255, 232);
const colIceTint    = RGBA8(228, 238, 249, 234);
const colHull       = RGBA8(11, 25, 46);
const colHullGlass  = RGBA8(11, 25, 46, 232);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colSlate      = RGBA8(84, 102, 128);
const colBorder     = RGBA8(178, 198, 222);

// ----------------------------------------------------------------------------
// 4. CREATE FACING-PAGES A4 DOCUMENT (8 PAGES = 5 SPREADS: P1 Cover, P2-3, P4-5, P6-7, P8 Verso)
// ----------------------------------------------------------------------------
const PAGE_COUNT = 8;
const opts = NewDocumentOptions.createDefault();
opts.width = 210;
opts.height = 297;
opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB;
opts.format = RasterFormat.RGBA8;
opts.isFacing = true;
opts.isMultiPage = true;
opts.pageCount = PAGE_COUNT;
opts.createMaster = false;
opts.marginsEnabled = true;
opts.margins = new LTRB(16, 13.5, 16, 15);

const doc = Document.createFromOptions(opts);
const spreads = Array.from(doc.spreads);
console.log('SPREAD_COUNT=' + spreads.length);

// Coordinate Invariants (300 DPI A4)
const PW        = 2480.31;
const PH        = 3507.87;
const M_OUTER   = 160.0;
const M_GUTTER  = 190.0;
const COL_W     = 1030.0;
const COL_GAP   = 70.0;
const CONTENT_W = COL_W * 2 + COL_GAP; // 2130.0

const L_X      = M_OUTER;                   // 160.0
const L_COL1_X = M_OUTER;                   // 160.0
const L_COL2_X = M_OUTER + COL_W + COL_GAP; // 1260.0

const R_X      = PW + M_GUTTER;                   // 2670.31
const R_COL1_X = PW + M_GUTTER;                   // 2670.31
const R_COL2_X = PW + M_GUTTER + COL_W + COL_GAP; // 3770.31

const COL_TOP_Y = 176.0;
const COL_BOT_Y = 3290.0;

const trackedFrames = [];

// ----------------------------------------------------------------------------
// 5. DRAWING & TYPOGRAPHY PRIMITIVES
// ----------------------------------------------------------------------------
function toFillDesc(fillOrDesc) {
    if (!fillOrDesc) return null;
    if (fillOrDesc instanceof FillDescriptor) return fillOrDesc;
    return FillDescriptor.createSolid(fillOrDesc);
}

function makeLinearGrad(x, y, w, h, c1, c2) {
    const grad = Gradient.create([new ColourStop(c1, 0.0), new ColourStop(c2, 1.0)]);
    const gFill = GradientFill.create(grad, GradientFillType.Linear);
    return FillDescriptor.create(gFill, true, Transform.createScale(w, h).translate(x, y), BlendMode.Normal, false);
}

function applyDropShadow(node, col = colHull, opacity = 0.20, radius = 24.0, offset = 12.0, angle = -0.85) {
    const sh = OuterShadowLayerEffect.create();
    sh.enabled = true;
    sh.colour = col;
    sh.opacity = opacity;
    sh.radius = radius;
    sh.offset = offset;
    sh.angle = angle;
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
    const w = bm.width * scale;
    const h = bm.height * scale;
    const x = boxX + (boxW - w) / 2;
    const y = boxY + (boxH - h) / 2;
    return addImage(sp, x, y, w, h, bm);
}

function addRect(sp, x, y, w, h, fillOrDesc, strokeCol = null, strokeW = 0) {
    const s = Shape.create(ShapeType.Rectangle);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    const fill = toFillDesc(fillOrDesc);
    const stroke = strokeCol ? FillDescriptor.createSolid(strokeCol) : null;
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), fill, stroke, strokeCol ? strokeW : null, null), sp);
    return sp.lastChild;
}

function addChamferRect(sp, x, y, w, h, fillOrDesc, cutTR = 12) {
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
    p.spaceBefore = spaceBefore;
    p.spaceAfter = spaceAfter;
    p.relativeLeading = relLead;
    p.isSumBeforeAndAfterSpace = true;
    p.alignXType = align;
    return p;
}

function goldmanCenterY(boxY, visH, fontSize) {
    return boxY + Math.round(visH / 2 - fontSize * 0.24);
}

// Specimen L H2 Blue Banner (auto-fits long titles cleanly onto one line)
function addH2Banner(sp, x, y, w, rawTitle, label, h = 76, baseFontSize = 35) {
    const title = rawTitle.toUpperCase();
    let fontSize = baseFontSize;
    const availW = w - 44;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) {
        fontSize = Math.max(20, Math.floor(baseFontSize * (availW / estW)));
    }
    const ruleH = 4.0;
    const grad = makeLinearGrad(x, y, w, h, colHull, colCobalt);
    const bar = addRect(sp, x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.18, 16.0, 8.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colOrange);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 22, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

// Specimen L H3 Blaze Orange Banner
function addH3BlazeBanner(sp, x, y, w, rawTitle, label, h = 58, baseFontSize = 27) {
    const title = rawTitle.toUpperCase();
    let fontSize = baseFontSize;
    const availW = w - 36;
    const estW = title.length * fontSize * 0.80;
    if (estW > availW) {
        fontSize = Math.max(18, Math.floor(baseFontSize * (availW / estW)));
    }
    const ruleH = 3.5;
    const grad = makeLinearGrad(x, y, w, h, colOrange, colOrangeDeep);
    const bar = addRect(sp, x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.14, 12.0, 6.0, -0.85);
    addRect(sp, x, y + h - ruleH, w, ruleH, colHull);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.015));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(sp, x + 18, goldmanCenterY(y, h - ruleH, fontSize), availW, Math.ceil(fontSize * 1.45), sb, label);
    return h;
}

// Specimen L Section Opener Banner (for major sub-essays like Welcome to the Sphere / The Corsairs of the Sphere)
function addSectionBanner(sp, x, y, w, rawTitle, subtitle, label) {
    const h = 112;
    const ruleH = 5.0;
    const grad = makeLinearGrad(x, y, w, h, colHull, colCobalt);
    const bar = addRect(sp, x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.22, 20.0, 10.0, -0.85);
    addRect(sp, x, y, 14, h, colOrange);
    addRect(sp, x, y + h - ruleH, w, ruleH, colOrange);

    const starH = 74;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    addImage(sp, x + 36, y + Math.round((h - ruleH - starH) / 2), starW, starH, bmStar);
    addRect(sp, x + 54 + starW, y + 22, 2.5, h - ruleH - 44, colCerulean);

    const tx = x + 76 + starW;
    const tw = w - (tx - x) - 28;
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 44, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 6, 1.05));
    sb.addText(rawTitle.toUpperCase());
    if (subtitle) {
        sb.addParagraphBreak();
        sb.setGlyphAtts(mkG(fontDisplaySemi, 22, colSkyBright, 0.06));
        sb.setParagraphAtts(mkP(0, 0, 1.1));
        sb.addText(subtitle.toUpperCase());
    }
    addFrame(sp, tx, y + (subtitle ? 22 : 34), tw, 84, sb, label);
    return h;
}

// Add inline styled runs to a StoryBuilder
function appendRuns(sb, runs, styles) {
    for (const r of runs) {
        const st = r.style || 'regular';
        if (st === 'bold') sb.setGlyphAtts(styles.bold);
        else if (st === 'italic') sb.setGlyphAtts(styles.italic);
        else if (st === 'bold_italic') sb.setGlyphAtts(styles.boldItalic || styles.bold);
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

const CALLOUT_STYLES = {
    regular:    mkG(fontBody, 29.5, colWhite),
    bold:       mkG(fontBodyBold, 29.5, colSkyBright),
    italic:     mkG(fontBodyItal, 30.5, colWhite),
    boldItalic: mkG(fontBodyBold, 29.5, colOrange),
    mono:       mkG(fontMonoBold, 27.0, colOrange),
};

const DECK_STYLES = {
    regular:    mkG(fontBodyItal, 34.5, colBodyInk),
    bold:       mkG(fontBodyBold, 33.5, colHull),
    italic:     mkG(fontBodyItal, 34.5, colBodyInk),
    boldItalic: mkG(fontBodyBold, 33.5, colCobalt),
    mono:       mkG(fontMonoBold, 29.5, colOrangeDeep),
};

// Full-width editorial italic deck spanning both columns (for lead-in intros like Elevator Pitch & Setting at a Glance)
function addFullWidthItalicDeck(sp, x, y, w, blk, label) {
    doc.currentSpread = sp;
    const padX = 42;
    const padTop = 26;
    const padBot = 28;
    const textW = w - padX * 2 - 10;

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (blk.title) {
        sb.setGlyphAtts(mkG(fontHeroBold, 24, colCobalt, 0.04));
        sb.setParagraphAtts(mkP(0, 12, 1.15));
        sb.addText(blk.title.toUpperCase());
        sb.addParagraphBreak();
    }
    const paras = blk.paragraphs || [];
    paras.forEach((pRuns, pIdx) => {
        sb.setParagraphAtts(mkP(0, pIdx === paras.length - 1 ? 0 : 16, 1.38));
        appendRuns(sb, pRuns, DECK_STYLES);
        if (pIdx < paras.length - 1) sb.addParagraphBreak();
    });

    // Estimate lines across full width (~112 chars/line at 34.5 px Corbel Italic on 2036 px)
    let estLines = 0;
    for (const pRuns of paras) {
        estLines += estimateLines(pRuns.map(r => r.text).join(''), 112);
    }
    const textH = Math.ceil((blk.title ? 46 : 0) + estLines * 48.0 + Math.max(0, paras.length - 1) * 16 + 10);
    const boxH = textH + padTop + padBot;

    const bg = addRect(sp, x, y, w, boxH, RGBA8(255, 255, 255, 196));
    applyDropShadow(bg, colHull, 0.10, 16.0, 6.0, -0.85);
    addRect(sp, x, y, 10, boxH, colOrange);
    addRect(sp, x + 10, y, w - 10, 2.0, colBorder);
    addRect(sp, x + 10, y + boxH - 2.0, w - 10, 2.0, colBorder);

    addFrame(sp, x + 10 + padX, y + padTop, textW, textH, sb, label);
    return boxH;
}

// Apply Specimen L background + running header/footer to a full facing spread (2 pages)
function decorateFacingSpread(sp, versoPageNum, rectoPageNum, rectoTitle) {
    doc.currentSpread = sp;

    // Background per page (cover-scaled bg_sphere.jpg + soft glacier veil)
    // Add to Left Page and Right Page cleanly (cover-scale across full spread width or per-page)
    addCoverImage(sp, 0, 0, PW, PH, bmBgSphere);
    addCoverImage(sp, PW, 0, PW, PH, bmBgSphere);
    addRect(sp, 0, 0, PW * 2, PH, colSphereVeil);

    // Top & Bottom Cobalt + Blaze trim bars across full spread
    addRect(sp, 0, 0, PW * 2, 10, colCobalt);
    addRect(sp, 0, 10, PW * 2, 5, colOrange);
    addRect(sp, 0, PH - 15, PW * 2, 5, colOrange);
    addRect(sp, 0, PH - 10, PW * 2, 10, colCobalt);

    // --- VERSO (LEFT PAGE) RUNNING HEADER ---
    {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sb.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X, 82, 1000, 36, sb, `P${versoPageNum}_Head`);
        addRect(sp, L_X, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, L_X, 129, 180, 4.0, colOrange);
    }

    // --- RECTO (RIGHT PAGE) RUNNING HEADER ---
    {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colOrangeDeep, 0.05));
        sb.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sb.addText(rectoTitle.toUpperCase());
        addFrame(sp, R_X + CONTENT_W - 1200, 82, 1200, 36, sb, `P${rectoPageNum}_Head`);
        addRect(sp, R_X, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, R_X + CONTENT_W - 180, 129, 180, 4.0, colOrange);
    }

    // --- VERSO (LEFT PAGE) RUNNING FOOTER ---
    {
        addRect(sp, L_X, 3330, CONTENT_W, 2.0, colBorder);
        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.addText(String(versoPageNum).padStart(2, '0'));
        addFrame(sp, L_X, 3346, 140, 44, sbNum, `P${versoPageNum}_Folio`);

        const fStarH = 44;
        const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));
        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbT.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X + CONTENT_W - 950 - fStarW - 16, 3350, 950, 36, sbT, `P${versoPageNum}_Foot`);
        addImage(sp, L_X + CONTENT_W - fStarW, 3342, fStarW, fStarH, bmStar);
    }

    // --- RECTO (RIGHT PAGE) RUNNING FOOTER ---
    {
        addRect(sp, R_X, 3330, CONTENT_W, 2.0, colBorder);
        const fStarH = 44;
        const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));
        addImage(sp, R_X, 3342, fStarW, fStarH, bmStar);

        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.addText(rectoTitle.toUpperCase());
        addFrame(sp, R_X + fStarW + 16, 3350, 1050, 36, sbT, `P${rectoPageNum}_Foot`);

        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbNum.addText(String(rectoPageNum).padStart(2, '0'));
        addFrame(sp, R_X + CONTENT_W - 140, 3346, 140, 44, sbNum, `P${rectoPageNum}_Folio`);
    }
}

// Apply Specimen L background + running header/footer to a single-page Verso spread (final even page)
function decorateSingleVersoSpread(sp, versoPageNum, pageTitle) {
    doc.currentSpread = sp;
    addCoverImage(sp, 0, 0, PW, PH, bmBgSphere);
    addRect(sp, 0, 0, PW, PH, colSphereVeil);

    addRect(sp, 0, 0, PW, 10, colCobalt);
    addRect(sp, 0, 10, PW, 5, colOrange);
    addRect(sp, 0, PH - 15, PW, 5, colOrange);
    addRect(sp, 0, PH - 10, PW, 10, colCobalt);

    // Running Header
    {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sb.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X, 82, 1000, 36, sb, `P${versoPageNum}_Head`);

        const sbR = StoryBuilder.create(); sbR.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbR.setGlyphAtts(mkG(fontDisplaySemi, 23, colOrangeDeep, 0.05));
        sbR.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbR.addText(pageTitle.toUpperCase());
        addFrame(sp, L_X + CONTENT_W - 1050, 82, 1050, 36, sbR, `P${versoPageNum}_HeadR`);

        addRect(sp, L_X, 130, CONTENT_W, 2.0, colBorder);
        addRect(sp, L_X, 129, 180, 4.0, colOrange);
    }

    // Running Footer
    {
        addRect(sp, L_X, 3330, CONTENT_W, 2.0, colBorder);
        const sbNum = StoryBuilder.create(); sbNum.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbNum.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
        sbNum.addText(String(versoPageNum).padStart(2, '0'));
        addFrame(sp, L_X, 3346, 140, 44, sbNum, `P${versoPageNum}_Folio`);

        const fStarH = 44;
        const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));
        const sbT = StoryBuilder.create(); sbT.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbT.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
        sbT.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
        sbT.addText('CORSAIR ROLEPLAYING GAME');
        addFrame(sp, L_X + CONTENT_W - 950 - fStarW - 16, 3350, 950, 36, sbT, `P${versoPageNum}_Foot`);
        addImage(sp, L_X + CONTENT_W - fStarW, 3342, fStarW, fStarH, bmStar);
    }
}

// ============================================================================
// SPREAD 0 (PAGE 1): COVER PAGE — SPECIMEN L EDITION
// ============================================================================
{
    const sp = spreads[0];
    doc.currentSpread = sp;

    addCoverImage(sp, 0, 0, PW, PH, bmCover);

    // Subtle top & bottom dark gradient/trim accents
    addRect(sp, 0, 0, PW, 14, colCobalt);
    addRect(sp, 0, 14, PW, 6, colOrange);
    addRect(sp, 0, PH - 20, PW, 6, colOrange);
    addRect(sp, 0, PH - 14, PW, 14, colCobalt);

    // Top Title Hull Plate (raised cleanly into upper sky so both moons have full clearance)
    const topX = 140, topY = 105, topW = 2200, topH = 278;
    const topPlate = addRect(sp, topX, topY, topW, topH, colHullGlass);
    applyDropShadow(topPlate, RGBA8(0, 0, 0), 0.55, 36.0, 16.0, -0.85);
    addRect(sp, topX, topY, 18, topH, colOrange);
    addRect(sp, topX, topY, topW, 4, colCobalt);
    addRect(sp, topX, topY + topH - 6, topW, 6, colOrange);

    const cStarH = 192;
    const cStarW = Math.round(cStarH * (bmStar.width / bmStar.height));
    const cStarNode = addImage(sp, topX + 54, topY + Math.round((topH - cStarH) / 2), cStarW, cStarH, bmStar);
    applyDropShadow(cStarNode, RGBA8(0, 0, 0), 0.50, 16.0, 6.0, -0.85);

    addRect(sp, topX + 82 + cStarW, topY + 46, 3.0, topH - 92, colCerulean);

    const sbTitle = StoryBuilder.create(); sbTitle.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbTitle.setGlyphAtts(mkG(fontHeroBold, 136, colWhite, 0.05));
    sbTitle.setParagraphAtts(mkP(0, 10, 1.0));
    sbTitle.addText('CORSAIR');
    sbTitle.addParagraphBreak();
    sbTitle.setGlyphAtts(mkG(fontDisplaySemi, 27, colSkyBright, 0.07));
    sbTitle.setParagraphAtts(mkP(0, 0, 1.15));
    sbTitle.addText('A TABLETOP ROLEPLAYING GAME OF FRONTIER ADVENTURE & VOID SURVIVAL');
    addFrame(sp, topX + 118 + cStarW, topY + 40, topW - (148 + cStarW), 215, sbTitle, 'Cover_Title');

    // Bottom Core Rulebook Plate (compact on lower-left, completely clear of the Naga's knee and clawed foot)
    const botX = 120, botY = 3195, botW = 810, botH = 175;
    const botPlate = addRect(sp, botX, botY, botW, botH, colHullGlass);
    applyDropShadow(botPlate, RGBA8(0, 0, 0), 0.55, 32.0, 14.0, -0.85);
    addRect(sp, botX, botY, 14, botH, colOrange);
    addRect(sp, botX, botY + botH - 5, botW, 5, colCobalt);

    const sbBotL = StoryBuilder.create(); sbBotL.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbBotL.setGlyphAtts(mkG(fontHeroBold, 36, colOrange, 0.04));
    sbBotL.setParagraphAtts(mkP(0, 6, 1.05));
    sbBotL.addText('CORE RULEBOOK');
    sbBotL.addParagraphBreak();
    sbBotL.setGlyphAtts(mkG(fontDisplaySemi, 22, colWhite, 0.04));
    sbBotL.setParagraphAtts(mkP(0, 4, 1.15));
    sbBotL.addText('AUTHOR & LEAD DESIGNER: PÉTER CSISZÁR');
    sbBotL.addParagraphBreak();
    sbBotL.setGlyphAtts(mkG(fontDisplaySemi, 20, colSkyBright, 0.06));
    sbBotL.setParagraphAtts(mkP(0, 0, 1.15));
    sbBotL.addText('VERSION ' + BUNDLE.version);
    addFrame(sp, botX + 40, botY + 26, botW - 60, 138, sbBotL, 'Cover_BotLeft');
}

// ============================================================================
// SPREAD 1 (PAGES 2–3): PREAMBLE & CREDITS (SINGLE-COL) + TABLE OF CONTENTS
// ============================================================================
{
    const sp = spreads[1];
    decorateFacingSpread(sp, 2, 3, 'Table of Contents');

    // --- PAGE 2 (VERSO): PREAMBLE & CREDITS (Centered 1750 px Single-Column) ---
    const sec01 = BUNDLE.sections[0];
    const P2_W = 1750.0;
    const P2_X = L_X + (CONTENT_W - P2_W) / 2; // 350.0
    let y = 186.0;

    // Heading 1 of Preamble
    const h1Block = sec01.blocks.find(b => b.type === 'heading' && b.level === 1);
    y += addH2Banner(sp, P2_X, y, P2_W, h1Block ? h1Block.text : 'Preamble: A Note From the Author', 'P2_PreambleH', 82, 36);
    y += 38;

    // Gather paragraphs before Legal & Licensing
    const sbPre = StoryBuilder.create(); sbPre.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    let inLegal = false;
    let legalHeading = 'Legal & Licensing';
    let legalList = null;
    let firstPrePara = true;

    for (const blk of sec01.blocks) {
        if (blk.type === 'heading' && blk.level === 1) continue;
        if (blk.type === 'heading' && blk.level === 2) {
            inLegal = true;
            legalHeading = blk.text;
            continue;
        }
        if (!inLegal && blk.type === 'paragraph') {
            if (!firstPrePara) sbPre.addParagraphBreak();
            firstPrePara = false;
            sbPre.setParagraphAtts(mkP(0, 22, 1.40));
            appendRuns(sbPre, blk.runs, BODY_STYLES);
        } else if (inLegal && blk.type === 'list') {
            legalList = blk;
        }
    }

    const preFrameH = 1810;
    addFrame(sp, P2_X, y, P2_W, preFrameH, sbPre, 'P2_PreambleBody');
    y += preFrameH + 56;

    // Subtle divider + Legal & Licensing H3 Blaze Banner
    addRect(sp, P2_X, y - 28, P2_W, 2.0, colBorder);
    addRect(sp, P2_X, y - 29, 160, 4.0, colOrange);
    y += addH3BlazeBanner(sp, P2_X, y, P2_W, legalHeading, 'P2_LegalH', 58, 27);
    y += 28;

    if (legalList) {
        const sbLeg = StoryBuilder.create(); sbLeg.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        legalList.items.forEach((item, idx) => {
            if (idx > 0) sbLeg.addParagraphBreak();
            sbLeg.setParagraphAtts(mkP(0, idx === legalList.items.length - 1 ? 0 : 14, 1.36));
            sbLeg.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sbLeg.addText('◈  ');
            appendRuns(sbLeg, item.runs, BODY_STYLES);
        });
        addFrame(sp, P2_X, y, P2_W, 440, sbLeg, 'P2_LegalBody');
    }

    // --- PAGE 3 (RECTO): TABLE OF CONTENTS ---
    let ty = 186.0;
    ty += addH2Banner(sp, R_X, ty, CONTENT_W, 'TABLE OF CONTENTS', 'P3_TOCH', 82, 38);
    ty += 42;

    function addTocCard(x, yStart, w, group, cardIdx) {
        const headH = 74;
        const rowH = 82;
        const totalH = headH + group.items.length * rowH;

        const base = addRect(sp, x, yStart, w, totalH, colWhite);
        applyDropShadow(base, colHull, 0.16, 20.0, 10.0, -0.85);

        // Gradient Header
        const grad = makeLinearGrad(x, yStart, w, headH, colHull, colCobalt);
        addRect(sp, x, yStart, w, headH, grad);

        const title = group.part_title.toUpperCase();
        let fs = 24;
        if (title.length > 34) fs = 19.5;
        const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbH.setGlyphAtts(mkG(fontHeroBold, fs, colWhite, 0.015));
        sbH.setParagraphAtts(mkP(0, 0, 1.05));
        sbH.addText(title);
        addFrame(sp, x + 20, goldmanCenterY(yStart, headH - 4, fs), w - 40, Math.ceil(fs * 1.45), sbH, `TOC_H_${cardIdx}`);

        // Rows
        group.items.forEach((it, rIdx) => {
            const ry = yStart + headH + rIdx * rowH;
            const bg = rIdx % 2 === 0 ? colCardGlass : colIceTint;
            addRect(sp, x, ry, w, rowH, bg, colBorder, 1.0);

            const isInterlude = it.label.startsWith('Interlude');
            const sbL = StoryBuilder.create(); sbL.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbL.setGlyphAtts(isInterlude ? mkG(fontBodyItal, 28.5, colSlate) : mkG(fontBodySemi, 28, colBodyInk));
            sbL.setParagraphAtts(mkP(0, 0, 1.15));
            sbL.addText(it.label);
            addFrame(sp, x + 22, ry + 24, w - 130, 40, sbL, `TOC_R_${cardIdx}_${rIdx}`);

            const sbP = StoryBuilder.create(); sbP.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            sbP.setGlyphAtts(mkG(fontMonoBold, 27.5, colOrangeDeep));
            sbP.setParagraphAtts(mkP(0, 0, 1.15, ParagraphAlignXType.Right));
            sbP.addText(String(it.page));
            addFrame(sp, x + w - 110, ry + 25, 88, 38, sbP, null);
        });

        addRect(sp, x, yStart + headH - 2, w, 4.0, colOrange);
        addRect(sp, x, yStart, w, totalH, null, colCobalt, 2.0);
        return totalH;
    }

    const groups = BUNDLE.toc_groups;
    let ly = ty;
    for (let i = 0; i < 3 && i < groups.length; i++) {
        ly += addTocCard(R_COL1_X, ly, COL_W, groups[i], i) + 48;
    }

    let ry = ty;
    for (let i = 3; i < groups.length; i++) {
        ry += addTocCard(R_COL2_X, ry, COL_W, groups[i], i) + 48;
    }

    // Center geometric orbital diagram cleanly in the lower half of Page 3
    const tocBottom = Math.max(ly, ry);
    const remBot = COL_BOT_Y - tocBottom;
    if (remBot >= 600) {
        const dSize = Math.min(1120, remBot - 60);
        const dx = R_X + (CONTENT_W - dSize) / 2;
        const dy = tocBottom + (remBot - dSize) / 2;
        addImage(sp, dx, dy, dSize, dSize, bmDiagOrbits);
    }
}

// ============================================================================
// SPREADS 2, 3, 4 (PAGES 4–8): CONTINUOUS 2-COLUMN FLOW FOR SECTIONS 02, 03, 04
// ============================================================================

decorateFacingSpread(spreads[2], 4, 5, 'Welcome to Corsair');
decorateFacingSpread(spreads[3], 6, 7, 'Welcome to the Sphere');
decorateSingleVersoSpread(spreads[4], 8, 'The Corsairs of the Sphere');

// Define the 10 ordered columns across Pages 4–8 (ending cleanly on Page 8 Verso so Ch.1 opens on Page 9 Recto)
const COLUMNS = [
    // Spread 2 — Page 4 (Starts below H1 Hull Opener Banner at y = 418)
    { sp: spreads[2], page: 4, col: 1, x: L_COL1_X, topY: 418, botY: COL_BOT_Y },
    { sp: spreads[2], page: 4, col: 2, x: L_COL2_X, topY: 418, botY: COL_BOT_Y },
    // Spread 2 — Page 5
    { sp: spreads[2], page: 5, col: 1, x: R_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[2], page: 5, col: 2, x: R_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    // Spread 3 — Page 6
    { sp: spreads[3], page: 6, col: 1, x: L_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[3], page: 6, col: 2, x: L_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    // Spread 3 — Page 7
    { sp: spreads[3], page: 7, col: 1, x: R_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[3], page: 7, col: 2, x: R_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    // Spread 4 — Page 8 (Verso)
    { sp: spreads[4], page: 8, col: 1, x: L_COL1_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
    { sp: spreads[4], page: 8, col: 2, x: L_COL2_X, topY: COL_TOP_Y, botY: COL_BOT_Y },
];

// --- PAGE 4 HERO H1 CHAPTER OPENER BANNER (SPECIMEN L) ---
{
    const sp = spreads[2];
    doc.currentSpread = sp;
    const banY = 156, banH = 228;
    const bNode = addImage(sp, L_X, banY, CONTENT_W, banH, bmBannerHull);
    applyDropShadow(bNode, colHull, 0.26, 28.0, 14.0, -0.85);

    const starH = 164;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const starNode = addImage(sp, L_X + 74, banY + Math.round((banH - starH) / 2), starW, starH, bmStar);
    applyDropShadow(starNode, RGBA8(0, 0, 0), 0.40, 12.0, 5.0, -0.85);

    const numH = 128;
    const numW = Math.round(numH * (bmChapter00.width / bmChapter00.height));
    const numX = L_X + 102 + starW;
    const numNode = addImage(sp, numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapter00);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(sp, numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 64, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('WELCOME TO CORSAIR');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 25, colSkyBright, 0.06));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('FRONT MATTER & SETTING PRIMER');
    addFrame(sp, numX + numW + 58, banY + 68, CONTENT_W - (numX + numW + 58 - L_X) - 100, 130, sb, 'P4_H1_Title');

    // Full-width italic deck for "The Elevator Pitch" immediately below H1 banner
    const pitchBlk = BUNDLE.sections[1].blocks.find(b => b.type === 'callout' && b.title === 'The Elevator Pitch');
    if (pitchBlk) {
        const deckY = banY + banH + 26;
        const deckH = addFullWidthItalicDeck(sp, L_X, deckY, CONTENT_W, pitchBlk, 'P4_ElevatorPitch');
        const colsStartY = deckY + deckH + 30;
        COLUMNS[0].topY = colsStartY;
        COLUMNS[1].topY = colsStartY;
    }
}

// --- PAGE 6 FULL-WIDTH SECTION OPENER + ITALIC DECK FOR "WELCOME TO THE SPHERE" ---
{
    const sp = spreads[3];
    doc.currentSpread = sp;
    let p6y = COL_TOP_Y;
    p6y += addH2Banner(sp, L_X, p6y, CONTENT_W, 'WELCOME TO THE SPHERE', 'P6_SphereH1', 84, 38) + 24;
    const glanceBlk = BUNDLE.sections[2].blocks.find(b => b.type === 'callout' && b.title === 'The Setting at a Glance');
    if (glanceBlk) {
        p6y += addFullWidthItalicDeck(sp, L_X, p6y, CONTENT_W, glanceBlk, 'P6_SettingGlance') + 30;
    }
    COLUMNS[4].topY = p6y;
    COLUMNS[5].topY = p6y;
}

// Column Flow State Machine with Exact Line-Height Estimation & Auto-Advance
let colIdx = 0;
let curY = COLUMNS[0].topY;
let frameSeq = 0;

function curCol() {
    return COLUMNS[colIdx];
}

function nextCol() {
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

// Estimate paragraph / list height conservatively for 33.5 px Bahnschrift on 1030 px column (~57 chars/line, ~46.5 px/line)
function estimateLines(text, charsPerLine = 56) {
    if (!text) return 1;
    // Word-wrap aware estimate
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

// Measure & place a StoryBuilder frame cleanly, checking Affinity's live overflow state!
function placeMeasuredFrame(sb, estH, label, maxAvailH) {
    const c = curCol();
    doc.currentSpread = c.sp;
    let h = Math.min(maxAvailH, Math.max(54, estH));
    let node = addFrame(c.sp, c.x, curY, COL_W, h, sb, label);
    let ov = node.textFrameInterface.textFlow.getOverflowInfo().state.toString();

    // If overflowing, grow height in steps until safe (or until hitting column bottom)
    let tries = 0;
    while (ov !== 'None' && ov !== 'Safe' && tries < 18) {
        // Remove previous tracked entry and delete node via Selection + Delete command
        trackedFrames.pop();
        doc.executeCommand(DocumentCommand.createDelete(Selection.create(doc, [node])));
        h += 48;
        if (curY + h > c.botY && curY > c.topY + 10) {
            // Move whole block to next column
            nextCol();
            const nc = curCol();
            doc.currentSpread = nc.sp;
            h = Math.min(nc.botY - curY, h);
            node = addFrame(nc.sp, nc.x, curY, COL_W, h, sb, label);
            ov = node.textFrameInterface.textFlow.getOverflowInfo().state.toString();
            tries++;
            continue;
        }
        node = addFrame(c.sp, c.x, curY, COL_W, h, sb, label);
        ov = node.textFrameInterface.textFlow.getOverflowInfo().state.toString();
        tries++;
    }
    curY += h;
    return node;
}

function renderParagraphBlock(blk) {
    const lines = estimateLines(blk.text, 55);
    const estH = Math.ceil(lines * 46.5 + 12);
    ensureSpace(estH + 10);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setParagraphAtts(mkP(0, 0, 1.38));
    appendRuns(sb, blk.runs, BODY_STYLES);
    placeMeasuredFrame(sb, estH, `Para_${++frameSeq}`, curCol().botY - curY);
    curY += 16;
}

function renderListBlock(blk) {
    blk.items.forEach((item, idx) => {
        const prefix = blk.ordered ? `0${idx + 1}. ` : '◈  ';
        const lines = estimateLines(prefix + item.text, 53);
        const estH = Math.ceil(lines * 45.5 + 8);
        ensureSpace(estH + 8);
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setParagraphAtts(mkP(0, 0, 1.35));
        if (blk.ordered) {
            sb.setGlyphAtts(mkG(fontMonoBold, 29, colCobalt));
            sb.addText(prefix);
        } else {
            sb.setGlyphAtts(mkG(fontBodyBold, 31, colOrange));
            sb.addText(prefix);
        }
        appendRuns(sb, item.runs, BODY_STYLES);
        placeMeasuredFrame(sb, estH, `List_${++frameSeq}`, curCol().botY - curY);
        curY += (idx === blk.items.length - 1 ? 18 : 10);
    });
}

function calcCalloutMetrics(blk) {
    const safeW = COL_W - 148;
    let totalLines = 0;
    const paras = blk.paragraphs || [];
    for (const pRuns of paras) {
        const txt = pRuns.map(r => r.text).join('');
        totalLines += estimateLines(txt, 50);
    }
    const textH = (blk.title ? 46 : 0) + totalLines * 41.5 + Math.max(0, paras.length - 1) * 14;
    // panel_hull_breach_callout.png top/bottom bezels scale with boxH (~13.5% top, ~12.5% bottom -> ~74% usable interior)
    const boxH = Math.max(330, Math.ceil(textH / 0.72));
    const padTop = Math.round(boxH * 0.145);
    const padBot = Math.round(boxH * 0.125);
    return { safeW, boxH, padTop, padBot };
}

function renderCalloutBlock(blk) {
    // Specimen L Hull Bulkhead Callout (`panel_hull_breach_callout.png`) with proportional bezel-safe insets
    const { safeW, boxH, padTop, padBot } = calcCalloutMetrics(blk);
    const paras = blk.paragraphs || [];

    ensureSpace(boxH + 24);
    const c = curCol();
    doc.currentSpread = c.sp;

    const callNode = addImage(c.sp, c.x, curY, COL_W, boxH, bmCallout);
    applyDropShadow(callNode, colHull, 0.24, 24.0, 12.0, -0.85);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    if (blk.title) {
        sb.setGlyphAtts(mkG(fontHeroBold, 26, colOrange, 0.03));
        sb.setParagraphAtts(mkP(0, 12, 1.15));
        sb.addText(blk.title.toUpperCase());
        sb.addParagraphBreak();
    }
    paras.forEach((pRuns, pIdx) => {
        sb.setParagraphAtts(mkP(0, pIdx === paras.length - 1 ? 0 : 12, 1.33));
        appendRuns(sb, pRuns, CALLOUT_STYLES);
        if (pIdx < paras.length - 1) sb.addParagraphBreak();
    });

    addFrame(c.sp, c.x + 74, curY + padTop, safeW, boxH - padTop - padBot, sb, `Callout_${++frameSeq}`);
    curY += boxH + 26;
}

function estimateBlockMinKeepH(blocks, startIdx) {
    const blk = blocks[startIdx];
    if (!blk) return 220;
    if (blk.type === 'callout') return calcCalloutMetrics(blk).boxH + 24;
    if (blk.type === 'paragraph') {
        const lines = estimateLines(blk.text, 55);
        let h = Math.ceil(lines * 46.5 + 24);
        // If this is a short 1-2 line lead-in (or ends with ':') before a list or another paragraph,
        // keep the heading + lead-in together with the next block's start so a section never starts with 1-2 lines at column bottom!
        const nextBlk = blocks[startIdx + 1];
        if (lines <= 2 && nextBlk) {
            if (nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const take = Math.min(2, nextBlk.items.length);
                for (let k = 0; k < take; k++) {
                    h += Math.ceil(estimateLines('◈  ' + nextBlk.items[k].text, 53) * 45.5 + 16);
                }
            } else if (nextBlk.type === 'paragraph') {
                h += Math.ceil(Math.min(3, estimateLines(nextBlk.text, 55)) * 46.5 + 16);
            }
        }
        return Math.max(h, 210);
    }
    if (blk.type === 'list' && blk.items && blk.items.length) {
        const take = Math.min(2, blk.items.length);
        let h = 0;
        for (let k = 0; k < take; k++) {
            h += Math.ceil(estimateLines('◈  ' + blk.items[k].text, 53) * 45.5 + 16);
        }
        return Math.max(h, 210);
    }
    if (blk.type === 'heading') return 320;
    return 220;
}

function renderSectionBlocks(sec, opts = {}) {
    const blocks = sec.blocks;
    for (let i = 0; i < blocks.length; i++) {
        const blk = blocks[i];
        const nextBlk = blocks[i + 1] || null;
        if (blk.type === 'thematic_break') {
            if (opts.skipLeadDeck && i <= 3) continue;
            if (curY > curCol().topY + 40 && curY < curCol().botY - 120) {
                addRect(curCol().sp, curCol().x, curY + 4, COL_W, 2.0, colBorder);
                addRect(curCol().sp, curCol().x, curY + 3, 120, 4.0, colOrange);
                curY += 24;
            }
            continue;
        }
        if (blk.type === 'heading') {
            if (blk.level === 1 && opts.skipH1) {
                continue;
            }
            const nextMinH = estimateBlockMinKeepH(blocks, i + 1);
            if (blk.level === 1) {
                if (curY > curCol().topY + 20) curY += 18;
                ensureSpace(84 + 22 + Math.min(nextMinH, 980));
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `SecH1_${++frameSeq}`, 84, 36) + 22;
                continue;
            }
            if (blk.level === 2) {
                if (curY > curCol().topY + 20) curY += 14;
                ensureSpace(74 + 20 + Math.min(nextMinH, 480));
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH2Banner(c.sp, c.x, curY, COL_W, blk.text, `H2_${++frameSeq}`, 74, 34) + 20;
                continue;
            }
            if (blk.level >= 3) {
                if (curY > curCol().topY + 20) curY += 10;
                ensureSpace(56 + 16 + Math.min(nextMinH, 420));
                const c = curCol();
                doc.currentSpread = c.sp;
                curY += addH3BlazeBanner(c.sp, c.x, curY, COL_W, blk.text, `H3_${++frameSeq}`, 56, 26) + 16;
                continue;
            }
        }
        if (blk.type === 'callout') {
            if (opts.skipLeadDeck && blk.title === opts.skipLeadDeck) {
                continue;
            }
            renderCalloutBlock(blk);
            continue;
        }
        if (blk.type === 'paragraph') {
            // Keep short colon-terminated lead-in paragraphs together with the start of their list
            if (nextBlk && nextBlk.type === 'list' && nextBlk.items && nextBlk.items.length) {
                const pLines = estimateLines(blk.text, 55);
                if (pLines <= 2 || blk.text.trim().endsWith(':')) {
                    const pH = Math.ceil(pLines * 46.5 + 28);
                    const firstLiH = Math.ceil(estimateLines('◈  ' + nextBlk.items[0].text, 53) * 45.5 + 20);
                    ensureSpace(pH + firstLiH);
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
}

// Flow Sections 02, 03, 04 across Pages 4–8!
renderSectionBlocks(BUNDLE.sections[1], { skipH1: true, skipLeadDeck: 'The Elevator Pitch' });  // 02_welcome_to_corsair.md
console.log('AFTER_SEC02: colIdx=' + colIdx + ' page=' + curCol().page + ' y=' + Math.round(curY));

// Advance cleanly to Page 6 Col 1 (colIdx = 4) for Welcome to the Sphere (whose H1 + Setting at a Glance span Page 6 top)
if (colIdx < 4) {
    colIdx = 4;
    curY = COLUMNS[4].topY;
    doc.currentSpread = COLUMNS[4].sp;
}
renderSectionBlocks(BUNDLE.sections[2], { skipH1: true, skipLeadDeck: 'The Setting at a Glance' }); // 03_welcome_to_the_sphere.md
console.log('AFTER_SEC03: colIdx=' + colIdx + ' page=' + curCol().page + ' y=' + Math.round(curY));

renderSectionBlocks(BUNDLE.sections[3], {}); // 04_the_corsairs_of_the_sphere.md
console.log('AFTER_SEC04: colIdx=' + colIdx + ' page=' + curCol().page + ' y=' + Math.round(curY));

// Clean closing Corsair Star ornament below the final paragraph on Page 8 Col 2 (if room permits)
{
    const c = curCol();
    const remH = c.botY - curY;
    if (remH >= 320) {
        doc.currentSpread = c.sp;
        const oy = curY + Math.round((remH - 220) / 2);
        addRect(c.sp, c.x + 120, oy + 108, 280, 2.5, colBorder);
        addRect(c.sp, c.x + COL_W - 400, oy + 108, 280, 2.5, colBorder);
        const starH = 190;
        const starW = Math.round(starH * (bmStar.width / bmStar.height));
        const stNode = addImage(c.sp, c.x + Math.round((COL_W - starW) / 2), oy + 14, starW, starH, bmStar);
        applyDropShadow(stNode, colHull, 0.22, 16.0, 6.0, -0.85);
    }
}

// ----------------------------------------------------------------------------
// 6. OVERFLOW AUDIT & SAVE
// ----------------------------------------------------------------------------
let overflowCount = 0;
for (const tf of trackedFrames) {
    try {
        const ov = tf.node.textFrameInterface.textFlow.getOverflowInfo();
        const st = ov.state.toString();
        if (st !== 'None' && st !== 'Safe') {
            console.log('OVERFLOW_DETECTED:', tf.label, st);
            overflowCount++;
        }
    } catch (e) {
        // Ignore deleted/re-created frames if any
    }
}
console.log('TOTAL_OVERFLOWS=' + overflowCount);

const savePath = Application.userDesktopPath + '/00_Front_Matter.afpub';
doc.saveAs(savePath);
console.log('SESSION_UUID=' + doc.sessionUuid);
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

    def wait_for(req_id, timeout=120):
        while True:
            item = q.get(timeout=timeout)
            if isinstance(item, dict) and item.get("id") == req_id:
                return item

    # Mandatory Handshake
    send_rpc({
        "jsonrpc": "2.0", "id": 1, "method": "initialize",
        "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "Antigravity", "version": "1.0.0"}}
    })
    wait_for(1)
    send_rpc({"jsonrpc": "2.0", "method": "notifications/initialized"})

    # Mandatory preamble read
    send_rpc({
        "jsonrpc": "2.0", "id": 2, "method": "tools/call",
        "params": {"name": "read_sdk_documentation_topic", "arguments": {"filename": "preamble"}}
    })
    wait_for(2)

    # Execute layout script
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
    doc_uuid = m_uuid.group(1) if m_uuid else None
    spread_count = int(m_sp.group(1)) if m_sp else 5

    # Copy generated .afpub back to repo
    desktop_afpub = DESKTOP / "00_Front_Matter.afpub"
    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)
    dest_afpub = CHAPTERS_DIR / "00_Front_Matter.afpub"
    if desktop_afpub.exists():
        shutil.copy2(desktop_afpub, dest_afpub)
        print(f"[OK] Copied {desktop_afpub} -> {dest_afpub}")

    # Render every spread for visual QA
    PREVIEWS_DIR.mkdir(parents=True, exist_ok=True)
    if doc_uuid:
        for sp_idx in range(spread_count):
            send_rpc({
                "jsonrpc": "2.0", "id": 10 + sp_idx, "method": "tools/call",
                "params": {"name": "render_spread", "arguments": {"document_session_uuid": doc_uuid, "spread_index": sp_idx}}
            })
            sp_res = wait_for(10 + sp_idx, timeout=60)
            c_list = sp_res.get("result", {}).get("content", [])
            saved = False
            for item in c_list:
                if isinstance(item, dict) and item.get("data"):
                    img_data = base64.b64decode(item["data"])
                    out_jpg = PREVIEWS_DIR / f"fm_spread_{sp_idx}.jpg"
                    out_jpg.write_bytes(img_data)
                    print(f"[OK] Rendered spread {sp_idx} -> {out_jpg}")
                    saved = True
                    break
            if not saved:
                print(f"[WARN] No image data returned for spread {sp_idx}: {sp_res}")


def main():
    bundle = stage_assets()
    js_code = JS_TEMPLATE.replace("__BUNDLE_JSON__", json.dumps(bundle, ensure_ascii=False))
    JS_OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    JS_OUT_PATH.write_text(js_code, encoding="utf-8")
    print(f"[OK] Wrote JS layout script to {JS_OUT_PATH}")
    run_affinity_mcp(js_code)


if __name__ == "__main__":
    main()
