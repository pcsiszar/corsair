// ============================================================================
// CORSAIR STYLE SPECIMEN L — "CORSAIR HULL & DATAPAD" (PRINT-SCALE TYPOGRAPHY)
// Goldman Bold Unified H1–H4 (Optically Centered on Blue & Blaze Banners)
// Standard Print TTRPG Type Scale (~9.5–10 pt Body) + Lean Hardware Anchors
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

for (const d of Array.from(Document.all)) {
    try { d.close(); } catch (e) {}
}

const assetsDir    = Application.userDesktopPath + '/corsair_generated_assets';
const bmBgSphere   = Bitmap.loadFromFile(assetsDir + '/bg_sphere.jpg');
const bmStar       = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');
const bmChapterNum = Bitmap.loadFromFile(assetsDir + '/chapters/chapter_01.png');
const bmBannerHull = Bitmap.loadFromFile(assetsDir + '/banner_spaceship_hull.png');
const bmCallout    = Bitmap.loadFromFile(assetsDir + '/panel_hull_breach_callout.png');
const bmDatapad    = Bitmap.loadFromFile(assetsDir + '/panel_rugged_datapad.png');
const bmGM         = Bitmap.loadFromFile(assetsDir + '/panel_bulkhead_gm.png');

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

const fontHeroBold    = resolveFontByName('Goldman', true);          // Goldman Bold (capHeight = 588/1000)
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
    throw new Error('Missing required font family for Specimen L');
}

const colGlacier    = RGBA8(238, 243, 249);
const colSphereVeil = RGBA8(242, 247, 253, 145);
const colWhite      = RGBA8(255, 255, 255);
const colCardGlass  = RGBA8(255, 255, 255, 232);
const colIceTint    = RGBA8(228, 238, 249, 234);
const colHull       = RGBA8(11, 25, 46);
const colBodyInk    = RGBA8(23, 37, 59);
const colCobalt     = RGBA8(0, 91, 181);
const colCerulean   = RGBA8(2, 132, 199);
const colSkyBright  = RGBA8(56, 189, 248);
const colOrange     = RGBA8(242, 92, 5);
const colOrangeDeep = RGBA8(198, 65, 0);
const colSlate      = RGBA8(84, 102, 128);
const colBorder     = RGBA8(178, 198, 222);

const opts = NewDocumentOptions.createDefault();
opts.width = 210; opts.height = 297; opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB; opts.format = RasterFormat.RGBA8;
opts.isFacing = false; opts.isMultiPage = false; opts.pageCount = 1;
opts.createMaster = false; opts.marginsEnabled = true;
opts.margins = new LTRB(16, 16, 16, 16);
const doc = Document.createFromOptions(opts);

const PW = 2480.31, PH = 3507.87;
const COL1_X = 160.0, COL_W = 1045.0, COL_GAP = 70.0, COL2_X = 1275.0, CONTENT_W = 2160.0;

const spread = Array.from(doc.spreads)[0];
doc.currentSpread = spread;
const trackedFrames = [];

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

function addImage(x, y, w, h, bm) {
    const imgDef = ImageNodeDefinition.create(RasterFormat.RGBA8);
    imgDef.bitmap = bm;
    imgDef.transform = Transform.createScale(w / bm.width, h / bm.height).translate(x, y);
    doc.addNode(imgDef, spread);
    return spread.lastChild;
}

function addRect(x, y, w, h, fillOrDesc, strokeCol = null, strokeW = 0) {
    const s = Shape.create(ShapeType.Rectangle);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    const fill = toFillDesc(fillOrDesc);
    const stroke = strokeCol ? FillDescriptor.createSolid(strokeCol) : null;
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), fill, stroke, strokeCol ? strokeW : null, null), spread);
    return spread.lastChild;
}

function addChamferRect(x, y, w, h, fillOrDesc, cutTR = 12) {
    const s = Shape.create(ShapeType.Rectangle);
    s.useSingleRadius = false;
    s.setAbsoluteSizes(true, w, h);
    s.topLeft.cornerType = ShapeCornerType.None;
    s.bottomLeft.cornerType = ShapeCornerType.None;
    s.bottomRight.cornerType = ShapeCornerType.None;
    s.topRight.cornerType = ShapeCornerType.Straight;
    s.topRight.setRadius(cutTR, w, h);
    doc.addNode(ShapeNodeDefinition.create(s, new Rectangle(x, y, w, h), toFillDesc(fillOrDesc), null, null, null), spread);
    return spread.lastChild;
}

function addFrame(x, y, w, h, sb, label) {
    doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x, y, width: w, height: h }, sb), spread);
    const node = spread.lastChild;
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

// Optical vertical centering helper for ALL-CAPS Goldman Bold (verified visually against Affinity FrameText baseline)
function goldmanCenterY(boxY, visH, fontSize) {
    return boxY + Math.round(visH / 2 - fontSize * 0.24);
}

// H1/H2: White Goldman Bold optically centered on Deep-Hull-to-Cobalt Blue Banner + Blaze Orange rule
function addH2Banner(x, y, w, title, label, h = 76, fontSize = 35) {
    const ruleH = 4.0;
    const grad = makeLinearGrad(x, y, w, h, colHull, colCobalt);
    const bar = addRect(x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.18, 16.0, 8.0, -0.85);
    addRect(x, y + h - ruleH, w, ruleH, colOrange);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.025));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(x + 22, goldmanCenterY(y, h - ruleH, fontSize), w - 44, Math.ceil(fontSize * 1.25), sb, label);
}

// H3: White Goldman Bold optically centered on Re-Entry Blaze Orange Banner + Deep Hull rule
function addH3BlazeBanner(x, y, w, title, label, h = 60, fontSize = 28) {
    const ruleH = 3.5;
    const grad = makeLinearGrad(x, y, w, h, colOrange, colOrangeDeep);
    const bar = addRect(x, y, w, h, grad);
    applyDropShadow(bar, colHull, 0.14, 12.0, 6.0, -0.85);
    addRect(x, y + h - ruleH, w, ruleH, colHull);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.025));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(x + 18, goldmanCenterY(y, h - ruleH, fontSize), w - 36, Math.ceil(fontSize * 1.25), sb, label);
}

// H4: White Goldman Bold optically centered on Compact Chamfered Blaze Orange Tag
function addH4BlazeTag(x, y, tagW, title, label, h = 46, fontSize = 23) {
    const ruleH = 2.5;
    const grad = makeLinearGrad(x, y, tagW, h, colOrangeDeep, colOrange);
    const tag = addChamferRect(x, y, tagW, h, grad, 11);
    applyDropShadow(tag, colHull, 0.12, 8.0, 4.0, -0.85);
    addRect(x, y + h - ruleH, tagW, ruleH, colHull);
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, fontSize, colWhite, 0.03));
    sb.setParagraphAtts(mkP(0, 0, 1.05));
    sb.addText(title);
    addFrame(x + 16, goldmanCenterY(y, h - ruleH, fontSize), tagW - 32, Math.ceil(fontSize * 1.25), sb, label);
}

// 1. Background: Uniform Cover-Scaled bg_sphere.jpg + Soft Glacier Veil + Clean Top/Bottom Trim
{
    const bgScale = Math.max(PW / bmBgSphere.width, PH / bmBgSphere.height);
    const bgW = bmBgSphere.width * bgScale;
    const bgH = bmBgSphere.height * bgScale;
    addImage((PW - bgW) / 2, (PH - bgH) / 2, bgW, bgH, bmBgSphere);
}
addRect(0, 0, PW, PH, colSphereVeil);

addRect(0, 0, PW, 10, colCobalt);
addRect(0, 10, PW, 5, colOrange);

addRect(0, PH - 15, PW, 5, colOrange);
addRect(0, PH - 10, PW, 10, colCobalt);

// 2. Running Header (y = 82)
{
    const sbL = StoryBuilder.create(); sbL.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbL.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
    sbL.addText('CORSAIR ROLEPLAYING GAME');
    addFrame(COL1_X, 82, 950, 36, sbL, 'HeaderLeft');

    const sbR = StoryBuilder.create(); sbR.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbR.setGlyphAtts(mkG(fontDisplaySemi, 23, colOrangeDeep, 0.05));
    sbR.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
    sbR.addText('SPECIMEN L — CORSAIR HULL & DATAPAD');
    addFrame(COL1_X + CONTENT_W - 1150, 82, 1150, 36, sbR, 'HeaderRight');

    addRect(COL1_X, 130, CONTENT_W, 2.0, colBorder);
    addRect(COL1_X, 129, 180, 4.0, colOrange);
}

// 3. HERO ANCHOR 1 (H1): Battle-Scarred Spaceship Hull Banner + Winged Corsair Star + Optically Centered Goldman Bold (y = 156, h = 228)
{
    const banY = 156, banH = 228;
    const bNode = addImage(COL1_X, banY, CONTENT_W, banH, bmBannerHull);
    applyDropShadow(bNode, colHull, 0.26, 28.0, 14.0, -0.85);

    const starH = 164;
    const starW = Math.round(starH * (bmStar.width / bmStar.height));
    const starNode = addImage(COL1_X + 76, banY + Math.round((banH - starH) / 2), starW, starH, bmStar);
    applyDropShadow(starNode, RGBA8(0, 0, 0), 0.40, 12.0, 5.0, -0.85);

    const numH = 128;
    const numW = Math.round(numH * (bmChapterNum.width / bmChapterNum.height));
    const numX = COL1_X + 104 + starW;
    const numNode = addImage(numX, banY + Math.round((banH - numH) / 2), numW, numH, bmChapterNum);
    applyDropShadow(numNode, RGBA8(0, 0, 0), 0.45, 10.0, 4.0, -0.85);

    addRect(numX + numW + 26, banY + 50, 2.5, 128, colCerulean);

    // Visually centered title + subtitle block inside banner
    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 66, colWhite, 0.02));
    sb.setParagraphAtts(mkP(0, 10, 1.05));
    sb.addText('CORE MECHANICS');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontDisplaySemi, 25, colSkyBright, 0.06));
    sb.setParagraphAtts(mkP(0, 0, 1.15));
    sb.addText('TESTS, DICE POOLS & ACTION ECONOMY');
    addFrame(numX + numW + 58, banY + 68, CONTENT_W - (numX + numW + 58 - COL1_X) - 120, 130, sb, 'Banner_Title');
}

// ============================================================================
// LEFT COLUMN (COL1_X = 160) — Print-Scale Prose + Blue H2 + Blaze H3/H4 + Hull Callout
// ============================================================================

addH2Banner(COL1_X, 418, COL_W, 'THE RESOLUTION ENGINE', 'Left_H2');

{
    const gReg  = mkG(fontBody, 33.5, colBodyInk);
    const gBold = mkG(fontBodyBold, 33.5, colHull);
    const gItal = mkG(fontBodyItal, 34.5, colBodyInk);
    const gMono = mkG(fontMonoBold, 29.5, colOrangeDeep);
    const pBody = mkP(0, 16, 1.38);

    const sbTop = StoryBuilder.create(); sbTop.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbTop.setParagraphAtts(pBody);
    sbTop.setGlyphAtts(gReg); sbTop.addText('When an operative attempts a risky or contested action, assemble a pool of ');
    sbTop.setGlyphAtts(gBold); sbTop.addText('ten-sided dice (d10)');
    sbTop.setGlyphAtts(gReg); sbTop.addText(' equal to your Attribute Pair. Every die showing ');
    sbTop.setGlyphAtts(gMono); sbTop.addText('8+');
    sbTop.setGlyphAtts(gReg); sbTop.addText(' scores one ');
    sbTop.setGlyphAtts(gBold); sbTop.addText('Hit');
    sbTop.setGlyphAtts(gReg); sbTop.addText(', measuring both success and margin.');
    sbTop.addParagraphBreak();

    sbTop.setParagraphAtts(mkP(0, 0, 1.38));
    sbTop.setGlyphAtts(gReg); sbTop.addText('Routine tasks never require a roll. ');
    sbTop.setGlyphAtts(gItal); sbTop.addText('Only when pressure, opposition, or physical friction makes failure meaningful');
    sbTop.setGlyphAtts(gReg); sbTop.addText(' do the dice hit the table to determine the cost and outcome.');
    addFrame(COL1_X, 514, COL_W, 355, sbTop, 'Left_ProseTop');

    // H3 Blaze Orange Banner
    addH3BlazeBanner(COL1_X, 886, COL_W, 'DICE POOL MODIFIERS', 'Left_H3');

    const pList = mkP(0, 10, 1.34);
    const sbBul = StoryBuilder.create(); sbBul.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const bullets = [
        ['Standard Pool: ', 'Roll d10s. Results of 8, 9, or 10 count as Hits.'],
        ['Upgrade: ', 'Step one die up from d10 to d12, raising Hit odds.'],
        ['Downgrade: ', 'Step one die down from d10 to d8 under adverse strain.']
    ];
    bullets.forEach(([lead, rest], idx) => {
        sbBul.setParagraphAtts(idx === bullets.length - 1 ? mkP(0, 0, 1.34) : pList);
        sbBul.setGlyphAtts(mkG(fontBodyBold, 31, colOrange)); sbBul.addText('◈  ');
        sbBul.setGlyphAtts(mkG(fontBodyBold, 32.5, colHull)); sbBul.addText(lead);
        sbBul.setGlyphAtts(mkG(fontBody, 32.5, colBodyInk)); sbBul.addText(rest);
        if (idx < bullets.length - 1) sbBul.addParagraphBreak();
    });
    addFrame(COL1_X, 964, COL_W, 270, sbBul, 'Left_Bullets');

    // H4 Compact Chamfered Blaze Orange Tag
    addH4BlazeTag(COL1_X, 1218, 480, 'RESOLUTION SEQUENCE', 'Left_H4');

    const sbSteps = StoryBuilder.create(); sbSteps.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const steps = [
        ['Declare Intent: ', 'State the physical action and narrative goal.'],
        ['Assemble Pool: ', 'Combine Attribute Pair dice and apply Upgrades.'],
        ['Spend Hits: ', 'Meet the threshold and trigger Effects or Gambits.']
    ];
    steps.forEach(([lead, rest], idx) => {
        sbSteps.setParagraphAtts(idx === steps.length - 1 ? mkP(0, 0, 1.34) : pList);
        sbSteps.setGlyphAtts(mkG(fontMonoBold, 29, colCobalt)); sbSteps.addText(`0${idx + 1}. `);
        sbSteps.setGlyphAtts(mkG(fontBodyBold, 32.5, colHull)); sbSteps.addText(lead);
        sbSteps.setGlyphAtts(mkG(fontBody, 32.5, colBodyInk)); sbSteps.addText(rest);
        if (idx < steps.length - 1) sbSteps.addParagraphBreak();
    });
    addFrame(COL1_X, 1280, COL_W, 275, sbSteps, 'Left_Steps');
}

// HERO ANCHOR 2: Lean Battle-Scarred Hull Bulkhead Callout (1045 x 355)
{
    const boxY = 1602, boxH = 355;
    const callNode = addImage(COL1_X, boxY, COL_W, boxH, bmCallout);
    applyDropShadow(callNode, colHull, 0.24, 24.0, 12.0, -0.85);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 26, colOrange, 0.03));
    sb.setParagraphAtts(mkP(0, 10, 1.15));
    sb.addText('THE PRINCIPLE OF NARRATION');
    sb.addParagraphBreak();

    sb.setGlyphAtts(mkG(fontBody, 29.5, colWhite));
    sb.setParagraphAtts(mkP(0, 10, 1.33));
    sb.addText('Dice never roll in a vacuum. A test represents physical friction: boots catching on grated decking or thruster gimbals fighting reaction torque.');
    sb.addParagraphBreak();
    sb.setParagraphAtts(mkP(0, 0, 1.33));
    sb.addText('Always establish what your operative physically does before rolling.');
    addFrame(COL1_X + 70, boxY + 46, COL_W - 144, boxH - 88, sb, 'Left_Callout');
}

// Open Type, Palette & Hardware Spec Block (y = 2002)
{
    const spY = 2002;
    addRect(COL1_X, spY, COL_W, 2.0, colCobalt);
    addRect(COL1_X, spY, 10, 560, colCobalt);

    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbH.setGlyphAtts(mkG(fontDisplayBold, 25, colHull, 0.05));
    sbH.addText('SPECIMEN L — TYPE, ICONOGRAPHY & HARDWARE');
    addFrame(COL1_X + 28, spY + 14, COL_W - 40, 38, sbH, 'Left_TypoHead');
    addRect(COL1_X + 28, spY + 60, COL_W - 28, 1.5, colBorder);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const rows = [
        ['H1–H2 Banners: ', 'Goldman Bold + Blaze Numerals (00–15)'],
        ['H3–H4 Banners: ', 'Goldman Bold (28 / 23 px, Blaze)'],
        ['Body Prose: ', 'Bahnschrift Reg / Bold (33.5 px)'],
        ['Iconography: ', 'Winged Split Corsair Star Emblem'],
        ['Field Hardware: ', 'Lean Hulls, Datapad & Bullet Scars']
    ];
    rows.forEach(([k, v], i) => {
        sb.setParagraphAtts(mkP(0, i === rows.length - 1 ? 0 : 12, 1.32));
        sb.setGlyphAtts(mkG(fontBodyBold, 26.5, colCobalt)); sb.addText(k);
        sb.setGlyphAtts(mkG(fontMono, 22, colBodyInk)); sb.addText(v);
        if (i < rows.length - 1) sb.addParagraphBreak();
    });
    addFrame(COL1_X + 28, spY + 78, COL_W - 40, 340, sb, 'Left_TypoBody');

    const swatches = [
        [colGlacier,  'GLACIER',  colHull],
        [colCobalt,   'COBALT',   colWhite],
        [colCerulean, 'CERULEAN', colWhite],
        [colOrange,   'BLAZE',    colWhite],
        [colHull,     'HULL',     colSkyBright]
    ];
    const swW = (COL_W - 28 - 4 * 16) / 5;
    swatches.forEach(([sc, name, tc], idx) => {
        const sx = COL1_X + 28 + idx * (swW + 16);
        const sy = spY + 444;
        addRect(sx, sy, swW, 114, sc, colBorder, 1.5);
        const sbS = StoryBuilder.create(); sbS.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbS.setGlyphAtts(mkG(fontDisplaySemi, 21, tc, 0.05));
        sbS.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Centre));
        sbS.addText(name);
        addFrame(sx + 4, sy + 42, swW - 8, 34, sbS, null);
    });
}

// Open Editorial Pull-Quote in Goldman Bold (y = 2612)
{
    const pqY = 2612, pqH = 186;
    addRect(COL1_X, pqY, 14, pqH, colOrange);
    addRect(COL1_X + 26, pqY, COL_W - 26, 2.0, colBorder);
    addRect(COL1_X + 26, pqY + pqH - 2, COL_W - 26, 2.0, colBorder);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 36, colHull, 0.02));
    sb.setParagraphAtts(mkP(0, 12, 1.15));
    sb.addText('HARD BURNS. COLD VACUUM.');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontHeroBold, 36, colOrangeDeep, 0.02));
    sb.addText('ZERO SECOND CHANCES.');
    addFrame(COL1_X + 42, pqY + 34, COL_W - 56, 130, sb, 'Left_Tagline');
}

// ============================================================================
// RIGHT COLUMN (COL2_X = 1275) — Blue H2 + Table + Blaze H3 + Datapad + GM
// ============================================================================

addH2Banner(COL2_X, 418, COL_W, 'DICE & MODIFIER TABLE', 'Right_H2');

{
    const tx = COL2_X, ty = 514;
    const colWidths = [265, 135, 155, 490];
    const rowH = 92;
    const headers = ['TIER', 'DIE', 'HIT', 'ROLE'];
    const data = [
        ['Downgraded', 'd8',  '8+',   'Adverse strain or penalty'],
        ['Standard',   'd10', '8+',   'Primary resolution pool'],
        ['Upgraded',   'd12', '8+',   'Trained edge or advantage'],
        ['Action',     'AP',  '3/rd', 'Moment-to-moment budget']
    ];

    const shadowBase = addRect(tx, ty, COL_W, rowH * 5, colWhite);
    applyDropShadow(shadowBase, colHull, 0.18, 24.0, 12.0, -0.85);

    const tblGrad = makeLinearGrad(tx, ty, COL_W, rowH, colHull, colCobalt);
    addRect(tx, ty, COL_W, rowH, tblGrad);
    let cx = tx;
    for (let c = 0; c < 4; c++) {
        const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sb.setGlyphAtts(mkG(fontDisplayBold, 26, colWhite, 0.05));
        sb.setParagraphAtts(mkP(0, 0, 1.2, c === 1 || c === 2 ? ParagraphAlignXType.Centre : ParagraphAlignXType.Left));
        sb.addText(headers[c]);
        addFrame(cx + 16, ty + 28, colWidths[c] - 32, 38, sb, null);
        cx += colWidths[c];
    }

    for (let r = 0; r < data.length; r++) {
        const ry = ty + rowH * (r + 1);
        const bg = r % 2 === 0 ? colCardGlass : colIceTint;
        addRect(tx, ry, COL_W, rowH, bg, colBorder, 1.0);
        cx = tx;
        for (let c = 0; c < 4; c++) {
            const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
            const isMono = (c === 1 || c === 2);
            const g = isMono
                ? mkG(fontMonoBold, 27.5, c === 1 ? colCobalt : colOrangeDeep)
                : mkG(c === 0 ? fontBodyBold : fontBody, 29.5, colBodyInk);
            sb.setGlyphAtts(g);
            sb.setParagraphAtts(mkP(0, 0, 1.2, isMono ? ParagraphAlignXType.Centre : ParagraphAlignXType.Left));
            sb.addText(data[r][c]);
            addFrame(cx + 16, ry + 26, colWidths[c] - 32, 42, sb, null);
            cx += colWidths[c];
        }
    }
    addRect(tx, ty + rowH - 2, COL_W, 4.0, colOrange);
    addRect(tx, ty, COL_W, rowH * 5, null, colCobalt, 2.0);
}

// H3 Blaze Orange Banner
addH3BlazeBanner(COL2_X, 1006, COL_W, 'SIDEBAR & EXAMPLE TREATMENT', 'Right_H3');

// HERO ANCHOR 3: Sleek Ruggedized Crew Field Datapad (1045 x 435)
{
    const exY = 1086, exH = 435;
    const exNode = addImage(COL2_X, exY, COL_W, exH, bmDatapad);
    applyDropShadow(exNode, colHull, 0.20, 24.0, 12.0, -0.85);

    const safeX = COL2_X + 76;
    const safeW = COL_W - 152;
    const headY = exY + 54;

    const sbHead = StoryBuilder.create(); sbHead.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbHead.setGlyphAtts(mkG(fontHeroBold, 26, colCobalt, 0.03));
    sbHead.addText('EXAMPLE: BREACHING AN AIRLOCK');
    addFrame(safeX, headY, safeW, 42, sbHead, 'Right_ExHead');

    addRect(safeX, headY + 46, safeW, 1.8, colBorder);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const gInk  = mkG(fontBody, 31, colBodyInk);
    const gKey  = mkG(fontBodyBold, 31, colOrangeDeep);
    const gDice = mkG(fontMonoBold, 27.5, colCobalt);
    sb.setParagraphAtts(mkP(0, 14, 1.36));
    sb.setGlyphAtts(gInk);  sb.addText('Vera jams a pry-bar into a corroded bulkhead seal under zero-gravity recoil. Her GM calls for a ');
    sb.setGlyphAtts(gKey);  sb.addText('Simple Test');
    sb.setGlyphAtts(gInk);  sb.addText(' against Threshold 2.');
    sb.addParagraphBreak();

    sb.setParagraphAtts(mkP(0, 0, 1.36));
    sb.setGlyphAtts(gInk);  sb.addText('Rolling ');
    sb.setGlyphAtts(gDice); sb.addText('4d10 + 1d12');
    sb.setGlyphAtts(gInk);  sb.addText(', she scores ');
    sb.setGlyphAtts(gDice); sb.addText('8, 9, 11');
    sb.setGlyphAtts(gInk);  sb.addText(' — three Hits. The latch snaps open cleanly with one spare Hit to muffle the clang.');
    addFrame(safeX, headY + 64, safeW, exH - 156, sb, 'Right_ExBody');
}

// HERO ANCHOR 4: Lean Weathered Engineering Bulkhead GM Placard (1045 x 315)
{
    const gmY = 1554, gmH = 315;
    const gmNode = addImage(COL2_X, gmY, COL_W, gmH, bmGM);
    applyDropShadow(gmNode, colHull, 0.18, 22.0, 11.0, -0.85);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sb.setGlyphAtts(mkG(fontHeroBold, 25.5, colOrangeDeep, 0.03));
    sb.setParagraphAtts(mkP(0, 12, 1.16));
    sb.addText('GM NOTE: PACING & FRICTION');
    sb.addParagraphBreak();
    sb.setGlyphAtts(mkG(fontBodySemi, 30.5, colBodyInk));
    sb.setParagraphAtts(mkP(0, 0, 1.34));
    sb.addText('Reserve Upgrades for genuine preparation or specialized tools. When the crew faces vacuum, heat, or tight deadlines, Downgrades keep tension visible on the table.');
    addFrame(COL2_X + 76, gmY + 50, COL_W - 152, gmH - 94, sb, 'Right_OrangeGM');
}

// Open Header & Type Scale Showcase (Optically centered H1–H4 + Print-Scale Body & Code)
{
    const scY = 1916, scH = 770;
    addRect(COL2_X, scY, COL_W, 2.0, colCobalt);
    addRect(COL2_X, scY, 10, scH, colCobalt);

    const sbH = StoryBuilder.create(); sbH.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbH.setGlyphAtts(mkG(fontDisplayBold, 25, colHull, 0.05));
    sbH.addText('HEADER & TYPE SCALE SPECIMEN');
    addFrame(COL2_X + 28, scY + 14, COL_W - 40, 38, sbH, 'Right_ScaleHead');
    addRect(COL2_X + 28, scY + 60, COL_W - 28, 1.5, colBorder);

    const sx = COL2_X + 28, sw = COL_W - 28;
    const addMeta = (my, txt) => {
        const sbM = StoryBuilder.create(); sbM.setToFrameTextDefaultStyle(doc.dpi, doc.format);
        sbM.setGlyphAtts(mkG(fontMono, 21.5, colSlate));
        sbM.addText(txt);
        addFrame(sx, my, sw, 30, sbM, null);
    };

    addMeta(scY + 74, '48 px Goldman Bold — White on Blue H1 Banner');
    addH2Banner(sx, scY + 106, sw, 'H1 CHAPTER OPENER', 'Scale_H1', 86, 46);

    addMeta(scY + 210, '35 px Goldman Bold — White on Blue H2 Banner');
    addH2Banner(sx, scY + 242, sw, 'H2 MAJOR SECTION', 'Scale_H2', 72, 34);

    addMeta(scY + 332, '28 px Goldman Bold — White on Blaze Orange H3 Banner');
    addH3BlazeBanner(sx, scY + 364, sw, 'H3 SUBCHAPTER TITLE', 'Scale_H3', 58, 28);

    addMeta(scY + 440, '23 px Goldman Bold — White on Compact Blaze H4 Tag');
    addH4BlazeTag(sx, scY + 472, 460, 'H4 MINOR SUBHEAD', 'Scale_H4', 46, 23);

    const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    const items = [
        [fontBody,     33.5, colBodyInk, 'Body Copy Specimen', '33.5 px Bahnschrift Regular (1.38x)'],
        [fontMonoBold, 29.5, colCobalt,  'CODE / 3d10 + 1d12', '29.5 px Consolas Bold']
    ];
    items.forEach(([fn, sz, col, sample, meta], idx) => {
        sb.setGlyphAtts(mkG(fontMono, 21.5, colSlate));
        sb.setParagraphAtts(mkP(idx === 0 ? 0 : 26, 6, 1.18));
        sb.addText(meta);
        sb.addParagraphBreak();
        sb.setGlyphAtts(mkG(fn, sz, col));
        sb.setParagraphAtts(mkP(0, 0, 1.12));
        sb.addText(sample);
        if (idx < items.length - 1) sb.addParagraphBreak();
    });
    addFrame(sx, scY + 542, sw, scH - 552, sb, 'Right_ScaleBody');
}

// 4. Running Footer (y = 3330) with Miniature Corsair Star Emblem
{
    addRect(COL1_X, 3330, CONTENT_W, 2.0, colBorder);
    const fStarH = 44;
    const fStarW = Math.round(fStarH * (bmStar.width / bmStar.height));
    addImage(COL1_X, 3342, fStarW, fStarH, bmStar);

    const sbL = StoryBuilder.create(); sbL.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbL.setGlyphAtts(mkG(fontDisplaySemi, 23, colCobalt, 0.05));
    sbL.addText('SPECIMEN L — CORSAIR HULL & DATAPAD');
    addFrame(COL1_X + fStarW + 16, 3350, 950, 36, sbL, 'FooterLeft');

    const sbR = StoryBuilder.create(); sbR.setToFrameTextDefaultStyle(doc.dpi, doc.format);
    sbR.setGlyphAtts(mkG(fontHeroBold, 31, colOrange, 0.05));
    sbR.setParagraphAtts(mkP(0, 0, 1.2, ParagraphAlignXType.Right));
    sbR.addText('01');
    addFrame(COL1_X + CONTENT_W - 140, 3346, 140, 44, sbR, 'FooterPage');
}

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

const savePath = Application.userDesktopPath + '/Specimen_L_Corsair_Grit.afpub';
doc.saveAs(savePath);
console.log('SESSION_UUID=' + doc.sessionUuid);
console.log('SAVED=' + savePath);
