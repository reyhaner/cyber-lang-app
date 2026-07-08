import sqlite3
from database import get_db_connection

def seed_vocabulary():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Önce tablonun içini temizleyelim ki mükerrer (çift) veri olmasın
    cursor.execute("DELETE FROM vocabulary;")

    # 1. SİBER GÜVENLİK PATİKASI KELİMELERİ (En Kritik Terimler)
    cyber_words = [
        ("Vulnerability", "Zafiyet, Güvenlik Açığı", "B1"),
        ("Mitigate", "Hafifletmek, Etkisini Azaltmak (Risk azaltma)", "B2"),
        ("Exfiltrate", "Veriyi dışarı sızdırmak/çıkarmak", "B2"),
        ("Exploit", "Zafiyeti sömürmek, kötüye kullanmak", "B1"),
        ("Obfuscation", "Kod gizleme, anlaşılmaz hale getirme", "B2"),
        ("Remediation", "Zafiyeti giderme, iyileştirme", "B2"),
        ("Credential", "Kimlik bilgisi (Kullanıcı adı/Şifre)", "B1"),
        ("Payload", "Saldırı kodu, zafiyet sonrası çalışan zararlı kısım", "B1"),
        ("Persistence", "Kalıcılık sağlama (Sistemde kalıcı olma)", "B2"),
        ("Privilege Escalation", "Yetki Yükseltme (Normal kullanıcıdan Root/Admin olma)", "B2")
    ]

    # 2. GÜNLÜK İNGİLİZCE PATİKASI KELİMELERİ (Oxford En Kritik Kelimeler)
    general_words = [
        ("Commute", "Ev ile iş/okul arasında yolculuk etmek", "B1"),
        ("Approve", "Onaylamak, kabul etmek", "A2"),
        ("Subtle", "İnce, hemen fark edilmeyen, zekice", "B2"),
        ("Maintain", "Sürdürmek, korumak, bakımını yapmak", "B1"),
        ("Consequence", "Sonuç, netice", "B1"),
        ("Acquire", "Edebinmek, kazanmak, ele geçirmek", "B2"),
        ("Accurate", "Doğru, kesin, hatasız", "B1"),
        ("Brief", "Kısa ve öz", "A2"),
        ("Crucial", "Çok önemli, kritik", "B1"),
        ("Interpret", "Yorumlamak, çevirmek", "B1")
    ]

    # Siber Güvenlik kelimelerini veritabanına ekliyoruz
    for word, meaning, level in cyber_words:
        cursor.execute("""
            INSERT INTO vocabulary (word, meaning, level, path_type) 
            VALUES (?, ?, ?, 'cybersecurity');
        """, (word, meaning, level))

    # Günlük İngilizce kelimelerini veritabanına ekliyoruz
    for word, meaning, level in general_words:
        cursor.execute("""
            INSERT INTO vocabulary (word, meaning, level, path_type) 
            VALUES (?, ?, ?, 'general');
        """, (word, meaning, level))

    conn.commit()
    conn.close()
    print("[+] Kelime havuzu başarıyla dolduruldu!")

if __name__ == "__main__":
    seed_vocabulary()
