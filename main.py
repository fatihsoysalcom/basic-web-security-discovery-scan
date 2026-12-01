import urllib.request
import urllib.error
import sys

def check_url_security(url):
    """
    Performs basic security-related checks on a given URL.
    This simulates a very rudimentary "discovery" phase in bug bounty.
    """
    print(f"Hedef URL: {url}\n") # Target URL

    try:
        # 1. Ana URL'yi kontrol et ve başlıkları incele
        print("1. Ana URL ve Güvenlik Başlıkları Kontrolü:")
        req = urllib.request.Request(url, headers={'User-Agent': 'BugBountyScout/1.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            print(f"  HTTP Durum Kodu: {response.getcode()}")
            headers = response.info()

            # Güvenlik başlıklarını kontrol et - Bu, bir güvenlik duruşu keşfidir.
            # Checking security headers - This is a discovery of security posture.
            security_headers = {
                'X-Frame-Options': 'Clickjacking koruması için önemlidir.',
                'Content-Security-Policy': 'XSS ve veri enjeksiyonu saldırılarını azaltır.',
                'Strict-Transport-Security': 'HTTPS kullanımını zorlar.',
                'X-Content-Type-Options': 'MIME tipi koklama saldırılarını önler.',
                'X-XSS-Protection': 'Tarayıcıda XSS filtresini etkinleştirir (modern tarayıcılarda daha az önemli).',
            }

            found_security_headers = False
            for header, desc in security_headers.items():
                if header in headers:
                    print(f"  ✅ Başlık '{header}' bulundu: {headers[header]} ({desc})")
                    found_security_headers = True
                else:
                    print(f"  ❌ Başlık '{header}' bulunamadı. ({desc})")
            if not found_security_headers:
                print("  ⚠️ Önemli güvenlik başlıklarından hiçbiri bulunamadı. Bu bir güvenlik zafiyeti işareti olabilir.")

            print("\n")

        # 2. robots.txt ve sitemap.xml varlığını kontrol et
        # Checking for robots.txt and sitemap.xml - Basic reconnaissance for discovery.
        print("2. Keşif Dosyaları Kontrolü (robots.txt, sitemap.xml):")
        for path in ['/robots.txt', '/sitemap.xml']:
            target_path = url.rstrip('/') + path
            try:
                req_path = urllib.request.Request(target_path, headers={'User-Agent': 'BugBountyScout/1.0'})
                with urllib.request.urlopen(req_path, timeout=5) as res_path:
                    if res_path.getcode() == 200:
                        # For simplicity, we just check existence and size, not full content parsing.
                        print(f"  ✅ '{path}' bulundu. İçerik boyutu: {len(res_path.read())} byte.")
                    else:
                        print(f"  ❌ '{path}' bulunamadı veya erişilemedi (HTTP {res_path.getcode()}).")
            except urllib.error.HTTPError as e:
                print(f"  ❌ '{path}' bulunamadı veya erişilemedi (HTTP {e.code}).")
            except urllib.error.URLError as e:
                print(f"  ❌ '{path}' erişilemedi: {e.reason}")
            except Exception as e:
                print(f"  ❌ '{path}' kontrol edilirken bir hata oluştu: {e}")
        print("\n")

    except urllib.error.HTTPError as e:
        print(f"Hata: URL'ye erişilemedi (HTTP {e.code}). Lütfen URL'yi kontrol edin.")
    except urllib.error.URLError as e:
        print(f"Hata: URL'ye erişilemedi: {e.reason}. Ağ bağlantınızı veya URL'yi kontrol edin.")
    except Exception as e:
        print(f"Beklenmeyen bir hata oluştu: {e}")

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Kullanım: python main.py <hedef_url>")
        print("Örnek: python main.py https://www.example.com")
        sys.exit(1)

    target_url = sys.argv[1]
    check_url_security(target_url)
