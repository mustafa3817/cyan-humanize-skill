# Bir .docx dosyasını görünmez bir Word örneğinde salt okunur açıp sayfa düzenini ölçer.
# Kullanım: powershell -NoProfile -File measure.ps1 -Path "C:\...\rapor.docx" [-PdfPath "C:\...\rapor.pdf"]
param([Parameter(Mandatory = $true)][string]$Path, [string]$PdfPath)

$w = New-Object -ComObject Word.Application
$w.Visible = $false
try {
    $d = $w.Documents.Open($Path, $false, $true)
    $n = $d.ComputeStatistics(2)
    "Toplam sayfa: $n"
    "Kelime (tüm belge): " + $d.ComputeStatistics(0)
    for ($i = 1; $i -le $n; $i++) {
        $start = $d.GoTo(1, 1, $i).Start
        $end = if ($i -lt $n) { $d.GoTo(1, 1, $i + 1).Start - 1 } else { $d.Content.End - 1 }
        $first = $d.Range($start, [math]::Min($start + 60, $end)).Text -replace "[\r\n\a]", " "
        $pos = [math]::Round($d.Range($end - 1, $end).Information(6))
        "Sayfa ${i}: son satır $pos pt (A4 alt sınır ~772) | başı: $first"
    }
    $r = $d.Content
    if ($r.Find.Execute('Kaynakça')) {
        $k = $r.Start
        "Kaynakça başlığı: sayfa " + $r.Information(3)
        if ($k -gt 2) {
            $b = $d.Range($k - 2, $k - 1)
            "Gövdenin son satırı: sayfa " + $b.Information(3) + ", " + [math]::Round($b.Information(6)) + " pt"
        }
    }
    $t = 0
    foreach ($tb in $d.Tables) {
        $t++
        "Tablo ${t}: sayfa " + $tb.Range.Information(3) + "-" + $tb.Range.Characters.Last.Information(3)
    }
    $h = 0
    foreach ($par in $d.Paragraphs) { if ($par.OutlineLevel -lt 10) { $h++ } }
    "Word'ün başlık saydığı paragraf: $h (0 olmalı)"
    if ($PdfPath) { $d.SaveAs([ref]$PdfPath, [ref]17); "PDF: $PdfPath" }
    $d.Close($false)
}
finally { $w.Quit() }
