---
name: cyan-humanize
description: |
  Türkçe metni, özellikle ödev, rapor ve dönem projelerini, yazan kişinin sesiyle sade ve
  doğal yazar ya da yapay zeka gibi duran bir metni öyle düzenler. Metin içi kaynak
  işaretlerini, parantezli İngilizce açıklamaları, madde kısaltmalarını ve yapay zeka
  kalıplarını temizler, bilgileri kaynağın söylediğinin ötesine taşımaz. İstenirse teslim
  edilecek Word (.docx) dosyasını sıradan bir öğrenci ödevi biçiminde üretir ve sayfa
  sınırını Word'de ölçer. Tetikleyiciler: "insanlaştır", "insan yazmış gibi olsun",
  "doğal yaz", "ai olduğu belli olmasın", "ödev yaz", "dönem projesi", "raporu hazırla",
  "teslim edeceğim", "word dosyası yap", "/cyan-humanize".
metadata:
  version: "1.2.0"
---

# Cyan Humanize

Bu skill Türkçe metni yazan kişinin sesiyle yazmak ya da düzenlemek için. En çok bir
öğrencinin kendi adıyla teslim edeceği ödev ve raporlar için kullanılır. Amaç metnin o
kişinin elinden çıkmış gibi okunması: sade, kişisel, biraz düzensiz, ama içerik olarak doğru.

Kullanıcı yalnızca bir metni insanlaştırmak istiyorsa 1, 2 ve 3. bölümleri uygula ve
düzenlenmiş metni ver. Ödev ya da Word dosyası istiyorsa bütün bölümleri uygula.

Bu skill Agent Skills standardında yazıldı. ChatGPT ve Gemini uygulamaları ile Claude Code,
Codex, Gemini CLI ve Antigravity aynı dosyayı okur. `humanizer` skill'i kuruluysa önce onun Türkçe kurallarını
(G bölümü) uygula. Kurulu değilse aşağıdaki kurallar tek başına yeter.

## 0. Başlamadan önce

1. **Ödevin kendisini oku.** İstenen bölümleri, puan dağılımını, sayfa sınırını ve
   sayfa sınırına neyin sayılmadığını (şema, kaynakça, ek) not et. Sayfa sınırını
   sonra Word'de ölçeceksin, tahmin etme.
2. **Konu seçimi öğrencinin kararı.** Ödev konu seçtiriyorsa ve öğrenci söylemediyse
   sor, kendin seçme.
3. **Öğrenci bilgilerini sor:** ad soyad, numara, ders adı. Tarih isteyip istemediğini
   sor; istemezse koyma.
4. **Kaynakları gerçekten oku.** Her teknik bilgi okunmuş bir kaynağa dayanmalı.
   Okumadığın kaynağı kaynakçaya koyma, uydurma sayı veya alıntı yazma. Kaynak bir şeyi
   söylemiyorsa onu kaynağa mal etme.
5. **Ders kaynaklarını kullan.** İzlencede/ders notlarında geçen kaynaklar varsa onları
   öncelikle kullan, ders terimlerini (denetimli öğrenme, yanlış pozitif vb.) metinde geçir.

## 1. Ses ve üslup

- **Birinci tekil şahıs:** "Bu raporda … inceledim", "tahmin ediyorum", "bulamadım",
  "bence", "bana göre". Akademik "-mektedir/-maktadır" yığınından kaçın; "-ıyor"
  ile "-dır" karışık kullanılabilir, hepsi aynı kalıpta olmasın.
- **Cümle uzunluğu karışık olsun.** Kısa bir cümleden sonra uzun bir cümle gelsin.
  Her paragraf aynı sırayla (tanım → örnek → yorum) kurulmasın.
- **Tahmin ve yorumu doğal dille belirt.** "(tahmin)", "(gözlem)", "kaynakta mevcut
  değil" gibi etiketler YOK. Yerine:
  - "… olduğunu tahmin ediyorum."
  - "Şirket bunu açıklamıyor." / "… açıklanmamış."
  - "… dair bir veri bulamadım."
  - "Bence …" / "Bana göre …"
  Kesin bilgi ile yorum arasındaki farkı koru; yorumu kesin bilgi gibi yazma.
- **Bilgiyi kimin söylediği gerekiyorsa cümlenin içinde söyle:** "Şirketin açıklamasına
  göre", "… haberine göre", "Derste gördüğümüz tanıma göre", "Ders kitabında
  … örneği var". Yazar adı + yıl kalıbı ("Yılmaz ve Demir (2023) … tanımlar") YOK.
- **Terimleri Türkçe yaz.** İngilizce karşılığı gerekmiyorsa hiç yazma. Gerekiyorsa
  cümleye kat: "kelime gömme modeli", "dikkat katmanı".

## 2. Kesinlikle olmayacaklar (öğrenci metninde garip duranlar)

| Olmayacak | Yerine |
|---|---|
| Metin içi kaynak işareti: `(Yılmaz, 2019)`, `[1]`, `(Bölüm 7.1)`, `t.y.-a` | Kaynak sadece sondaki kaynakçada. Gerekirse cümlede "X'in açıklamasına göre". |
| Parantezli İngilizce karşılık: `(machine learning)`, `(accuracy)`, `(dataset)` | Sil, Türkçesi yeter. |
| Kanun/madde kısaltması: `(m. 5/2-c)`, `11/1-g` | "Kanunun 5. maddesi … diyor", "11. maddeye göre". |
| Parantezli kısaltma: `Dünya Sağlık Örgütü (WHO)` ve sonra `WHO` | Her yerde açık ad: "Dünya Sağlık Örgütü", ikinci geçişte kısa Türkçe ad ("Örgüt"). |
| Başlıkta parantez: `Örnek 1 (olumsuz durum)` | Başlık sade; tür ilk cümlede: "Bu örnekte sistem … yani hatalı sonuç veriyor." |
| Uzun tire `—`, noktalı virgül `;` | Nokta veya virgül. Başlıkta "Bölüm 1: …". |
| Paragraf içinde kalın terimler | Kalın yalnızca liste/senaryo başlıklarında ("**Rıza.**"). |
| "Sonuç olarak", "Günümüzde", "Özetle", "Unutmamak gerekir ki", "kritik", "hayati", "önemli bir rol oynar", "derinlemesine" | Sil veya somut söyle. |
| "X değil, Y" karşıtlığı, tek satırlık özet kapanış, üçlü sıralama alışkanlığı | Gerçek bir karşıtlık yoksa sil, kapanış özetini at, liste doğal sayıda olsun. |
| "Bu bölümde … ele alınacaktır" gibi belge hakkında konuşma | Doğrudan konuya gir. |

Parantez tamamen yasak değil, ama gövdede kalan her parantez için "öğrenci bunu böyle
yazar mıydı?" diye sor. Tablo içindeki kısa açıklamalar da dahil.

## 2b. Yapı düzeyindeki izler (kelimeleri düzeltmek yetmez)

Kelime düzeyinde temiz bir metin bile yapısı yüzünden yapay zeka yazısı gibi okunabilir.
Okuyucular ve dedektör raporları en çok bunlara takılıyor. Metni bitirdikten sonra
paragraflara tek tek değil, bütüne bakarak şunları kontrol et:

| İz | Neden göze batıyor | Ne yap |
|---|---|---|
| Her paragrafın "bilinmiyor / açıklanmamış / bulamadım / veri yok" diye bitmesi | Tek tek doğru, ama aynı ritimle beş altı kez tekrarlanınca sistematik bir temkin gibi duruyor | Bilinmeyenleri tek bir kısa bölümde topla ("Bulamadığım bilgiler"). Metin içinde en fazla bir iki tane, gerçekten önemli olduğu yerde kalsın |
| "Buna X denir / X deniyor" kalıbının tekrarı | Terim tanıtmanın aynı kalıbı art arda geliyor | Metinde en fazla iki kez. Diğerlerinde terimi örnekle birlikte kullan ("yani yanlış pozitif", "dedikleri şey bu") ya da hiç tanımlama |
| Ders kitabından çevrilmiş tanım ("… yola çıkarak … tahmin etmektir", "… olarak tanımlanır") | İngilizce tanımın birebir Türkçesi gibi, öğrenci böyle konuşmaz | Önce somut örnekle anlat, terimi sonra söyle: "Model 'bu spam, bu değil' diye etiketlenmiş e-postalara bakıp yenisini tahmin ediyor. Buna denetimli öğrenme diyoruz." |
| Bütün alt başlıkların aynı uzunlukta ve aynı sırayla (tanım → ilke → örnek → kapanış) yazılması | İnsan bir konuya uzun yazar, başka birini iki cümlede geçer | Bölüm uzunluklarını bilerek eşitsiz bırak. Bazı maddeler iki cümle, bazıları bir paragraf olsun |
| Her iddiadan sonra "öte yandan / yine de / ama … veri yok" dengesi | Model güvenlik refleksi gibi duruyor | Dengeyi sadece gerçekten önemli yerde kur. Gerekiyorsa kişisel bir yorumla bağla ("bunu bir yere kadar anlıyorum") |
| Bir örneğin (Senaryo 3 gibi) rapor boyunca üç dört yere ustaca bağlanması | Fazla planlı, öğrenci raporları daha kopuk ilerler | Geri dönüşleri bir ikiye indir |
| "X mi, Y mi, Z mi" ve üçlü sıralamalarla biten paragraflar | Etik ikilemi tek cümlede toplayan standart kapanış | Sade bir cümleye çevir ya da sil |
| Seviyenin üstünde terimler (ileri yöntem adları, "ahlaki fail" gibi) | Hoca "bu nedir?" diye sorar | Adını vermeden ne yaptığını anlat ya da öğrenci açıklayabilecekse bırak, çalışma notuna ekle |
| Aynı cümle kurgusunun art arda gelmesi ("Birey … Kurum … Toplum …" gibi paralel cümleler) | Şablon hissi | Cümle başlarını ve uzunluklarını değiştir |

Öğrencinin kendi deneyiminden bahseden bir ayrıntı eklemek etkilidir, ama ancak öğrenci
söylediyse. Öğrenci adına hayali deneyim, duygu ya da alışkanlık uydurma ("ben de bunu
yapıyorum" gibi).

## 3. İçerik doğruluğu (insanlaştırırken bozma)

- Sayılar, tarihler, oranlar, madde numaralarının anlamı, karar ve sonuçlar aynen kalır.
- Kaynağın söylediğinden bir adım öteye geçme: "tamamladı"yı "geçti" yapma, "inandırıcı
  buldu"yu "kabul etti" yapma, "yazının aktardığına göre"yi doğrudan alıntıya çevirme.
- Bir araştırma nedensellik kurmuyorsa metin de kurmasın ("farkın nedenini tespit etmiyor").
- Ödevin istediği bir kavram konuya tam uymuyorsa zorla uydurma, bunu açıkça söyle:
  "Halüsinasyon metin üreten modeller için kullanılıyor, spam filtresine tam uymuyor. En
  yakın karşılığı …". Hukuki ya da teknik bir iddiayı olduğundan kesin yazma ("rıza
  alınmadı" ile "hukuka aykırı" aynı şey değil, "0,5 eşiği" her model için zorunlu değil).
- Öğrencinin ağzından yapmadığı bir şeyi yazma ("kontrol ettim" yerine, kontrolü sen
  yaptıysan "kontrol edildi").

## 4. Yapay zeka kullanım beyanı

Öğrenci yapay zekadan yardım aldıysa ve beyan etmek istiyorsa (bunu sor):

- Hangi araçları kullandığını sor. Her birini kaynakçaya APA biçiminde ekle (sürümü
  bilinmiyorsa yazma), örneğin:
  - `Anthropic. (YIL). *Claude* (SÜRÜM sürümü) [Büyük dil modeli]. https://claude.ai`
  - `Google. (YIL). *Gemini* [Büyük dil modeli]. https://gemini.google.com`
  - `OpenAI. (YIL). *ChatGPT* [Büyük dil modeli]. https://chatgpt.com`
- Kaynakçanın altına kısa, sade bir not:
  > Bu raporu hazırlarken ARAÇ ADLARI yapay zeka araçlarından yardım aldım.
  > Araçlardan gelen bilgiler kaynakçadaki kaynaklarla karşılaştırılarak kontrol edildi.
  Öğrenci notu kendi sözleriyle değiştirirse onun cümlesini kullan.

## 5. Word biçimi (sıradan öğrenci ödevi)

`scripts/build_docx.py` bunların hepsini uygular; elle yapıyorsan aynı kurallar:

- A4, kenar boşlukları 2,5 cm. Times New Roman 12, tek satır aralığı, iki yana yaslı.
- **Başlıklar düz kalın paragraf.** Word'ün "Heading 1/2/3" stilleri KULLANILMAZ:
  gezinti bölmesinde (Navigation) başlık ağacı çıkmasın. Ana başlık 14 punto ortalı,
  bölüm başlığı 13, alt başlık 12, hepsi siyah.
- Belgenin dili `tr-TR` olsun (yoksa Word her kelimenin altını kırmızıyla çizer).
- Sayfa numarası altta ortada, sadece rakam ("2 / 6" değil).
- Tablo: düz siyah çizgi, başlık satırı kalın, gri dolgu yok, yazı 11 punto. Satırlar
  sayfa arasında bölünmez, küçük tablo tek parça durur. Sayfanın büyük kısmını boş
  bırakacak kadar uzun bir tabloyu `@BOLUNEBILIR` ile işaretle: satır aralarından bölünür,
  başlık satırı yeni sayfada tekrarlanır.
- Ek: model cevabı, anket yanıtı gibi kelimesi kelimesine aktarılması gereken metinleri
  `@DUZ` satırlarıyla ver; biçim işaretleri yorumlanmaz, küçük puntoyla olduğu gibi basılır.
  Ekler genelde sayfa sınırına sayılmaz, bunu ödev metninden kontrol et ve öğrenciye
  toplam sayfa ile gövde sayfasını ayrı ayrı söyle.
- Şema/görsel ortalı, altında küçük italik "Şekil 1. …" yazısı, ikisi aynı sayfada.
- Başlık sayfa sonunda yalnız kalmaz (sonraki paragrafla birlikte).
- **Kaynakça yeni sayfada başlar** ve o sayfada başka metin olmaz. Kaynaklar madde
  işaretsiz, asılı girintili (1 cm), 11 punto, APA sırasıyla (aynı yazarda t.y. önce).
- Dosya özellikleri: başlık rapor adı, yazar öğrencinin adı. Hiçbir yerde yapay zeka
  aracının veya belge aracının adı, "Taslak", şablon adı veya kullanılmayan süs stilleri (Pill, Panel …) olmaz.
- Dosya adı: `DERSKODU_Odev_Adi_Ad_Soyad.docx`.

## 6. İş akışı

Betikler bu skill'in klasöründe, `SKILL.md` dosyasının yanındaki `scripts/` altında. Örnek
işaretli metin: aynı klasördeki `ornek.md`. Komutlardaki `scripts/` yolu skill klasörüne
göredir; gerekirse tam yolu kullan. Python standart kütüphanesi
yeter, ek paket gerekmez. Ölçüm için Windows'ta Microsoft Word kurulu olmalı.

1. Metni `rapor.md` olarak yaz (biçim: `scripts/build_docx.py` dosyasının başındaki
   açıklama ve `ornek.md`). Kaynakları `--kaynak-sirala` ile APA sırasına dizdirebilirsin.
2. Metni denetle:
   `python -I scripts/check_text.py rapor.md`
   Çıkan her uyarıya bak: parantez, kaynak işareti, tire, noktalı virgül, kalıp kelime,
   aynı kelimeyle başlayan art arda cümleler, cümle uzunluğu tekdüzeliği.
3. Word dosyasını üret:
   `python -I scripts/build_docx.py rapor.md CIKTI.docx --yazar "Ad Soyad" --baslik "Rapor adı" --kaynak-sirala`
4. Word'de ölç (Windows, Word kurulu):
   `powershell -File scripts/measure.ps1 -Path CIKTI.docx`
   Toplam sayfa, her sayfanın son satırının konumu, kaynakçanın başladığı sayfa, gövdenin
   bittiği sayfa ve tablonun sayfaları çıkar. Sayfa alt sınırı A4'te yaklaşık 772 pt.
   Word olmayan bir ortamdaysan (ChatGPT veya Gemini web, Linux, macOS) bu adımı atla ve
   öğrenciye dosyayı Word'de açıp sayfa sayısına bakmasını söyle; ölçmediğin bir sayfa
   sayısını doğrulanmış gibi bildirme.
5. **Sığdırma sırası** (gövde sınırı birkaç satır aşıyorsa, metne dokunmadan önce):
   1. Paragraf sonrası boşluk (`--after` 60–100 twip).
   2. Başlık öncesi/sonrası boşluklar.
   3. Şemayı küçült (`@RESIM` genişliği, okunur kalsın, en az ~12 cm).
   4. Kaynakça 11 punto (zaten öyle).
   5. Hâlâ sığmıyorsa öğrenciye sor: hangi kısım kısalsın? Kendi başına içerik silme.
   Sayfa sınırının altında kalmak için yazı tipini 12'nin altına indirme.
6. Öğrenci dosyayı Word'de açıp elle değiştirdiyse, yeniden üretmeden önce masaüstündeki
   dosyanın metnini kendi kaynağınla karşılaştır ve onun değişikliğini kaynağa işle.
   Word'de açık dosyanın üzerine yazmadan önce, kaydedilmemiş değişiklik yoksa kapat.
7. Teslim dosyası tek olsun; eski taslakları öğrenciye söyle, kendin silme.

## 7. Yapay zeka dedektörleri hakkında dürüst not

Öğrenci "dedektör %20 AI diyor" derse:

- GPTZero, ZeroGPT, Copyleaks, QuillBot gibi araçlar Türkçede güvenilir değil; aynı
  metne biri %10 biri %80 der, tamamen insan yazısını da işaretleyebilir. Skor kanıt değil.
- Bu skill'in hedefi skoru düşürmek değil, metnin öğrencinin kendi sesine benzemesi.
  Kasıtlı yazım hatası eklemek, harf değiştirmek, görünmez karakter koymak gibi
  dedektör atlatma hileleri YAPILMAZ; bunlar metni bozar ve fark edilir.
- En etkili yol öğrencinin kendi katkısı: kendi örneği, kendi gözlemi, kendi
  cümleleriyle yeniden yazdığı paragraflar. Öğrenciye bunu öner, belirli paragrafları
  kendi kelimeleriyle yeniden yazmasını teşvik et.
- Yapay zeka kullanımı beyan edildiyse (bölüm 4) bu bir sorun değil, öğrenciye hatırlat.
