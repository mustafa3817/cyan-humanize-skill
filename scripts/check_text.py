"""Rapor metnini öğrenci metninde garip duran izler için tarar.

Kullanım:  python -I check_text.py rapor.md
Kaynakça (@KAYNAKCA sonrası) ve @ komutları taranmaz. Uyarılar kesin hata değil,
her birine bakıp "öğrenci bunu böyle yazar mıydı?" diye karar ver.
"""
import re, statistics, sys

sys.stdout.reconfigure(encoding='utf-8')
lines = open(sys.argv[1], encoding='utf-8').read().splitlines()
body = []
for i, l in enumerate(lines, 1):
    if l.startswith('@KAYNAKCA'):
        break
    if l.strip() and not l.startswith('@'):
        body.append((i, re.sub(r'^(#+ |!c |- |\d+\. |\| )', '', l)))

KALIP = [
    'sonuç olarak', 'günümüzde', 'özetle', 'unutmamak gerekir', 'belirtmek gerekir', 'şunu belirtmek',
    'önemli bir rol', 'büyük önem', 'kritik', 'hayati', 'devrim', 'çığır', 'eşsiz', 'büyüleyici',
    'dinamik', 'yolculuk', 'derinlemesine', 'önemini vurgula', 'kanıtı niteliğinde', 'ele alınacaktır',
    'ele alınmıştır', 'bu bölümde', 'incelenecektir', 'sadece … değil', 'sadece bir', 'aynı zamanda',
    'kaynakta mevcut değil', '(tahmin)', '(gözlem)', 'meselenin özü', 'özünde', 'işin aslı',
    'dürüst olmak gerekirse', 'gelin', 'umarım', 'harika', 'mükemmel', 'kapsamlı', 'bütüncül',
    'sinerji', 'paradigma', 'son derece', 'oldukça önemli', 'altını çiz',
]
CITE = [r'\([^()]*\b(19|20)\d\d[a-z]?\b[^()]*\)', r'\[\d+(?:[,–-]\d+)*\]', r'\bt\.y\.', r'\bvd\.', r'\bet al\.',
        r'\(Bölüm \d', r'\bm\. ?\d+', r'\d+/\d+-[a-zğüşıöç]\b']

uyarilar = 0
def warn(n, kind, txt):
    global uyarilar
    uyarilar += 1
    print('satır %d | %s | %s' % (n, kind, txt[:110]))

for n, t in body:
    for pat in CITE:
        for m in re.finditer(pat, t):
            warn(n, 'KAYNAK İŞARETİ', m.group(0))
    for m in re.finditer(r'\([^()]*\)', t):
        warn(n, 'PARANTEZ', m.group(0))
    if '—' in t or ' – ' in t:
        warn(n, 'UZUN TİRE', t)
    if ';' in t:
        warn(n, 'NOKTALI VİRGÜL', t)
    low = t.casefold()
    for k in KALIP:
        if k in low:
            warn(n, 'KALIP', k)
    for m in re.finditer(r'\b[A-ZÇĞİÖŞÜ]{2,6}\b', t):
        if m.group(0) not in ('AB', 'ABD', 'TBMM', 'TÜİK', 'KVKK', 'II', 'III', 'IV', 'TL', 'PDF', 'URL', 'AI', 'IT'):
            warn(n, 'KISALTMA (açık adı yazılmalı mı?)', m.group(0))
    bold = re.findall(r'\*\*(.+?)\*\*', t)
    if bold and not t.startswith('**'):
        warn(n, 'PARAGRAF İÇİ KALIN', ', '.join(bold))

# cümle istatistikleri
cumleler = []
for n, t in body:
    for s in re.split(r'(?<=[^\d\s][.!?])\s+', re.sub(r'\*\*', '', t)):
        w = len(s.split())
        if w >= 3:
            cumleler.append((n, s, w))
if len(cumleler) > 5:
    uz = [w for _, _, w in cumleler]
    ort, sap = statistics.mean(uz), statistics.pstdev(uz)
    print('\nCümle sayısı %d, ortalama %.1f kelime, sapma %.1f' % (len(uz), ort, sap))
    if sap < 5:
        print('  UYARI: cümle uzunlukları çok tekdüze, kısa ve uzun cümleleri karıştır.')
    uzun = [c for c in cumleler if c[2] > 35]
    for n, s, w in uzun:
        warn(n, 'ÇOK UZUN CÜMLE (%d kelime)' % w, s)
    # art arda aynı kelimeyle başlayan cümleler
    for (n1, s1, _), (n2, s2, _) in zip(cumleler, cumleler[1:]):
        a, b = s1.split()[0].casefold(), s2.split()[0].casefold()
        if a == b and a not in ('bir',):
            warn(n2, 'AYNI BAŞLANGIÇ', '"%s" ile art arda iki cümle' % s2.split()[0])
    # paragraf sonu tek satırlık özet cümlesi
    for n, t in body:
        ss = [s for s in re.split(r'(?<=[^\d\s][.!?])\s+', t) if s.strip()]
        if len(ss) >= 3 and len(ss[-1].split()) <= 6:
            warn(n, 'KISA KAPANIŞ CÜMLESİ', ss[-1])

print('\nToplam uyarı: %d' % uyarilar)
