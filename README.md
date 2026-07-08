# 🔒 CyberLang: Siber Güvenlik ve İngilizce Öğrenme Platformu (Backend)

Bu proje, siber güvenlik dünyasındaki teknik terimleri ve günlük Oxford İngilizce kelimelerini akıllı bir şekilde harmanlayan, kendi kendini koruma yeteneğine sahip (Self-Defending) bir dil öğrenme platformunun backend altyapısıdır.

## 🚀 1. Gün Raporu: Kemik Yapı ve Siber Güvenlik Sıkılaştırması

Bugün projenin ana omurgası kuruldu ve siber saldırılara karşı ilk "Hardening" (Sıkılaştırma) işlemleri başarıyla tamamlandı.

### Yapılan Çalışmalar:
1. **İzole Geliştirme Ortamı:** Python 3.13 ortamında bağımlılıkların çakışmaması için `venv` ile izole bir oda kuruldu.
2. **Veritabanı Mimarisi (SQLite):** `users`, `vocabulary` ve `grammar_examples` tabloları parametrize edilerek oluşturuldu. SQL Injection zafiyetlerine karşı tüm sorgular korumaya alındı.
3. **Veri Enjeksiyonu (Data Seeding):** Siber güvenlik patikası için en kritik kelimeler (Mitigate, Exploit, Vulnerability vb.) ve günlük İngilizce kelimeleri veritabanına işlendi.
4. **WAF & DDoS Koruması (Middleware):** FastAPI altyapısına özel bir güvenlik duvarı örüldü. 1 saniyede 10'dan fazla istek atan IP adresleri otomatik olarak `BANNED_IPS` listesine alınarak sistem dışı bırakılıyor.
5. **Güvenli Sürüm Kontrolü:** `.gitignore` dosyası kurgulanarak kritik veritabanı ve sanal ortam dosyalarının dışarı sızması (Information Disclosure zafiyeti) engellendi.

## 🛠️ Teknolojiler
* **FastAPI** (Jet hızında, asenkron API motoru)
* **SQLite3** (Hafif ve güvenli veritabanı)
* **Uvicorn** (Asenkron sunucu)
* **Git** (Sürüm kontrolü)
