// ============================================================================
// CORSAIR FRONT MATTER — DESIGN 01: ARCHIVAL ASTROMETRIC ATLAS
// Warm Cartographic Vellum, Deep Naval Midnight, Solar Brass & Beacon Cobalt
// 7 Pages (Cover + 3 Balanced Spreads) — 100% Verbatim AST-Driven
// ============================================================================

const { Application } = require('/application.js');
const { File } = require('/fs.js');
const { Document, NewDocumentOptions, RasterFormat, ColourSpaceType } = require('/document.js');
const { FontFamily } = require('/fonts.js');
const { GlyphAtts } = require('/glyphatts.js');
const { ParagraphAtts, ParagraphAlignXType } = require('/paragraphatts.js');
const { StoryBuilder } = require('/storybuilder.js');
const { Bitmap } = require('/rasterobject.js');
const { Transform, Rectangle } = require('/geometry.js');
const { Shape, ShapeType, ShapeCornerType } = require('/shapes.js');
const { ShapeNodeDefinition, FrameTextNodeDefinition, ImageNodeDefinition, NodeChildrenOnly, NodeChildType } = require('/nodes.js');
const { RGBA8 } = require('/colours.js');
const { FillDescriptor } = require('/fills.js');
const { DocumentCommand } = require('/commands.js');
const { LTRB } = require('/documentproperties.js');

for (const d of Array.from(Document.all)) { try { d.close(); } catch (e) {} }

const assetsDir = Application.userDesktopPath + '/corsair_generated_assets';
const BUNDLE = JSON.parse(File.readAll(assetsDir + '/ast/front_matter_bundle.json').toString('utf8'));

const bmBgOrbits    = Bitmap.loadFromFile(assetsDir + '/bg_orbital_traces.jpg');
const bmBgSchematic = Bitmap.loadFromFile(assetsDir + '/bg_avionics_schematic.jpg');
const bmInsCorsairs = Bitmap.loadFromFile(assetsDir + '/insignia_corsairs.png');
const bmInsFlotilla = Bitmap.loadFromFile(assetsDir + '/insignia_flotilla.png');
const bmDiagOrbits  = Bitmap.loadFromFile(assetsDir + '/diag_orbits_atlas.png');
const bmDiagDice    = Bitmap.loadFromFile(assetsDir + '/diag_dice_light.png');

const bahnFam  = FontFamily.all.find(f => f.name === 'Bahnschrift');
const segoeFam = FontFamily.all.find(f => f.name === 'Segoe UI');
const consFam  = FontFamily.all.find(f => f.name === 'Consolas');

const fontDisplay    = bahnFam  ? bahnFam.getFont(14) : null;
const fontHeading    = bahnFam  ? bahnFam.getFont(12) : null;
const fontLabel      = bahnFam  ? bahnFam.getFont(6)  : null;
const fontBody       = segoeFam ? segoeFam.getFont(4) : null;
const fontBodyItalic = segoeFam ? segoeFam.getFont(5) : null;
const fontBodyBold   = segoeFam ? segoeFam.getFont(8) : null;
const fontBodyBI     = segoeFam ? segoeFam.getFont(9) : null;
const fontMono       = consFam  ? consFam.getFont(0)  : fontLabel;

const colNavy       = RGBA8(15, 23, 42);
const colBody       = RGBA8(20, 29, 47);
const colVellumTint = RGBA8(252, 249, 242, 175);
const colCardVellum = RGBA8(253, 251, 246, 238);
const colBrass      = RGBA8(217, 119, 6);
const colAmber      = RGBA8(245, 158, 11);
const colBrassBox   = RGBA8(254, 248, 234, 242);
const colCobalt     = RGBA8(2, 132, 199);
const colCobaltBox  = RGBA8(239, 247, 255, 242);
const colSlate      = RGBA8(90, 105, 128);
const colRule       = RGBA8(203, 213, 225);
const colWhite      = RGBA8(255, 255, 255);

const opts = NewDocumentOptions.createDefault();
opts.width = 210; opts.height = 297; opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB; opts.format = RasterFormat.RGBA8;
opts.isFacing = true; opts.isMultiPage = true; opts.isDoublePageStart = false;
opts.pageCount = 7; opts.createMaster = true;
opts.marginsEnabled = true; opts.margins = new LTRB(16, 16, 16, 19);
const doc = Document.createFromOptions(opts);

const PW = 2480.31, PH = 3507.87;
const M_OUTER = 160.0, M_GUTTER = 190.0;
const COL_W = 1030.0, COL_GAP = 70.0, CONTENT_W = 2130.0;
const L_COL1_X = M_OUTER, L_COL2_X = M_OUTER + COL_W + COL_GAP;
const R_COL1_X = PW + M_GUTTER, R_COL2_X = PW + M_GUTTER + COL_W + COL_GAP;

const trackedFrames = [];

function addRect(target, x, y, w, h, fillCol, strokeCol = null, strokeW = 0) {
    const s = Shape.create(ShapeType.Rectangle);
    s.topLeft.cornerType = ShapeCornerType.None; s.topRight.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None; s.bottomRight.cornerType = ShapeCornerType.None;
    const fill = fillCol ? FillDescriptor.createSolid(fillCol) : null;
    const stroke = strokeCol ? FillDescriptor.createSolid(strokeCol) : null;
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), fill, stroke, strokeCol ? strokeW : null, null), target);
}

function addImage(target, x, y, w, h, bm) {
    const imgDef = ImageNodeDefinition.create(RasterFormat.RGBA8);
    imgDef.bitmap = bm;
    imgDef.transform = Transform.createScale(w / bm.width, h / bm.height).translate(x, y);
    doc.addNode(imgDef, target);
}

function addImageProportional(target, cx, cy, maxW, maxH, bm) {
    const scale = Math.min(maxW / bm.width, maxH / bm.height);
    const w = bm.width * scale, h = bm.height * scale;
    addImage(target, cx - w / 2, cy - h / 2, w, h, bm);
}

function addFrame(target, x, y, w, h, sb, label) {
    doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x, y, width: w, height: h }, sb), target);
    const node = target.lastChild;
    if (label) trackedFrames.push({ label, node });
    return node;
}

function addLinkedColumns(spread, boxes, sb, label) {
    doc.currentSpread = spread;
    let prev = null, first = null;
    for (let i = 0; i < boxes.length; i++) {
        const b = boxes[i];
        let curSb = i === 0 ? sb : StoryBuilder.create();
        if (i > 0) curSb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: b.x, y: b.y, width: b.w, height: b.h }, curSb), spread);
        const node = spread.lastChild;
        if (i === 0) first = node;
        if (prev) doc.executeCommand(DocumentCommand.createLinkTextFrame(prev, node));
        prev = node;
    }
    trackedFrames.push({ label, node: first });
    return first;
}

function makeStyleSet(bodySz = 26.5, lead = 1.42, spaceAfter = 15, h2Sz = 46, h3Sz = 36, h2Before = 42, h3Before = 32) {
    const mkG = (fn, sz, col) => {
        const g = GlyphAtts.create();
        if (fn) g.font = fn;
        g.height = sz;
        g.brushFill = FillDescriptor.createSolid(col);
        return g;
    };
    const mkP = (sb, sa, ld, align = ParagraphAlignXType.Left) => {
        const p = ParagraphAtts.create();
        p.spaceBefore = sb; p.spaceAfter = sa; p.relativeLeading = ld;
        p.isSumBeforeAndAfterSpace = true;
        p.alignXType = align;
        return p;
    };
    return {
        reg: mkG(fontBody, bodySz, colBody),
        bold: mkG(fontBodyBold, bodySz, colNavy),
        italic: mkG(fontBodyItalic, bodySz, colBody),
        bold_italic: mkG(fontBodyBI, bodySz, colNavy),
        mono: mkG(fontMono, bodySz - 2, colCobalt),
        h2: mkG(fontHeading, h2Sz, colNavy),
        h3: mkG(fontHeading, h3Sz, colBrass),
        pBody: mkP(0, spaceAfter, lead),
        pList: mkP(0, Math.max(8, spaceAfter - 3.5), lead - 0.03),
        pH2Top: mkP(0, 12, 1.16),
        pH2: mkP(h2Before, 12, 1.16),
        pH3Top: mkP(0, 9, 1.18),
        pH3: mkP(h3Before, 9, 1.18),
    };
}

function emitRuns(sb, runs, st) {
    for (const r of runs) {
        if (r.style === 'bold') sb.setGlyphAtts(st.bold);
        else if (r.style === 'italic') sb.setGlyphAtts(st.italic);
        else if (r.style === 'bold_italic') sb.setGlyphAtts(st.bold_italic);
        else if (r.style === 'mono') sb.setGlyphAtts(st.mono);
        else sb.setGlyphAtts(st.reg);
        sb.addText(r.text);
    }
}

function appendAstBlocks(sb, blocks, st) {
    let first = true;
    const brk = () => { if (!first) sb.addParagraphBreak(); first = false; };
    for (const bl of blocks) {
        if (bl.type === 'thematic_break') continue;
        if (bl.type === 'heading') {
            const isTop = first;
            brk();
            if (bl.level <= 2) {
                sb.setGlyphAtts(st.h2);
                sb.setParagraphAtts(isTop ? st.pH2Top : st.pH2);
                sb.addText(bl.text.toUpperCase());
            } else {
                sb.setGlyphAtts(st.h3);
                sb.setParagraphAtts(isTop ? st.pH3Top : st.pH3);
                sb.addText(bl.text);
            }
        } else if (bl.type === 'paragraph') {
            brk();
            sb.setParagraphAtts(st.pBody);
            emitRuns(sb, bl.runs, st);
        } else if (bl.type === 'list') {
            for (let idx = 0; idx < bl.items.length; idx++) {
                brk();
                sb.setParagraphAtts(st.pList);
                sb.setGlyphAtts(st.bold);
                sb.addText(bl.ordered ? `${idx + 1}. ` : '▪  ');
                emitRuns(sb, bl.items[idx].runs, st);
            }
        } else if (bl.type === 'callout') {
            brk();
            sb.setGlyphAtts(st.h3);
            sb.setParagraphAtts(st.pH3);
            if (bl.title) sb.addText(bl.title);
            for (const pRuns of bl.paragraphs) {
                brk();
                sb.setParagraphAtts(st.pBody);
                emitRuns(sb, pRuns, st);
            }
        }
    }
}

function addAtlasBanner(spread, x, y, w, titleText, subLabel) {
    addRect(spread, x, y, w, 92, colNavy, colBrass, 1.5);
    addRect(spread, x, y, 14, 92, colAmber);
    const sb = StoryBuilder.create();
    sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g = GlyphAtts.create(); if (fontHeading) g.font = fontHeading; g.height = 52; g.brushFill = FillDescriptor.createSolid(colWhite);
    sb.setGlyphAtts(g); sb.addText(titleText.toUpperCase());
    addFrame(spread, x + 36, y + 17, w - 380, 64, sb, 'Banner:' + titleText);

    if (subLabel) {
        const sbR = StoryBuilder.create();
        sbR.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const gr = GlyphAtts.create(); if (fontLabel) gr.font = fontLabel; gr.height = 23; gr.brushFill = FillDescriptor.createSolid(colAmber);
        const pr = ParagraphAtts.create(); pr.alignXType = ParagraphAlignXType.Right;
        sbR.setGlyphAtts(gr); sbR.setParagraphAtts(pr); sbR.addText(subLabel.toUpperCase());
        addFrame(spread, x + w - 360, y + 33, 332, 36, sbR, null);
    }
}

function addCalloutCard(spread, x, y, w, h, block, isCobalt = false, bodySz = 24.8) {
    const bg = isCobalt ? colCobaltBox : colBrassBox;
    const brd = isCobalt ? colCobalt : colBrass;
    addRect(spread, x, y, w, h, bg, brd, 1.5);
    addRect(spread, x, y, 12, h, brd);

    const sb = StoryBuilder.create();
    sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st = makeStyleSet(bodySz, 1.36, 10);
    const gT = GlyphAtts.create(); if (fontHeading) gT.font = fontHeading; gT.height = 32; gT.brushFill = FillDescriptor.createSolid(brd);
    const pT = ParagraphAtts.create(); pT.spaceAfter = 8; pT.relativeLeading = 1.18;
    sb.setGlyphAtts(gT); sb.setParagraphAtts(pT);
    sb.addText((block.title || 'Overview').toUpperCase());
    for (const pRuns of block.paragraphs) {
        sb.addParagraphBreak();
        sb.setParagraphAtts(st.pBody);
        emitRuns(sb, pRuns, st);
    }
    addFrame(spread, x + 34, y + 18, w - 64, h - 34, sb, 'Callout:' + block.title);
}

function addFolio(spread, pageRight, numStr) {
    const sb = StoryBuilder.create();
    sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g = GlyphAtts.create(); if (fontHeading) g.font = fontHeading; g.height = 26; g.brushFill = FillDescriptor.createSolid(colBrass);
    const p = ParagraphAtts.create(); p.alignXType = pageRight ? ParagraphAlignXType.Right : ParagraphAlignXType.Left;
    sb.setGlyphAtts(g); sb.setParagraphAtts(p);
    sb.addText(String(numStr));
    const x = pageRight ? (R_COL1_X + CONTENT_W - 120) : L_COL1_X;
    addFrame(spread, x, 3362, 120, 40, sb, null);
}

// MASTER SPREAD
const masterSpread = Array.from(new NodeChildrenOnly(doc.rootNode.handle, NodeChildType.MasterSpread, false))[0];
addImage(masterSpread, 0, 0, PW, PH, bmBgOrbits);
addRect(masterSpread, 0, 0, PW, PH, colVellumTint);
addImage(masterSpread, PW, 0, PW, PH, bmBgOrbits);
addRect(masterSpread, PW, 0, PW, PH, colVellumTint);

addRect(masterSpread, L_COL1_X, 152, CONTENT_W, 1.5, colRule);
addRect(masterSpread, L_COL1_X, 152, 140, 3, colBrass);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g = GlyphAtts.create(); if (fontLabel) g.font = fontLabel; g.height = 21; g.brushFill = FillDescriptor.createSolid(colSlate);
    sb.setGlyphAtts(g); sb.addText('CORSAIR ROLEPLAYING GAME');
    addFrame(masterSpread, L_COL1_X, 114, CONTENT_W, 30, sb, null);
}
addRect(masterSpread, L_COL1_X, 3342, CONTENT_W, 1.5, colRule);

addRect(masterSpread, R_COL1_X, 152, CONTENT_W, 1.5, colRule);
addRect(masterSpread, R_COL1_X + CONTENT_W - 140, 152, 140, 3, colCobalt);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g = GlyphAtts.create(); if (fontLabel) g.font = fontLabel; g.height = 21; g.brushFill = FillDescriptor.createSolid(colSlate);
    const p = ParagraphAtts.create(); p.alignXType = ParagraphAlignXType.Right;
    sb.setGlyphAtts(g); sb.setParagraphAtts(p); sb.addText('FRONT MATTER & SETTING PRIMER');
    addFrame(masterSpread, R_COL1_X, 114, CONTENT_W, 30, sb, null);
}
addRect(masterSpread, R_COL1_X, 3342, CONTENT_W, 1.5, colRule);

const spreads = Array.from(doc.spreads);

// ============================================================================
// SPREAD 0 (PAGE 1): COVER FRONTISPIECE
// ============================================================================
const sp0 = spreads[0];
doc.currentSpread = sp0;
addImage(sp0, 0, 0, PW, PH, bmBgSchematic);
addRect(sp0, 0, 0, PW, PH, RGBA8(251, 248, 240, 120));
addRect(sp0, 90, 90, PW - 180, PH - 180, null, colNavy, 3.0);
addRect(sp0, 108, 108, PW - 216, PH - 216, null, colBrass, 1.5);

addRect(sp0, 180, 210, PW - 360, 410, colNavy, colBrass, 2.5);
addRect(sp0, 180, 210, 18, 410, colAmber);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g1 = GlyphAtts.create(); if (fontDisplay) g1.font = fontDisplay; g1.height = 168; g1.characterSpacing = 0.06; g1.brushFill = FillDescriptor.createSolid(colWhite);
    sb.setGlyphAtts(g1); sb.addText('CORSAIR');
    addFrame(sp0, 236, 242, PW - 450, 200, sb, 'CoverTitle');

    const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g2 = GlyphAtts.create(); if (fontHeading) g2.font = fontHeading; g2.height = 42; g2.brushFill = FillDescriptor.createSolid(colAmber);
    sb2.setGlyphAtts(g2); sb2.addText('ROLEPLAYING GAME  •  FRONT MATTER & SETTING PRIMER');
    addFrame(sp0, 240, 456, PW - 460, 60, sb2, 'CoverSub');

    const sb3 = StoryBuilder.create(); sb3.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g3 = GlyphAtts.create(); if (fontBodyItalic) g3.font = fontBodyItalic; g3.height = 27; g3.brushFill = FillDescriptor.createSolid(RGBA8(203, 213, 225));
    sb3.setGlyphAtts(g3); sb3.addText('High-Stakes Frontier Adventure & Tactical Problem-Solving Across the Clockwork Heavens');
    addFrame(sp0, 240, 526, PW - 460, 55, sb3, 'CoverTagline');
}

addImage(sp0, (PW - 1520) / 2, 740, 1520, 1520, bmDiagOrbits);
addRect(sp0, 320, 2360, PW - 640, 390, colCardVellum, colBrass, 1.5);
addImageProportional(sp0, PW / 2 - 360, 2555, 290, 270, bmInsFlotilla);
addImageProportional(sp0, PW / 2 + 360, 2555, 290, 270, bmInsCorsairs);
addRect(sp0, PW / 2 - 1, 2410, 2, 290, colRule);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g = GlyphAtts.create(); if (fontLabel) g.font = fontLabel; g.height = 25; g.brushFill = FillDescriptor.createSolid(colNavy);
    const p = ParagraphAtts.create(); p.alignXType = ParagraphAlignXType.Centre; p.relativeLeading = 1.4;
    sb.setGlyphAtts(g); sb.setParagraphAtts(p);
    sb.addText('THE SKYLINE ACCORDS\nSOVEREIGN MOONS & THE FLOTILLA\nCHARTERED CORSAIR CELLS');
    addFrame(sp0, PW / 2 - 190, 2495, 380, 150, sb, 'CoverSeamText');
}

addRect(sp0, 180, 2910, PW - 360, 340, colNavy, colCobalt, 2.0);
addRect(sp0, 180, 2910, 18, 340, colCobalt);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g1 = GlyphAtts.create(); if (fontHeading) g1.font = fontHeading; g1.height = 42; g1.brushFill = FillDescriptor.createSolid(colAmber);
    const p1 = ParagraphAtts.create(); p1.spaceAfter = 12; p1.relativeLeading = 1.3;
    sb.setGlyphAtts(g1); sb.setParagraphAtts(p1);
    sb.addText('CORE RULEBOOK — EDITION 0.0.1');
    sb.addParagraphBreak();
    const g2 = GlyphAtts.create(); if (fontHeading) g2.font = fontHeading; g2.height = 32; g2.brushFill = FillDescriptor.createSolid(colWhite);
    sb.setGlyphAtts(g2);
    sb.addText('AUTHOR & LEAD DESIGNER: PÉTER CSISZÁR');
    sb.addParagraphBreak();
    const g3 = GlyphAtts.create(); if (fontBody) g3.font = fontBody; g3.height = 24; g3.brushFill = FillDescriptor.createSolid(RGBA8(180, 195, 215));
    sb.setGlyphAtts(g3);
    sb.addText('Published under Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)');
    addFrame(sp0, 236, 2958, PW - 450, 260, sb, 'CoverCredits');
}

// ============================================================================
// SPREAD 1 (PAGES 2–3): PREAMBLE & BALANCED MASTER TABLE OF CONTENTS
// ============================================================================
const sp1 = spreads[1];
doc.currentSpread = sp1;
const sec0 = BUNDLE.sections[0];
const preX = (PW - 1760) / 2;
addAtlasBanner(sp1, preX, 185, 1760, sec0.blocks[0].text, 'Author Preface');
addRect(sp1, preX, 305, 1760, 2995, colCardVellum, colRule, 1.5);
addRect(sp1, preX, 305, 10, 2995, colBrass);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st = makeStyleSet(28.5, 1.48, 22, 46, 36, 48, 36);
    appendAstBlocks(sb, sec0.blocks.slice(1), st);
    addFrame(sp1, preX + 54, 345, 1656, 2915, sb, 'P2_Preamble');
}
addFolio(sp1, false, '2');

addAtlasBanner(sp1, R_COL1_X, 185, CONTENT_W, 'Table of Contents', 'Master Book Architecture');
const partSubtitles = [
    'Author Preface, Game Introduction, Setting Primer & Corsair Mandate',
    'Foundational Resolution, Dice Pools, Pacing, Action Economy & Effects',
    'Operative Attributes, Harm, Lineages, Traits & Five MANTLE Chassis',
    'Close-Quarters Firefights, Personal Armory, Starships & Downtime Operations',
    'Corridors of the Sphere, Sovereign Colonies, Megacorporations & The Flotilla',
    'Tracks, Investigations, Adversaries, Exotic Hardware & The Forbidden Archives'
];
function drawTocCard(x, y, w, group, subtitle) {
    const headH = 108;
    const rowH = 84;
    const bodyH = group.items.length * rowH + 34;
    addRect(sp1, x, y, w, headH, colNavy);
    addRect(sp1, x, y, 10, headH, colAmber);
    {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const g1 = GlyphAtts.create(); if (fontHeading) g1.font = fontHeading; g1.height = 31; g1.brushFill = FillDescriptor.createSolid(colAmber);
        const p1 = ParagraphAtts.create(); p1.spaceAfter = 6; p1.relativeLeading = 1.2;
        sb.setGlyphAtts(g1); sb.setParagraphAtts(p1);
        sb.addText(group.part_title.toUpperCase());
        sb.addParagraphBreak();
        const g2 = GlyphAtts.create(); if (fontBodyItalic) g2.font = fontBodyItalic; g2.height = 21; g2.brushFill = FillDescriptor.createSolid(RGBA8(190, 205, 225));
        sb.setGlyphAtts(g2); sb.addText(subtitle);
        addFrame(sp1, x + 26, y + 16, w - 48, 82, sb, null);
    }
    addRect(sp1, x, y + headH, w, bodyH, colCardVellum, colRule, 1.5);
    {
        const sbL = StoryBuilder.create(); sbL.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const gL = GlyphAtts.create(); if (fontBodyBold) gL.font = fontBodyBold; gL.height = 26.5; gL.brushFill = FillDescriptor.createSolid(colBody);
        const pL = ParagraphAtts.create(); pL.relativeLeading = 1.38; pL.spaceAfter = 34;
        sbL.setGlyphAtts(gL); sbL.setParagraphAtts(pL);

        const sbP = StoryBuilder.create(); sbP.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        const gP = GlyphAtts.create(); if (fontHeading) gP.font = fontHeading; gP.height = 27.5; gP.brushFill = FillDescriptor.createSolid(colBrass);
        const pP = ParagraphAtts.create(); pP.relativeLeading = 1.33; pP.spaceAfter = 34; pP.alignXType = ParagraphAlignXType.Right;
        sbP.setGlyphAtts(gP); sbP.setParagraphAtts(pP);

        group.items.forEach((it, idx) => {
            if (idx > 0) { sbL.addParagraphBreak(); sbP.addParagraphBreak(); }
            sbL.addText('▪  ' + it.label);
            sbP.addText(it.page);
        });
        addFrame(sp1, x + 24, y + headH + 22, w - 115, bodyH - 26, sbL, 'TOC_' + group.part_title);
        addFrame(sp1, x + w - 88, y + headH + 22, 68, bodyH - 26, sbP, null);
    }
    return headH + bodyH;
}
let tyL = 310, tyR = 310;
for (let i = 0; i < 3; i++) tyL += drawTocCard(R_COL1_X, tyL, COL_W, BUNDLE.toc_groups[i], partSubtitles[i]) + 56;
// Fill remaining bottom space below Col 1 TOC with an Astrometric Seal Box so both TOC columns balance at y=3300!
const remL = 3300 - tyL;
if (remL > 320) {
    addRect(sp1, R_COL1_X, tyL, COL_W, remL, colBrassBox, colBrass, 1.5);
    addRect(sp1, R_COL1_X, tyL, 12, remL, colBrass);
    addImageProportional(sp1, R_COL1_X + 240, tyL + remL / 2, 340, remL - 80, bmInsCorsairs);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g1 = GlyphAtts.create(); if (fontHeading) g1.font = fontHeading; g1.height = 34; g1.brushFill = FillDescriptor.createSolid(colNavy);
    const p1 = ParagraphAtts.create(); p1.spaceAfter = 12; p1.relativeLeading = 1.25;
    sb.setGlyphAtts(g1); sb.setParagraphAtts(p1);
    sb.addText('FIVE PARTS • TWELVE CHAPTERS');
    sb.addParagraphBreak();
    const g2 = GlyphAtts.create(); if (fontBody) g2.font = fontBody; g2.height = 25; g2.brushFill = FillDescriptor.createSolid(colBody);
    const p2 = ParagraphAtts.create(); p2.relativeLeading = 1.42;
    sb.setGlyphAtts(g2); sb.setParagraphAtts(p2);
    sb.addText('Pages 2–7 cover the Front Matter and Setting Primer. Core Mechanics begin immediately following this primer, interleaved with four standalone narrative interludes across the Sphere.');
    addFrame(sp1, R_COL1_X + 440, tyL + (remL - 320) / 2, COL_W - 475, 340, sb, 'TOC_Note');
}
for (let i = 3; i < 6; i++) tyR += drawTocCard(R_COL2_X, tyR, COL_W, BUNDLE.toc_groups[i], partSubtitles[i]) + 56;
addFolio(sp1, true, '3');

// ============================================================================
// SPREAD 2 (PAGES 4–5): WELCOME TO CORSAIR (BALANCED ACROSS BOTH PAGES)
// ============================================================================
const sp2 = spreads[2];
doc.currentSpread = sp2;
const sec1 = BUNDLE.sections[1];

addAtlasBanner(sp2, L_COL1_X, 185, CONTENT_W, sec1.blocks[0].text, 'Game Overview');
addCalloutCard(sp2, L_COL1_X, 300, CONTENT_W, 435, sec1.blocks[1], false, 24.8);

{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st = makeStyleSet(26.8, 1.41, 14.5, 48, 38, 44, 34);
    appendAstBlocks(sb, sec1.blocks.slice(3, 19), st);
    addLinkedColumns(sp2, [
        { x: L_COL1_X, y: 770, w: COL_W, h: 2530 },
        { x: L_COL2_X, y: 770, w: COL_W, h: 2210 }
    ], sb, 'P4_WelcomeBody');
}
addRect(sp2, L_COL2_X, 3010, COL_W, 290, colCardVellum, colBrass, 1.5);
addImageProportional(sp2, L_COL2_X + COL_W / 2, 3132, 860, 210, bmDiagDice);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const g = GlyphAtts.create(); if (fontLabel) g.font = fontLabel; g.height = 22; g.brushFill = FillDescriptor.createSolid(colNavy);
    const p = ParagraphAtts.create(); p.alignXType = ParagraphAlignXType.Centre;
    sb.setGlyphAtts(g); sb.setParagraphAtts(p);
    sb.addText('D8 (DOWNGRADED)          •          D10 (PRIMARY POOL)          •          D12 (UPGRADED)');
    addFrame(sp2, L_COL2_X + 20, 3252, COL_W - 40, 38, sb, null);
}
addFolio(sp2, false, '4');

// Page 5: Principle of Narration + Explicit 2-Column Balanced Reader's Guide
addCalloutCard(sp2, R_COL1_X, 185, CONTENT_W, 240, sec1.blocks[19], true, 25.0);
{
    addRect(sp2, R_COL1_X, 456, CONTENT_W, 3, colBrass);
    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const gH = GlyphAtts.create(); if (fontHeading) gH.font = fontHeading; gH.height = 48; gH.brushFill = FillDescriptor.createSolid(colNavy);
    sbH.setGlyphAtts(gH); sbH.addText(sec1.blocks[21].text.toUpperCase());
    addFrame(sp2, R_COL1_X, 474, CONTENT_W, 62, sbH, 'P5_GuideH2');

    const sbLead = StoryBuilder.create(); sbLead.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const stL = makeStyleSet(26.5, 1.40, 12);
    appendAstBlocks(sbLead, [sec1.blocks[22]], stL);
    addFrame(sp2, R_COL1_X, 544, CONTENT_W, 100, sbLead, 'P5_GuideLead');
}
// Page 5 Col 1: Parts I & II (blocks 23..28) + Orbital Astrolabe Plate below so Col 1 & Col 2 finish flush!
{
    const sb1 = StoryBuilder.create(); sb1.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st1 = makeStyleSet(28.0, 1.44, 16, 46, 40, 48, 44);
    appendAstBlocks(sb1, sec1.blocks.slice(23, 29), st1);
    addFrame(sp2, R_COL1_X, 665, COL_W, 1740, sb1, 'P5_GuideCol1');

    addRect(sp2, R_COL1_X, 2435, COL_W, 865, colCardVellum, colCobalt, 1.5);
    addRect(sp2, R_COL1_X, 2435, COL_W, 54, colNavy);
    const sbCap = StoryBuilder.create(); sbCap.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const gC = GlyphAtts.create(); if (fontLabel) gC.font = fontLabel; gC.height = 23; gC.brushFill = FillDescriptor.createSolid(colAmber);
    const pC = ParagraphAtts.create(); pC.alignXType = ParagraphAlignXType.Centre;
    sbCap.setGlyphAtts(gC); sbCap.setParagraphAtts(pC);
    sbCap.addText('CO-ORBITAL GAS GIANTS & BINARY HABITABLE MOONS');
    addFrame(sp2, R_COL1_X + 20, 2448, COL_W - 40, 34, sbCap, null);
    addImageProportional(sp2, R_COL1_X + COL_W / 2, 2895, 760, 760, bmDiagOrbits);
}
// Page 5 Col 2: Parts III, IV & V (blocks 29..37)
{
    const sb2 = StoryBuilder.create(); sb2.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st2 = makeStyleSet(27.5, 1.43, 15.5, 46, 40, 48, 44);
    appendAstBlocks(sb2, sec1.blocks.slice(29), st2);
    addFrame(sp2, R_COL2_X, 665, COL_W, 2635, sb2, 'P5_GuideCol2');
}
addFolio(sp2, true, '5');

// ============================================================================
// SPREAD 3 (PAGES 6–7): WELCOME TO THE SPHERE (P6) & CORSAIRS OF THE SPHERE (P7)
// ============================================================================
const sp3 = spreads[3];
doc.currentSpread = sp3;
const sec2 = BUNDLE.sections[2];
const sec3 = BUNDLE.sections[3];

// Page 6 (Left): Complete 03_welcome_to_the_sphere.md (1,018 words)
addAtlasBanner(sp3, L_COL1_X, 185, CONTENT_W, sec2.blocks[0].text, 'Celestial Primer');
addCalloutCard(sp3, L_COL1_X, 296, CONTENT_W, 455, sec2.blocks[1], false, 24.5);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st = makeStyleSet(25.2, 1.38, 12.5, 42, 34, 34, 26);
    appendAstBlocks(sb, sec2.blocks.slice(3), st);
    addLinkedColumns(sp3, [
        { x: L_COL1_X, y: 782, w: COL_W, h: 2523 },
        { x: L_COL2_X, y: 782, w: COL_W, h: 2523 }
    ], sb, 'P6_SphereBody');
}
addFolio(sp3, false, '6');

// Page 7 (Right): Complete 04_the_corsairs_of_the_sphere.md (938 words)
addAtlasBanner(sp3, R_COL1_X, 185, CONTENT_W, sec3.blocks[0].text, 'Charter & Organization');

// Dual-Crest Lead Box hosting blocks 1..2
addRect(sp3, R_COL1_X, 296, CONTENT_W, 250, colCobaltBox, colCobalt, 1.5);
addRect(sp3, R_COL1_X, 296, 12, 250, colCobalt);
addImageProportional(sp3, R_COL1_X + 145, 421, 200, 195, bmInsFlotilla);
addImageProportional(sp3, R_COL1_X + CONTENT_W - 145, 421, 200, 195, bmInsCorsairs);
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st = makeStyleSet(25.0, 1.37, 12);
    appendAstBlocks(sb, sec3.blocks.slice(1, 3), st);
    addFrame(sp3, R_COL1_X + 270, 320, CONTENT_W - 540, 210, sb, 'P7_CorsairsDeck');
}
{
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const st = makeStyleSet(24.6, 1.36, 11.5, 40, 32, 30, 22);
    appendAstBlocks(sb, sec3.blocks.slice(3), st);
    addLinkedColumns(sp3, [
        { x: R_COL1_X, y: 578, w: COL_W, h: 2727 },
        { x: R_COL2_X, y: 578, w: COL_W, h: 2727 }
    ], sb, 'P7_CorsairsBody');
}
addFolio(sp3, true, '7');

let overflowCount = 0;
for (const tf of trackedFrames) {
    const ov = tf.node.textFrameInterface.textFlow.getOverflowInfo();
    const st = ov.state.toString();
    if (st !== 'None' && st !== 'Safe') {
        console.log('OVERFLOW_DETECTED:', tf.label, st);
        overflowCount++;
    }
}
console.log('TOTAL_OVERFLOWS=' + overflowCount);

const savePath = Application.userDesktopPath + '/00_Front_Matter_Design_01_Archival_Atlas.afpub';
console.log('SESSION_UUID=' + doc.sessionUuid);
doc.saveAs(savePath);
console.log('SAVED=' + savePath);
