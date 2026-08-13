# 🔍 SEO Audit Tool

Herhangi bir web sitesinin URL'sini alıp temel **on-page SEO** kontrollerini otomatik olarak yapan, sonuçları hem terminale hem de CSV dosyasına raporlayan basit bir Python aracı.

Bu proje, SEO eğitiminde öğrendiğim kavramları (title/meta optimizasyonu, teknik SEO, mobil uyum, sayfa hızı vb.) pratiğe dökmek amacıyla geliştirilmiştir.

## ✨ Özellikler

Araç aşağıdaki kontrolleri otomatik olarak yapar:

| Kontrol | Açıklama |
|---|---|
| **Title Tag** | Var mı, uzunluğu ideal aralıkta mı (50-60 karakter) |
| **Meta Description** | Var mı, uzunluğu ideal aralıkta mı (150-160 karakter) |
| **H1 Etiketi** | Sayfada kaç adet H1 var (ideal: 1 adet) |
| **Görsel Alt Text** | Alt text'i eksik görseller |
| **İç/Dış Linkler** | Sayfadaki link sayısı ve dağılımı |
| **HTTPS** | Site güvenli bağlantı kullanıyor mu |
| **Mobil Uyum** | Viewport meta tag mevcut mu |
| **robots.txt / sitemap.xml** | Bu dosyalar mevcut mu |
| **Sayfa Yükleme Süresi** | Basit yanıt süresi ölçümü |

## 🚀 Kurulum

```bash
git clone https://github.com/kullanici-adin/seo-audit-tool.git
cd seo-audit-tool
pip install -r requirements.txt
```

## 📖 Kullanım

```bash
python seo_audit.py https://ornek-site.com
```

**Örnek çıktı:**

```
📊 SEO Audit Raporu: https://ornek-site.com
============================================================
✅ HTTPS: Site HTTPS kullanıyor.
✅ Title Tag: 'Örnek Site - Ana Sayfa' (50 karakter)
⚠️  Meta Description: 130 karakter - ideal aralık 150-160
✅ H1 Etiketi: 1 adet H1 bulundu
⚠️  Görsel Alt Text: 1/2 görselde alt text eksik.
✅ Linkler: 12 iç link, 3 dış link bulundu.
✅ Mobil Uyum (Viewport): Viewport meta tag mevcut.
⚠️  robots.txt: robots.txt bulunamadı (status: 404).
✅ sitemap.xml: sitemap.xml bulundu.
✅ Sayfa Yükleme Süresi: 0.45 saniye
============================================================
Toplam: 6 OK, 3 Uyarı, 0 Hata

📁 Rapor CSV olarak kaydedildi: seo_report.csv
```

Çalıştırma sonunda `seo_report.csv` dosyası oluşturulur; bu dosyayı Excel/Google Sheets ile açıp daha detaylı analiz yapabilir veya müşteri/rapor sunumlarında kullanabilirsiniz.

## 🛠️ Kullanılan Teknolojiler

- **Python 3**
- [`requests`](https://docs.python-requests.org/) — HTTP istekleri için
- [`BeautifulSoup4`](https://www.crummy.com/software/BeautifulSoup/) — HTML parse etmek için

## 🗺️ Geliştirme Fikirleri (Roadmap)

- [ ] Birden fazla sayfayı (site geneli) tarayan mod
- [ ] Basit bir web arayüzü (Flask/Streamlit)
- [ ] PageSpeed Insights API entegrasyonu ile daha gerçekçi hız ölçümü
- [ ] Anahtar kelime yoğunluğu analizi
- [ ] Kırık link (broken link) kontrolü

## 📄 Lisans

MIT License — özgürce kullanabilir, geliştirebilirsiniz.

---

*Bu proje, SEO eğitimimde öğrendiğim temel kavramları pratiğe dökmek amacıyla geliştirilmiştir.*
