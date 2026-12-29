// ============================================================================
// CORSAIR CORE RULEBOOK — 99 BACK COVER (MINIMALIST FIRST LIGHT & STATION)
// ============================================================================

const { Application } = require('/application.js');
const { Document, NewDocumentOptions, RasterFormat, ColourSpaceType } = require('/document.js');
const { FontFamily } = require('/fonts.js');
const { GlyphAtts } = require('/glyphatts.js');
const { ParagraphAtts, ParagraphAlignXType } = require('/paragraphatts.js');
const { StoryBuilder } = require('/storybuilder.js');
const { Bitmap } = require('/rasterobject.js');
const { Transform } = require('/geometry.js');
const { FrameTextNodeDefinition, ImageNodeDefinition } = require('/nodes.js');
const { RGBA8 } = require('/colours.js');
const { FillDescriptor } = require('/fills.js');
const { OuterShadowLayerEffect } = require('/layereffects.js');
const { Selection } = require('/selections.js');
const { DocumentCommand } = require('/commands.js');
const { LTRB } = require('/documentproperties.js');

for (const d of Array.from(Document.all)) {
    try { d.close(); } catch (e) {}
}

const assetsDir = Application.userDesktopPath + '/corsair_generated_assets';
const bmBack    = Bitmap.loadFromFile(assetsDir + '/cover_back_active.jpg');
const bmStar    = Bitmap.loadFromFile(assetsDir + '/icon_corsair_star.png');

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
const fontDisplaySemi = resolveFontByName('Chakra Petch', false) || resolveFontByName('Chakra Petch', true);

const colWhite = RGBA8(255, 255, 255);
const colMuted = RGBA8(168, 192, 220);

const opts = NewDocumentOptions.createDefault();
opts.width = 210;
opts.height = 297;
opts.dpi = 300;
opts.colourSpace = ColourSpaceType.RGB;
opts.format = RasterFormat.RGBA8;
opts.isFacing = false;
opts.isMultiPage = true;
opts.pageCount = 1;
opts.createMaster = false;
opts.marginsEnabled = true;
opts.margins = new LTRB(16, 13.5, 16, 15);

const doc = Document.createFromOptions(opts);
const sp = Array.from(doc.spreads)[0];
doc.currentSpread = sp;

const PW = 2480.31;
const PH = 3507.87;

function addImage(x, y, w, h, bm) {
    const imgDef = ImageNodeDefinition.create(RasterFormat.RGBA8);
    imgDef.bitmap = bm;
    imgDef.transform = Transform.createScale(w / bm.width, h / bm.height).translate(x, y);
    doc.addNode(imgDef, sp);
    return sp.lastChild;
}

function addCoverImage(boxX, boxY, boxW, boxH, bm) {
    const scale = Math.max(boxW / bm.width, boxH / bm.height);
    const w = bm.width * scale;
    const h = bm.height * scale;
    const x = boxX + (boxW - w) / 2;
    const y = boxY + (boxH - h) / 2;
    return addImage(x, y, w, h, bm);
}

function mkG(font, size, col, charSpacing = 0) {
    const g = GlyphAtts.create();
    if (font) g.font = font;
    g.height = size;
    if (charSpacing) g.characterSpacing = charSpacing;
    g.brushFill = FillDescriptor.createSolid(col);
    return g;
}

function mkP(spaceBefore, spaceAfter, relLead, align = ParagraphAlignXType.Centre) {
    const p = ParagraphAtts.create();
    p.spaceBefore = spaceBefore;
    p.spaceAfter = spaceAfter;
    p.relativeLeading = relLead;
    p.isSumBeforeAndAfterSpace = true;
    p.alignXType = align;
    return p;
}

// 1. Full-bleed Blue First Light & Orbital Station artwork
addCoverImage(0, 0, PW, PH, bmBack);

// 2. Subtle small Corsair Emblem & minimal colophon mark anchored cleanly in the deep bottom shadow
const bStarH = 140;
const bStarW = Math.round(bStarH * (bmStar.width / bmStar.height));
const starNode = addImage(Math.round((PW - bStarW) / 2), 2995, bStarW, bStarH, bmStar);
{
    const sh = OuterShadowLayerEffect.create();
    sh.enabled = true;
    sh.colour = RGBA8(0, 0, 0);
    sh.opacity = 0.65;
    sh.radius = 22.0;
    sh.offset = 8.0;
    sh.angle = -0.85;
    doc.executeCommand(DocumentCommand.createSetOuterShadowLayerEffect(Selection.create(doc, [starNode]), sh, 0));
}

const sb = StoryBuilder.create(); sb.setToFrameTextDefaultStyle(doc.dpi, doc.format);
sb.setGlyphAtts(mkG(fontHeroBold, 44, colWhite, 0.16));
sb.setParagraphAtts(mkP(0, 14, 1.05, ParagraphAlignXType.Centre));
sb.addText('CORSAIR');
sb.addParagraphBreak();
sb.setGlyphAtts(mkG(fontDisplaySemi, 22, colMuted, 0.16));
sb.setParagraphAtts(mkP(0, 0, 1.15, ParagraphAlignXType.Centre));
sb.addText('A TABLETOP ROLEPLAYING GAME OF FRONTIER ADVENTURE & VOID SURVIVAL');
doc.addNode(FrameTextNodeDefinition.createFromStoryBuilder({ x: 240, y: 3175, width: PW - 480, height: 150 }, sb), sp);

const outPath = Application.userDesktopPath + '/99_Back_Cover.afpub';
doc.saveAs(outPath);
console.log('SAVED=' + outPath);
console.log('SESSION_UUID=' + doc.sessionUuid);
