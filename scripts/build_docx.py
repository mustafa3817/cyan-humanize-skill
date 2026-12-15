"""Basit işaretli metinden sade bir öğrenci ödevi .docx dosyası üretir.

Kullanım:
    python -I build_docx.py rapor.md CIKTI.docx [--yazar "Ad Soyad"] [--baslik "Rapor adı"]
                                               [--after 60] [--kaynak-sirala]

Satır biçimi (her satır bir paragraf, boş satırlar yok sayılır):
    # Başlık                    ana başlık, 14 punto kalın, ortalı
    !c Metin                    ortalı satır (ders adı, öğrenci bilgisi)
    ## Bölüm başlığı            13 punto kalın, sola dayalı
    ### Alt başlık              12 punto kalın
    - Madde                     madde işaretli liste
    1. Madde                    numaralı liste (ardışık 1. satırlar tek liste)
    | A | B | C                 tablo satırı (ilk satır başlık satırı, kalın)
    @SUTUN 11,36,53             sonraki tablonun sütun genişlikleri (yüzde)
    @BOLUNEBILIR                sonraki tablo uzunsa satır aralarından sayfaya bölünebilir
                                (satırlar ortadan bölünmez, başlık satırı yeni sayfada tekrarlanır)
    @RESIM yol.png | 13 | Şekil 1. Açıklama
                                ortalı görsel (genişlik cm) ve altında küçük italik yazı
    @SAYFA                      sayfa sonu
    @KAYNAKCA                   yeni sayfada "Kaynakça" başlığı; sonraki satırlar kaynak
    @NOT Metin                  kaynakçadan sonra düz paragraf (yapay zeka beyanı vb.)
    @DUZ Metin                  biçim işaretleri yorumlanmadan, olduğu gibi küçük punto paragraf
                                (ekte model cevaplarını kelimesi kelimesine aktarmak için)
    Diğer her satır             normal paragraf

Satır içi: **kalın**, *italik*. Kaynakçadaki http(s) adresleri bağlantı olur.
Görsel yalnızca PNG.
"""
import argparse, html, re, struct, zipfile, unicodedata

W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
TEXT_W = 9070  # A4, 2,5 cm kenar: metin genişliği (twip)

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--yazar', default='')
ap.add_argument('--baslik', default='')
ap.add_argument('--after', type=int, default=60, help='paragraf sonrası boşluk (twip)')
ap.add_argument('--kaynak-sirala', action='store_true', help='kaynakçayı APA sırasına koy')
a = ap.parse_args()

rels, media, body = [], [], []
def rel(typ, target, ext=False):
    rid = 'rId%d' % (len(rels) + 10)
    rels.append('<Relationship Id="%s" Type="%s/%s" Target="%s"%s/>' % (
        rid, R, typ, html.escape(target, True), ' TargetMode="External"' if ext else ''))
    return rid

def esc(s):
    return html.escape(s, quote=False)

def runs(s, size=None, link=False):
    sz = '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (size, size) if size else ''
    out = []
    for tok in re.split(r'(\*\*.+?\*\*|\*[^*]+?\*|https?://\S+)', s):
        if not tok:
            continue
        if tok.startswith('**') and tok.endswith('**'):
            out.append('<w:r><w:rPr><w:b/><w:bCs/>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % (sz, esc(tok[2:-2])))
        elif tok.startswith('*') and tok.endswith('*') and len(tok) > 2:
            out.append('<w:r><w:rPr><w:i/><w:iCs/>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r>' % (sz, esc(tok[1:-1])))
        elif link and re.match(r'https?://', tok):
            rid = rel('hyperlink', tok, True)
            out.append('<w:hyperlink r:id="%s" w:history="1"><w:r><w:rPr><w:rStyle w:val="Hyperlink"/>%s</w:rPr><w:t xml:space="preserve">%s</w:t></w:r></w:hyperlink>' % (rid, sz, esc(tok)))
        else:
            out.append('<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % ('<w:rPr>%s</w:rPr>' % sz if sz else '', esc(tok)))
    return ''.join(out)

def p(text, ppr='', size=None, link=False):
    return '<w:p><w:pPr>%s</w:pPr>%s</w:p>' % (ppr, runs(text, size, link))

def heading(text, size, jc, before, after, pagebreak=False):
    ppr = '<w:keepNext/><w:keepLines/>%s<w:spacing w:before="%d" w:after="%d"/><w:jc w:val="%s"/>' % (
        '<w:pageBreakBefore/>' if pagebreak else '', before, after, jc)
    return '<w:p><w:pPr>%s</w:pPr><w:r><w:rPr><w:b/><w:bCs/><w:sz w:val="%d"/><w:szCs w:val="%d"/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r></w:p>' % (
        ppr, size, size, esc(text))

def image(path, width_cm, caption):
    data = open(path, 'rb').read()
    if data[:8] != b'\x89PNG\r\n\x1a\n':
        raise SystemExit('Yalnızca PNG destekleniyor: ' + path)
    pw, ph = struct.unpack('>II', data[16:24])
    n = len(media) + 1
    media.append(('word/media/image%d.png' % n, data))
    rid = rel('image', 'media/image%d.png' % n)
    cx = int(width_cm * 360000); cy = int(cx * ph / pw)
    d = ('<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="%d" cy="%d"/>'
         '<wp:docPr id="%d" name="Resim %d"/><a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
         '<pic:pic><pic:nvPicPr><pic:cNvPr id="%d" name="Resim %d"/><pic:cNvPicPr/></pic:nvPicPr>'
         '<pic:blipFill><a:blip r:embed="%s"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
         '<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="%d" cy="%d"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr>'
         '</pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>') % (cx, cy, n, n, n, n, rid, cx, cy)
    out = ['<w:p><w:pPr><w:keepNext/><w:spacing w:before="60" w:after="60"/><w:jc w:val="center"/></w:pPr>%s</w:p>' % d]
    if caption:
        out.append('<w:p><w:pPr><w:jc w:val="center"/></w:pPr>%s</w:p>' % runs('*' + caption + '*', 20))
    return out

table_rows, col_pct, table_split = [], None, False
def flush_table():
    global col_pct, table_split
    if not table_rows:
        return
    ncol = max(len(r) for r in table_rows)
    pct = col_pct or [100 / ncol] * ncol
    widths = [int(TEXT_W * x / sum(pct)) for x in pct]
    b = ''.join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="000000"/>' % e
                for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    t = ('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:tblBorders>%s</w:tblBorders><w:tblLayout w:type="fixed"/>'
         '<w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="100" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/>'
         '<w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid>%s</w:tblGrid>') % (
        TEXT_W, b, ''.join('<w:gridCol w:w="%d"/>' % w for w in widths))
    for i, row in enumerate(table_rows):
        row = row + [''] * (ncol - len(row))
        # küçük tablo tek parça kalır; @BOLUNEBILIR ile işaretli büyük tablo satır aralarından bölünür
        keep = '<w:keepNext/>' if (i < len(table_rows) - 1 and (not table_split or i == 0)) else ''
        cells = ''
        for j, c in enumerate(row):
            txt = '**%s**' % c if i == 0 and c else c
            cells += ('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/></w:tcPr><w:p><w:pPr>%s'
                      '<w:spacing w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/></w:pPr>%s</w:p></w:tc>') % (
                widths[j], keep, runs(txt, 22))
        hdr = '<w:tblHeader/>' if (i == 0 and table_split) else ''
        t += '<w:tr><w:trPr><w:cantSplit/>%s</w:trPr>%s</w:tr>' % (hdr, cells)
    body.append(t + '</w:tbl>')
    table_rows.clear(); col_pct = None; table_split = False

def apa_key(s):
    s = unicodedata.normalize('NFC', s).casefold()
    s = s.replace('ı', 'i').replace('(t.y.', '(0').replace('(n.d.', '(0')
    return s.replace('.', '').replace('*', '')

refs, in_refs, title_seen = [], False, None
def flush_refs():
    if not refs:
        return
    items = sorted(refs, key=apa_key) if a.kaynak_sirala else list(refs)
    for r in items:
        body.append(p(r, '<w:spacing w:after="20"/><w:ind w:left="567" w:hanging="567"/><w:jc w:val="left"/>', 22, True))
    refs.clear()

for raw in open(a.src, encoding='utf-8').read().splitlines():
    line = raw.rstrip()
    if not line.strip():
        continue
    if line.startswith('| '):
        table_rows.append([c.strip() for c in line[2:].rstrip(' |').split(' | ')])
        continue
    flush_table()
    if in_refs and not line.startswith('@'):
        refs.append(line)
        continue
    if line == '@BOLUNEBILIR':
        table_split = True
    elif line.startswith('@SUTUN '):
        col_pct = [float(x) for x in line[7:].split(',')]
    elif line.startswith('@RESIM '):
        parts = [x.strip() for x in line[7:].split('|')]
        body.extend(image(parts[0], float(parts[1]) if len(parts) > 1 else 14, parts[2] if len(parts) > 2 else ''))
    elif line.startswith('@DUZ '):
        body.append('<w:p><w:pPr><w:spacing w:after="0"/><w:jc w:val="left"/></w:pPr><w:r><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr><w:t xml:space="preserve">%s</w:t></w:r></w:p>' % esc(line[5:]))
    elif line == '@SAYFA':
        body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
    elif line == '@KAYNAKCA':
        in_refs = True
        body.append(heading('Kaynakça', 26, 'left', 0, 120, pagebreak=True))
    elif line.startswith('@NOT '):
        flush_refs(); in_refs = False
        body.append(p(line[5:], '<w:spacing w:before="200"/>'))
    elif line.startswith('### '):
        body.append(heading(line[4:], 24, 'left', 120, 60))
    elif line.startswith('## '):
        body.append(heading(line[3:], 26, 'left', 180, 100))
    elif line.startswith('# '):
        title_seen = title_seen or line[2:]
        body.append(heading(line[2:], 28, 'center', 0, 120))
    elif line.startswith('!c '):
        body.append(p(line[3:], '<w:spacing w:after="60"/><w:jc w:val="center"/>'))
    elif line.startswith('- '):
        body.append(p(line[2:], '<w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'))
    elif re.match(r'\d+\. ', line):
        body.append(p(line.split(' ', 1)[1], '<w:pStyle w:val="ListParagraph"/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="2"/></w:numPr>'))
    else:
        body.append(p(line))
flush_table(); flush_refs()

NS = ('xmlns:w="%s" xmlns:r="%s" xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"') % (W, R)
footer_rid = rel('footer', 'footer1.xml')
styles_rid = rel('styles', 'styles.xml'); rel('numbering', 'numbering.xml'); rel('settings', 'settings.xml')
document = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document %s><w:body>%s'
            '<w:sectPr><w:footerReference w:type="default" r:id="%s"/><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1418" w:right="1418" w:bottom="1418" w:left="1418" w:header="709" w:footer="709" w:gutter="0"/>'
            '</w:sectPr></w:body></w:document>') % (NS, ''.join(body), footer_rid)

styles = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles xmlns:w="%s"><w:docDefaults><w:rPrDefault><w:rPr>'
          '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:eastAsia="Times New Roman" w:cs="Times New Roman"/>'
          '<w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="tr-TR" w:eastAsia="tr-TR" w:bidi="ar-SA"/></w:rPr></w:rPrDefault>'
          '<w:pPrDefault><w:pPr><w:widowControl/><w:spacing w:after="%d" w:line="240" w:lineRule="auto"/><w:jc w:val="both"/></w:pPr></w:pPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
          '<w:style w:type="paragraph" w:styleId="ListParagraph"><w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/><w:qFormat/>'
          '<w:pPr><w:spacing w:after="60"/><w:ind w:left="720"/></w:pPr></w:style>'
          '<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="0563C1"/><w:u w:val="single"/></w:rPr></w:style>'
          '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/>'
          '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
          '<w:style w:type="paragraph" w:styleId="Footer"><w:name w:val="footer"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="0"/><w:jc w:val="center"/></w:pPr>'
          '<w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:style></w:styles>') % (W, a.after)

def lvl(fmt, text):
    return ('<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="%s"/><w:lvlText w:val="%s"/><w:lvlJc w:val="left"/>'
            '<w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr>%s</w:lvl>') % (
        fmt, text, '<w:rPr><w:rFonts w:ascii="Symbol" w:hAnsi="Symbol" w:hint="default"/></w:rPr>' if fmt == 'bullet' else '')
numbering = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering xmlns:w="%s">'
             '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="singleLevel"/>%s</w:abstractNum>'
             '<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="singleLevel"/>%s</w:abstractNum>'
             '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num><w:num w:numId="2"><w:abstractNumId w:val="1"/></w:num></w:numbering>') % (
    W, lvl('bullet', ''), lvl('decimal', '%1.'))
footer = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="%s"><w:p><w:pPr><w:pStyle w:val="Footer"/></w:pPr>'
          '<w:fldSimple w:instr="PAGE"><w:r><w:t>1</w:t></w:r></w:fldSimple></w:p></w:ftr>') % W
settings = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings xmlns:w="%s"><w:zoom w:percent="100"/>'
            '<w:defaultTabStop w:val="708"/><w:themeFontLang w:val="tr-TR"/><w:compat><w:compatSetting w:name="compatibilityMode" '
            'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>') % W
baslik = esc(a.baslik or title_seen or '')
yazar = esc(a.yazar)
core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        '<dc:title>%s</dc:title><dc:creator>%s</dc:creator><cp:lastModifiedBy>%s</cp:lastModifiedBy><cp:revision>1</cp:revision></cp:coreProperties>') % (baslik, yazar, yazar)
app = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
       '<Application>Microsoft Office Word</Application></Properties>')
ctypes = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/><Default Extension="png" ContentType="image/png"/>'
          '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
          '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
          '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
          '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
          '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
          '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/></Types>')
root_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             '<Relationship Id="rId1" Type="%s/officeDocument" Target="word/document.xml"/>'
             '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
             '<Relationship Id="rId3" Type="%s/extended-properties" Target="docProps/app.xml"/></Relationships>') % (R, R)
doc_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">%s</Relationships>'
            % ''.join(rels))

with zipfile.ZipFile(a.out, 'w', zipfile.ZIP_DEFLATED) as z:
    for name, data in [('[Content_Types].xml', ctypes), ('_rels/.rels', root_rels), ('docProps/core.xml', core),
                       ('docProps/app.xml', app), ('word/document.xml', document), ('word/styles.xml', styles),
                       ('word/numbering.xml', numbering), ('word/settings.xml', settings), ('word/footer1.xml', footer),
                       ('word/_rels/document.xml.rels', doc_rels)] + media:
        z.writestr(name, data if isinstance(data, bytes) else data.encode('utf-8'))
print('yazıldı:', a.out, '| paragraf/blok:', len(body), '| görsel:', len(media))
