# Cyan Humanize

**Yapay zeka metnini senin yazmış gibi yap.** Türkçe metinler, ödevler ve raporlar için bir
yazım skill'i.

```bash
npx skills add mustafa3817/cyan-humanize-skill
```

[Claude Code](#claude-code) · [ChatGPT](#chatgpt) · [Gemini](#gemini) · [Claude.ai ve Claude Desktop](#claudeai-ve-claude-desktop) · [Codex](#codex) · [Gemini CLI](#gemini-cli) · [Diğer kurulum yolları](#kurulum)

**Terminal kullanmıyor musun?** [SKILL.md](SKILL.md) dosyasını aç, içeriğini kopyalayıp
sohbete yapıştır ve altına metnini ekle.

## Dene

Yapay zekaya metnini ver ve kimin yazdığını kısaca söyle.

```text
Bunu insanlaştır. Yapay zeka dersi için yazdığım bir ödevin giriş paragrafı,
birinci tekil şahısla yazdım.

Günümüzde yapay zeka, eğitim alanında devrim niteliğinde bir rol oynamaktadır.
Bu çalışmada, söz konusu teknolojinin fırsat ve riskleri derinlemesine ele alınacaktır.
```

Sonuç:

```text
Yapay zeka araçlarını artık birçok öğrenci ödev hazırlarken kullanıyor. Bu ödevde
bu araçların ne kazandırdığına ve hangi riskleri taşıdığına baktım.
```

## Neler değişiyor

Hoca ya da okuyucu metni bir insanın yazdığını düşünerek okur. Cyan Humanize de metni bu
okuyucuya göre düzenler.

| Önce | Sonra |
|---|---|
| Günümüzde yapay zeka, eğitim alanında devrim niteliğinde bir rol oynamaktadır. | Yapay zeka araçlarını artık birçok öğrenci ödev hazırlarken kullanıyor. |
| Model, kelime gömme (embedding) katmanı ile metni sayısal vektörlere dönüştürür (Yılmaz, 2021). | Model metni önce sayılara çeviriyor. Bunu kelime gömme katmanı yapıyor. |
| Bu durum KVKK m. 5/2-c kapsamında değerlendirilebilir. | Kanunun 5. maddesi, bazı durumlarda verinin açık rıza alınmadan da işlenebileceğini söylüyor. |
| Eğitim verisinin büyüklüğü kaynakta mevcut değil (tahmin). | Modelin ne kadar veriyle eğitildiğini şirket açıklamıyor. |
| Dünya Sağlık Örgütü (WHO) verilerine göre … WHO ayrıca … | Dünya Sağlık Örgütü'nün verilerine göre … Örgüt ayrıca … |
| Sonuç olarak, bu sistem hem fırsatlar hem de riskler barındırmaktadır. | *(silindi: paragraf bunu zaten söylüyor)* |

Sayılar, tarihler, kaynaklar ve senin vardığın sonuç değişmez. Skill bir bilgiyi kaynağın
söylediğinden daha güçlü hale getirmez: kaynak "inandırıcı buldu" diyorsa metin
"kabul etti" demez.

## Kullanım

| Ne istiyorsun | Ne yazmalısın |
|---|---|
| Sadece düzenlenmiş metin | `Bunu insanlaştır:` ve ardından metin |
| Düzenleme ve kısa açıklama | `Bunu insanlaştır ve neleri değiştirdiğini göster.` |
| Sadece geri bildirim | `Bu metinde yapay zeka kalıplarını işaretle, yeniden yazma.` |
| Baştan ödev yazımı | `Bu ödevi yaz, Word dosyası olarak teslim edeceğim. En fazla 5 sayfa.` |

Skill'leri kısayolla çağırabilen araçlarda `/cyan-humanize` da yazabilirsin.

Ödev yazdırırken skill önce şunları sorar:

- konu (ödev konu seçtiriyorsa),
- ad soyad, öğrenci numarası ve ders adı,
- tarih olup olmayacağı,
- yapay zeka kullanımının beyan edilip edilmeyeceği.

## Word dosyası

Ödev istediğinde skill teslim edilecek `.docx` dosyasını da üretir. Dosya, tasarlanmış bir
belge gibi değil, sıradan bir öğrenci ödevi gibi görünür.

- A4 kağıt, 2,5 cm kenar boşluğu, Times New Roman 12, tek satır aralığı, iki yana yaslı metin.
- Başlıklar düz kalın yazı. Word'ün başlık stilleri kullanılmaz, gezinti bölmesinde başlık
  ağacı çıkmaz.
- Belge dili Türkçe, böylece Word kelimelerin altını kırmızıyla çizmez.
- Tablolar 11 punto yazılır ve sayfa arasında bölünmez. Bir sayfaya sığmayacak kadar uzun bir
  tablo, satırları ortadan bölünmeden satır aralarından sonraki sayfaya geçer ve başlık satırı
  yeni sayfada tekrar eder.
- Şema ile altındaki açıklama aynı sayfada kalır.
- Ekler, örneğin bir deneyde yapay zekadan alınan cevaplar, biçim işaretleri yorumlanmadan
  olduğu gibi aktarılabilir.
- Kaynakça yeni sayfada başlar ve o sayfaya başka metin taşmaz.
- Dosya özelliklerinde yazar olarak senin adın görünür. Hiçbir araç adı geçmez.

Word kurulu bir Windows bilgisayarda skill sayfa sayısını gerçekten ölçer ve sayfa sınırını
aşarsa önce boşlukları daraltır. Metinden bir şey silmeden önce sana sorar.

## Kurulum

### Claude Code

```bash
npx skills add mustafa3817/cyan-humanize-skill --global --agent claude-code
```

Ya da depoyu doğrudan skill klasörüne indir:

```bash
git clone https://github.com/mustafa3817/cyan-humanize-skill.git ~/.claude/skills/cyan-humanize
```

Windows'ta (PowerShell):

```powershell
git clone https://github.com/mustafa3817/cyan-humanize-skill.git "$env:USERPROFILE\.claude\skills\cyan-humanize"
```

Kurduktan sonra Claude Code'u yeniden başlat ve `/cyan-humanize` yaz.

### Claude.ai ve Claude Desktop

[Son sürüm sayfasından](https://github.com/mustafa3817/cyan-humanize-skill/releases/latest)
`cyan-humanize.zip` dosyasını indir. **Ayarlar → Yetenekler (Capabilities) → Skills**
bölümünden yükle.

### ChatGPT

[Son sürüm sayfasından](https://github.com/mustafa3817/cyan-humanize-skill/releases/latest)
`cyan-humanize.zip` dosyasını indir. ChatGPT'de **Skills → Create → Upload from your computer**
adımlarıyla yükle. Tarama bitince skill kullanılabilir.

### Gemini

[Son sürüm sayfasından](https://github.com/mustafa3817/cyan-humanize-skill/releases/latest)
`cyan-humanize-gemini.zip` dosyasını indir. [gemini.google.com](https://gemini.google.com)
adresinde **Ayarlar → Skills → Upload** adımlarıyla yükle. Yükleme şimdilik yalnızca web
sitesinden yapılabiliyor; yüklenen skill mobil uygulamada da çalışır.

Zip dosyalarını açmadan, olduğu gibi yükle. Güncellemek için yeni zip'i indirip skill'i
yeniden yükle.

### Codex

```bash
npx skills add mustafa3817/cyan-humanize-skill --global --agent codex
```

### Gemini CLI

```bash
gemini skills install https://github.com/mustafa3817/cyan-humanize-skill.git
```

### Diğer araçlar

```bash
npx skills add mustafa3817/cyan-humanize-skill --global --agent '*'
```

Bu komut Skills CLI'nin desteklediği bütün araçlara kurar. İstersen [SKILL.md](SKILL.md)
dosyasını ve `scripts/` klasörünü aracının skill klasörüne kendin de kopyalayabilirsin.

### Hangi araçta neler çalışır

| Özellik | Claude Code, Codex, Gemini CLI | Claude.ai, ChatGPT | Gemini uygulaması |
|---|---|---|---|
| Metni insanlaştırma | Evet | Evet | Evet |
| Ödev yazımı | Evet | Evet | Evet |
| `.docx` üretimi | Evet | Evet, kendi ortamında | Kod çalıştırma desteğine bağlı |
| Word'de sayfa ölçümü | Windows'ta Word kuruluysa | Hayır | Hayır |

Sayfa ölçümü yapılamayan yerlerde dosyayı Word'de açıp sayfa sayısına kendin bak. Skill
ölçmediği bir sayfa sayısını doğrulanmış gibi söylemez.

## Kurallar

Kuralların tamamı [SKILL.md](SKILL.md) dosyasında. Özetle:

**Ses**
- Birinci tekil şahıs: "inceledim", "bence", "bulamadım".
- Kısa ve uzun cümleler karışık. Her paragraf aynı kalıpla kurulmaz.
- Tahmin doğal dille söylenir ("tahmin ediyorum"). "(tahmin)" gibi etiketler kullanılmaz.
- Bilginin kaynağı cümlenin içinde söylenir: "Şirketin açıklamasına göre".

**Metinde olmayanlar**
- Metin içi kaynak işaretleri: `(Yılmaz, 2019)`, `[1]`, `(Bölüm 7.1)`. Kaynaklar sondaki
  kaynakçada kalır.
- Parantezli İngilizce karşılıklar ve madde kısaltmaları: `(embedding)`, `(m. 5/2-c)`.
- Açılımı verilmeden kullanılan kısaltmalar.
- Uzun tire, noktalı virgül ve paragraf içinde kalın yazı.
- "Sonuç olarak", "Günümüzde", "kritik", "önemli bir rol oynar" gibi kalıplar.

**Yapı**

Kelimeleri düzeltmek yetmiyor. Yapay zeka yazısı en çok yapısından tanınıyor, skill bu
yüzden metne bir bütün olarak da bakıyor:
- Her paragrafın "bilinmiyor / bulamadım" diye bitmesine izin vermiyor. Bilinmeyenler tek
  bir kısa bölümde toplanıyor.
- "Buna X denir" kalıbını en fazla iki kez kullanıyor. Tanımları önce örnekle anlatıyor.
- Alt başlıkları bilerek farklı uzunlukta bırakıyor, her maddeyi aynı şablonla yazmıyor.
- "Öte yandan", "yine de" gibi dengeleyici kapanışları ve "X mi, Y mi, Z mi" sonlarını azaltıyor.
- Bir örneği rapor boyunca tekrar tekrar başka bölümlere bağlamıyor.

`check_text.py` bunların hepsini ayrı ayrı işaretliyor.

**Doğruluk**
- Okunmamış kaynak, uydurma sayı ya da alıntı eklenmez.
- Kullanıcının yapmadığı bir şey ona söyletilmez.
- Ödevin istediği bir kavram konuya uymuyorsa zorla uydurulmaz, uymadığı açıkça söylenir.

**Yapay zeka beyanı**
- İstersen kullandığın araçlar kaynakçaya APA biçiminde eklenir, altına kısa bir not yazılır:
  "Bu raporu hazırlarken … yapay zeka araçlarından yardım aldım."

## Yapay zeka dedektörleri

GPTZero, ZeroGPT, Copyleaks gibi araçlar Türkçede güvenilir değil. Aynı metne biri %10,
diğeri %80 diyebilir; tamamen insan yazısını da işaretleyebilirler. Cyan Humanize bir
dedektör skorunu düşürmek için değil, metnin senin sesine benzemesi için yazıldı. Kasıtlı
yazım hatası, harf değiştirme ya da görünmez karakter gibi hileler kullanmaz.

En etkili yol senin katkın: kendi örneğin, kendi gözlemin ve birkaç paragrafı kendi
cümlelerinle yeniden yazman.

## Dosyalar

```
cyan-humanize-skill/
├── SKILL.md              Yapay zekanın uyduğu talimatlar
├── ornek.md              Word dosyası için örnek işaretli metin
├── scripts/
│   ├── build_docx.py     İşaretli metinden .docx üretir (yalnızca Python standart kütüphanesi)
│   ├── check_text.py     Kalıpları, parantezleri, kaynak işaretlerini ve yapısal izleri bulur
│   └── measure.ps1       Word'de sayfa sayısını ve sayfa doluluğunu ölçer (Windows)
├── README.md
└── LICENSE
```

Betikleri kendin de çalıştırabilirsin:

```bash
python scripts/check_text.py rapor.md
python scripts/build_docx.py rapor.md Odev.docx --yazar "Ad Soyad" --kaynak-sirala
```

```powershell
powershell -File scripts\measure.ps1 -Path "C:\...\Odev.docx"
```

İşaretli metnin biçimi `scripts/build_docx.py` dosyasının başında ve [ornek.md](ornek.md)
dosyasında anlatılıyor.

## Sınırlamalar

- Yalnızca Türkçe metinler için yazıldı.
- Word dosyasındaki görseller yalnızca PNG olabilir.
- Kaynakça APA 7 biçimine göre düzenlenir.
- Hocan metin içi atıf istiyorsa, o ödev için "kaynak işareti yok" kuralını kaldırmasını
  skill'e söyle. Puan kaybetmemek kuraldan daha önemli.

## Lisans

[MIT](LICENSE)
