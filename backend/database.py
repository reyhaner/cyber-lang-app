import sqlite3

# Veritabanı dosyasının yerini sabitliyoruz
DB_NAME = "backend/cyber_lang.db"

def get_db_connection():
    """Veritabanına bağlantı açar ve verileri isimleriyle okumamızı sağlar."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row 
    return conn

def create_tables():
    """Uygulama için gerekli tabloları (Kullanıcı, Kelime, Gramer) oluşturur."""
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Kullanıcı Ayarları Tablosu
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            current_level TEXT DEFAULT 'A1',
            selected_path TEXT DEFAULT 'general'
        );
    """)

    # 2. Kelime Havuzu
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT NOT NULL,
            meaning TEXT NOT NULL,
            level TEXT NOT NULL,          
            path_type TEXT NOT NULL,      -- 'general' veya 'cybersecurity'
            box_number INTEGER DEFAULT 1, 
            next_review_date TEXT         
        );
    """)

    # 3. Gramer Örnekleri Tablosu
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS grammar_examples (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic_name TEXT NOT NULL,     
            path_type TEXT NOT NULL,      
            english_sentence TEXT NOT NULL,
            turkish_translation TEXT NOT NULL
        );
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("[+] Veritabanı tabloları başarıyla oluşturuldu!")
