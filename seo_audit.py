"""
Basit SEO Audit Aracı
----------------------
Verilen bir URL için temel on-page SEO kontrollerini yapar:
- Title tag (varlığı ve uzunluğu)
- Meta description (varlığı ve uzunluğu)
- H1 etiketleri (sayısı)
- Görsellerde alt text eksikliği
- İç / dış link sayısı
- HTTPS kontrolü
- robots.txt ve sitemap.xml varlığı
- Viewport meta tag (mobil uyum)
- Sayfa yükleme süresi

Kullanım:
    python seo_audit.py https://ornek-site.com
"""

import sys
import time
import csv
from urllib.parse import urlparse, urljoin

import requests
from bs4 import BeautifulSoup


class SEOAuditor:
    def __init__(self, url):
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        self.url = url
        self.domain = urlparse(url).netloc
        self.soup = None
        self.load_time = None
        self.results = []

    def fetch(self):
        headers = {"User-Agent": "Mozilla/5.0 (SEO-Audit-Tool/1.0)"}
        start = time.time()
        response = requests.get(self.url, headers=headers, timeout=10)
        self.load_time = round(time.time() - start, 2)
        response.raise_for_status()
        # Karakter kodlamasını içerikten tespit et (Türkçe karakterlerin bozulmaması için)
        self.soup = BeautifulSoup(response.content, "html.parser")
        return response

    def add_result(self, check, status, detail):
        # status: "OK", "WARN", "FAIL"
        self.results.append({"check": check, "status": status, "detail": detail})

    def check_https(self):
        if self.url.startswith("https://"):
            self.add_result("HTTPS", "OK", "Site HTTPS kullanıyor.")
        else:
            self.add_result("HTTPS", "FAIL", "Site HTTPS kullanmıyor, güvenlik ve SEO için önemli.")

    def check_title(self):
        title_tag = self.soup.find("title")
        if not title_tag or not title_tag.text.strip():
            self.add_result("Title Tag", "FAIL", "Title etiketi bulunamadı.")
            return
        title = title_tag.text.strip()
        length = len(title)
        if 50 <= length <= 60:
            self.add_result("Title Tag", "OK", f"'{title}' ({length} karakter)")
        else:
            self.add_result("Title Tag", "WARN", f"'{title}' ({length} karakter) - ideal aralık 50-60")

    def check_meta_description(self):
        meta = self.soup.find("meta", attrs={"name": "description"})
        if not meta or not meta.get("content", "").strip():
            self.add_result("Meta Description", "FAIL", "Meta description bulunamadı.")
            return
        content = meta["content"].strip()
        length = len(content)
        if 150 <= length <= 160:
            self.add_result("Meta Description", "OK", f"{length} karakter")
        else:
            self.add_result("Meta Description", "WARN", f"{length} karakter - ideal aralık 150-160")

    def check_h1(self):
        h1_tags = self.soup.find_all("h1")
        count = len(h1_tags)
        if count == 1:
            self.add_result("H1 Etiketi", "OK", f"1 adet H1 bulundu: '{h1_tags[0].text.strip()[:60]}'")
        elif count == 0:
            self.add_result("H1 Etiketi", "FAIL", "Sayfada H1 etiketi yok.")
        else:
            self.add_result("H1 Etiketi", "WARN", f"{count} adet H1 var, ideal olan tek H1 kullanmaktır.")

    def check_alt_texts(self):
        images = self.soup.find_all("img")
        missing = [img for img in images if not img.get("alt", "").strip()]
        total = len(images)
        if total == 0:
            self.add_result("Görsel Alt Text", "WARN", "Sayfada görsel bulunamadı.")
        elif not missing:
            self.add_result("Görsel Alt Text", "OK", f"Tüm {total} görselde alt text mevcut.")
        else:
            self.add_result("Görsel Alt Text", "WARN", f"{len(missing)}/{total} görselde alt text eksik.")

    def check_links(self):
        links = self.soup.find_all("a", href=True)
        internal, external = 0, 0
        for link in links:
            href = link["href"]
            full_url = urljoin(self.url, href)
            if self.domain in urlparse(full_url).netloc:
                internal += 1
            elif full_url.startswith("http"):
                external += 1
        self.add_result("Linkler", "OK", f"{internal} iç link, {external} dış link bulundu.")

    def check_viewport(self):
        viewport = self.soup.find("meta", attrs={"name": "viewport"})
        if viewport:
            self.add_result("Mobil Uyum (Viewport)", "OK", "Viewport meta tag mevcut.")
        else:
            self.add_result("Mobil Uyum (Viewport)", "FAIL", "Viewport meta tag bulunamadı.")

    def check_robots_and_sitemap(self):
        base = f"{urlparse(self.url).scheme}://{self.domain}"
        for path, name in [("/robots.txt", "robots.txt"), ("/sitemap.xml", "sitemap.xml")]:
            try:
                r = requests.get(base + path, timeout=5)
                if r.status_code == 200:
                    self.add_result(name, "OK", f"{name} bulundu.")
                else:
                    self.add_result(name, "WARN", f"{name} bulunamadı (status: {r.status_code}).")
            except requests.RequestException:
                self.add_result(name, "WARN", f"{name} kontrol edilemedi.")

    def check_load_time(self):
        if self.load_time <= 1.5:
            self.add_result("Sayfa Yükleme Süresi", "OK", f"{self.load_time} saniye")
        elif self.load_time <= 3:
            self.add_result("Sayfa Yükleme Süresi", "WARN", f"{self.load_time} saniye - iyileştirilebilir")
        else:
            self.add_result("Sayfa Yükleme Süresi", "FAIL", f"{self.load_time} saniye - yavaş")

    def run_all_checks(self):
        self.fetch()
        self.check_https()
        self.check_title()
        self.check_meta_description()
        self.check_h1()
        self.check_alt_texts()
        self.check_links()
        self.check_viewport()
        self.check_robots_and_sitemap()
        self.check_load_time()
        return self.results

    def print_report(self):
        symbols = {"OK": "✅", "WARN": "⚠️ ", "FAIL": "❌"}
        print(f"\n📊 SEO Audit Raporu: {self.url}\n" + "=" * 60)
        for r in self.results:
            print(f"{symbols[r['status']]} {r['check']}: {r['detail']}")
        print("=" * 60)
        ok = sum(1 for r in self.results if r["status"] == "OK")
        warn = sum(1 for r in self.results if r["status"] == "WARN")
        fail = sum(1 for r in self.results if r["status"] == "FAIL")
        print(f"Toplam: {ok} OK, {warn} Uyarı, {fail} Hata\n")

    def export_csv(self, filename="seo_report.csv"):
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["check", "status", "detail"])
            writer.writeheader()
            writer.writerows(self.results)
        print(f"📁 Rapor CSV olarak kaydedildi: {filename}")


def main():
    if len(sys.argv) < 2:
        print("Kullanım: python seo_audit.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    auditor = SEOAuditor(url)

    try:
        auditor.run_all_checks()
    except requests.RequestException as e:
        print(f"❌ Siteye ulaşılamadı: {e}")
        sys.exit(1)

    auditor.print_report()
    auditor.export_csv()


if __name__ == "__main__":
    main()
