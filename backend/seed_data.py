import sqlite3

def seed_everything():
    conn = sqlite3.connect("cyberlang.db")
    cursor = conn.cursor()

    # Eski tabloları temizle
    cursor.execute("DROP TABLE IF EXISTS users;")
    cursor.execute("DROP TABLE IF EXISTS vocabulary;")
    cursor.execute("DROP TABLE IF EXISTS phrases;")
    cursor.execute("DROP TABLE IF EXISTS learned_items;")
    
    # Temel Tablolar
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT NOT NULL, selected_path TEXT NOT NULL);")
    
    cursor.execute("""
        CREATE TABLE vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL,
            meaning TEXT NOT NULL,
            level TEXT NOT NULL,
            path_type TEXT NOT NULL,
            sample_sentence TEXT,
            sentence_translation TEXT
        );
    """)

    # Kalıplar Tablosu (Phrases)
    cursor.execute("""
        CREATE TABLE phrases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phrase TEXT NOT NULL,
            meaning TEXT NOT NULL,
            path_type TEXT NOT NULL,
            sample_usage TEXT,
            usage_translation TEXT
        );
    """)

    # 🔒 GÜNCELLENEN KISIM: Ortak Öğrenilenler Tablosuna learned_date (Tarih) eklendi
    cursor.execute("""
        CREATE TABLE learned_items (
            username TEXT NOT NULL,
            item_id INTEGER NOT NULL,
            item_type TEXT NOT NULL,
            learned_date TEXT DEFAULT CURRENT_DATE,
            PRIMARY KEY (username, item_id, item_type)
        );
    """)

    # 🛡️ SİBER GÜVENLİK KELİMELERİ
    cyber_words = [
        ("Vulnerability", "Zafiyet, Güvenlik Açığı", "B1", "cybersecurity", "The audit revealed a vulnerability.", "Denetim bir zafiyet ortaya çıkardı."),
        ("Mitigate", "Hafifletmek, Azaltmak", "B2", "cybersecurity", "We must mitigate the attack risk.", "Saldırı riskini azaltmalıyız."),
        ("Exfiltrate", "Veriyi dışarı sızdırmak", "B2", "cybersecurity", "They tried to exfiltrate database records.", "Veritabanı kayıtlarını dışarı sızdırmaya çalıştılar."),
        ("Exploit", "Zafiyeti sömürmek", "B1", "cybersecurity", "Hackers exploit unpatched software.", "Hackerlar güncellenmemiş yazılımları sömürür."),
        ("Persistence", "Sistemde kalıcılık sağlama", "B2", "cybersecurity", "The malware established persistence.", "Zararlı yazılım kalıcılık sağladı."),
        ("Privilege Escalation", "Yetki Yükseltme", "B2", "cybersecurity", "The attacker performed privilege escalation.", "Saldırgan yetki yükseltme gerçekleştirdi."),
        ("Compromise", "Sistemi ele geçirmek / Zarar vermek", "B2", "cybersecurity", "The network was compromised.", "Ağ ele geçirildi / zarar gördü."),
        ("Obfuscation", "Kod gizleme / Anlaşılmaz yapma", "B2", "cybersecurity", "Obfuscation hides the malicious intent.", "Kod gizleme zararlı niyeti saklar."),
        ("Tamper", "Veriyi kurcalamak / İzinsiz değiştirmek", "B2", "cybersecurity", "Do not tamper with firewall logs.", "Firewall loglarını kurcalamayın."),
        ("Breach", "Veri ihlali / Güvenlik duvarını aşma", "B2", "cybersecurity", "A major data breach occurred last night.", "Dün gece büyük bir veri ihlali meydana geldi."),
        ("Adversary", "Siber saldırgan, rakip, düşman", "B2", "cybersecurity", "Know your adversary to defend better.", "Daha iyi savunmak için saldırganını tanı."),
        ("Payload", "Saldırı kodu, zararlı kısım", "B1", "cybersecurity", "The payload executed successfully.", "Saldırı kodu başarıyla çalıştırıldı.")
    ]
    for item in cyber_words:
        cursor.execute("INSERT INTO vocabulary (word, meaning, level, path_type, sample_sentence, sentence_translation) VALUES (?, ?, ?, ?, ?, ?)", item)

    # 🌍 GENEL İNGİLİZCE KELİMELERİ
    general_words = [
        ("Commute", "Ev ile iş arasında yolculuk etmek", "B2", "general", "My daily commute takes an hour.", "Günlük iş yolculuğum bir saat sürüyor."),
        ("Maintain", "Sürdürmek, korumak, bakım yapmak", "B2", "general", "Maintain regular data backups.", "Düzenli veri yedeklemelerini koruyun."),
        ("Subtle", "İnce, hemen göze çarpmayan", "B2", "general", "There was a subtle change in the system.", "Sistemde hemen göze çarpmayan bir değişiklik vardı."),
        ("Enhance", "Geliştirmek, değer katmak", "B2", "general", "Participating in CTFs will enhance your skills.", "CTF'lere katılmak becerilerinizi geliştirecektir."),
        ("Accurate", "Doğru, kesin, hatasız", "B2", "general", "We need accurate log analysis.", "Doğru log analizine ihtiyacımız var."),
        ("Acquire", "Edinmek, kazanmak", "B2", "general", "You will acquire new skills here.", "Burada yeni beceriler edineceksiniz.")
    ]
    for item in general_words:
        cursor.execute("INSERT INTO vocabulary (word, meaning, level, path_type, sample_sentence, sentence_translation) VALUES (?, ?, ?, ?, ?, ?)", item)

    # 🛡️ SİBER GÜVENLİK KALIPLARI (Phrases)
    cyber_phrases = [
        ("In accordance with", "-e uygun olarak / doğrultusunda", "cybersecurity", "The review was done in accordance with ISO 27001.", "İnceleme, ISO 27001'e uygun olarak yapıldı."),
        ("Keep an eye out for", "-e karşı gözünü dört açmak / dikkat etmek", "cybersecurity", "Keep an eye out for unusual traffic patterns.", "Sıra dışı trafik hareketlerine karşı gözünüzü dört açın."),
        ("In the event of", "-durumunda / halinde", "cybersecurity", "In the event of a breach, isolate the server.", "Bir ihlal durumunda sunucuyu izole edin."),
        ("Take counter-measures", "Karşı önlemler almak", "cybersecurity", "We must take counter-measures immediately.", "Acilen karşı önlemler almalıyız."),
        ("In bulk", "Toplu halde / Toptan", "cybersecurity", "The hacker downloaded user credentials in bulk.", "Hacker, kullanıcı kimlik bilgilerini toplu halde indirdi.")
    ]
    for item in cyber_phrases:
        cursor.execute("INSERT INTO phrases (phrase, meaning, path_type, sample_usage, usage_translation) VALUES (?, ?, ?, ?, ?)", item)

    # 🌍 GÜNLÜK KONUŞMA KALIPLARI
    general_phrases = [
        ("By the way", "Bu arada / Aklıma gelmişken", "general", "By the way, did you check the logs?", "Bu arada, logları kontrol ettin mi?"),
        ("As far as I know", "Bildiğim kadarıyla", "general", "As far as I know, the system is secure.", "Bildiğim kadarıyla sistem güvenli."),
        ("Keep in touch", "İletişimde kalmak", "general", "Let's keep in touch after the training.", "Eğitimden sonra iletişimde kalalım."),
        ("Make sure", "Emin olmak / Garantiye almak", "general", "Make sure you save your token.", "Token'ınızı kaydettiğinizden emin olun."),
        ("On behalf of", "-adına / -ın yerine", "general", "I am speaking on behalf of the SOC team.", "SOC (Güvenlik Operasyon) ekibi adına konuşuyorum.")
    ]
    for item in general_phrases:
        cursor.execute("INSERT INTO phrases (phrase, meaning, path_type, sample_usage, usage_translation) VALUES (?, ?, ?, ?, ?)", item)

    conn.commit()
    conn.close()
    print("[+] Kelimeler ve Kalıplar başarıyla yüklendi!")

if __name__ == "__main__":
    seed_everything()
