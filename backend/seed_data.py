import sqlite3
import os
import sys

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from database import get_db_connection

def seed_vocabulary():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM vocabulary;")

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
        ("Compromise", "Sistemi ele geçirmek, zarar vermek, tehlikeye atmak", "B2"),
        ("Adversary", "Siber saldırgan, düşman, rakip", "B2"),
        ("Breach", "Veri ihlali, güvenlik duvarını yarıp geçme", "B2"),
        ("Authentication", "Kimlik doğrulama (Kullanıcı kanıtlama süreci)", "B1"),
        ("Authorization", "Yetkilendirme (Hangi kaynağa erişebileceği izni)", "B1"),
        ("Tamper", "Veriyi/Sistemi izinsiz değiştirmek, kurcalamak", "B2"),
        ("Ransomware", "Fidye yazılımı", "B1"),
        ("Phishing", "Oltalama saldırısı", "A2"),
        ("Prevalence", "Yaygınlık (Bir zafiyetin veya tehdidin görülme sıklığı)", "B2"),
        ("Compliance", "Mevzuata/Standartlara uygunluk (KVKK, ISO 27001 vb.)", "B2"), 
    ]
    general_words = [
        ("Commute", "Ev ile iş/okul arasında yolculuk etmek", "B1"),
        ("Approve", "Onaylamak, kabul etmek", "A2"),
        ("Subtle", "İnce, hemen fark edilmeyen, zekice", "B2"),
        ("Maintain", "Sürdürmek, korumak, bakımını yapmak", "B1"),
        ("Consequence", "Sonuç, netice", "B1"),
        ("Acquire", "Edinmek, kazanmak, ele geçirmek", "B2"),
        ("Accurate", "Doğru, kesin, hatasız", "B1"),
        ("Brief", "Kısa ve öz", "A2"),
        ("Crucial", "Çok önemli, kritik", "B1"),
        ("Interpret", "Yorumlamak, çevirmek", "B1")
    ]

    for word, meaning, level in cyber_words:
        cursor.execute("""
            INSERT INTO vocabulary (word, meaning, level, path_type) 
            VALUES (?, ?, ?, 'cybersecurity');
        """, (word, meaning, level))

    for word, meaning, level in general_words:
        cursor.execute("""
            INSERT INTO vocabulary (word, meaning, level, path_type) 
            VALUES (?, ?, ?, 'general');
        """, (word, meaning, level))

    conn.commit()
    conn.close()
    print("[+] Kelime havuzu başarıyla dolduruldu!")

def seed_grammar():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM grammar_examples;")

    cyber_grammar = [
        ("Passive Voice (Edilgen Çatı)", "cybersecurity", 
         "The firewall was bypassed by the attacker due to a misconfiguration.", 
         "Saldırgan tarafından, hatalı yapılandırma nedeniyle güvenlik duvarı atlatıldı."),
         
        ("Conditionals (Şart Kipleri)", "cybersecurity", 
         "If you don't patch the vulnerability, the system will be exploited.", 
         "Eğer zafiyeti kapatmazsanız, sistem sömürülecektir."),
         
        ("Present Perfect (Yakın Geçmiş Zaman)", "cybersecurity", 
         "The SOC team has already isolated the compromised machine.", 
         "SOC ekibi, ele geçirilen makineyi çoktan izole etti.")
    ]

    general_grammar = [
        ("Conditionals (Şart Kipleri)", "general", 
         "If I achieve a score of 90 on the exam, I will apply for government positions.", 
         "Eğer sınavdan 90 puan alırsam, devlet kadrolarına başvuracağım."),
         
        ("Gerunds & Infinitives", "general", 
         "Learning a new language requires practicing consistently every day.", 
         "Yeni bir dil öğrenmek, her gün istikrarlı bir şekilde pratik yapmayı gerektirir.")
    ]

    for topic, path, eng, tr in cyber_grammar + general_grammar:
        cursor.execute("""
            INSERT INTO grammar_examples (topic_name, path_type, english_sentence, turkish_translation)
            VALUES (?, ?, ?, ?);
        """, (topic, path, eng, tr))

    conn.commit()
    conn.close()
    print("[+] Gramer örnekleri başarıyla veritabanına enjekte edildi!")

if __name__ == "__main__":
    seed_vocabulary()
    seed_grammar()
