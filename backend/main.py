from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserRegister(BaseModel):
    username: str
    selected_path: str

class LearnItem(BaseModel):
    username: str
    item_id: int
    item_type: str 

def get_db():
    conn = sqlite3.connect("cyberlang.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.post("/users/register")
def register_user(user: UserRegister):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO users (username, selected_path) VALUES (?, ?)", (user.username, user.selected_path))
    conn.commit()
    conn.close()
    return {"status": "success"}

@app.get("/vocabulary/{username}/{path_type}")
def get_daily_vocabulary(username: str, path_type: str):
    conn = get_db()
    cursor = conn.cursor()   
    # 🔍 1. ADIM: Muhafız devreye giriyor. Kullanıcının BUGÜN öğrendiği toplam satırı sayıyor.
    cursor.execute("""
        SELECT COUNT(*) FROM learned_items 
        WHERE username = ? AND learned_date = CURRENT_DATE
    """, (username,))
    
    today_count = cursor.fetchone()[0]
    
    # 🔍 2. ADIM: Eğer sayı 10 veya daha fazlaysa, hiç kelime aramadan tüneli kapat ve boş liste gönder!
    if today_count >= 10:
        conn.close()
        return [] 
        
    # 🔍 3. ADIM: Sınır aşılmadıysa, normal kelime getirme sorgumuz çalışıyor:
    cursor.execute("""
        SELECT id, word, meaning, level, sample_sentence, sentence_translation 
        FROM vocabulary 
        WHERE path_type = ? 
        AND id NOT IN (SELECT item_id FROM learned_items WHERE username = ? AND item_type = 'word')
        ORDER BY RANDOM()
        LIMIT 10
    """, (path_type, username))
    
    words = cursor.fetchall()
    conn.close()
    return [dict(w) for w in words] 

@app.get("/phrases/{username}/{path_type}")
def get_daily_phrases(username: str, path_type: str):
    conn = get_db()
    cursor = conn.cursor()
    
    # 🔍 KİLİT KONTROLÜ: Kullanıcının BUGÜN öğrendiği toplam öge sayısını sayıyoruz
    cursor.execute("""
        SELECT COUNT(*) FROM learned_items 
        WHERE username = ? AND learned_date = CURRENT_DATE
    """, (username,))
    
    today_count = cursor.fetchone()[0]
    
    # Eğer bugün toplamda 10 ögeye ulaşıldıysa kalıp kapısını da kilitle!
    if today_count >= 10:
        conn.close()
        return []
        
    # Sınır aşılmadıysa normal kalıp getirme sorgusu çalışıyor:
    cursor.execute("""
        SELECT id, phrase, meaning, sample_usage, usage_translation 
        FROM phrases 
        WHERE path_type = ? 
        AND id NOT IN (SELECT item_id FROM learned_items WHERE username = ? AND item_type = 'phrase')
        ORDER BY RANDOM()
        LIMIT 10
    """, (path_type, username))
    
    phrases = cursor.fetchall()
    conn.close()
    return [dict(p) for p in phrases]

@app.post("/items/learn")
def learn_item(data: LearnItem):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT OR IGNORE INTO learned_items (username, item_id, item_type) VALUES (?, ?, ?)", (data.username, data.item_id, data.item_type))
    conn.commit()
    conn.close()
    return {"status": "success"}

# 📊 YENI: ÖĞRENİLENLERİ LİSTELEYEN ARŞİV UCU
@app.get("/items/archive/{username}")
def get_user_archive(username: str):
    conn = get_db()
    cursor = conn.cursor()
    
    # Öğrenilen kelimeleri getir
    cursor.execute("""
        SELECT v.id, v.word as title, v.meaning, 'Kelime' as type 
        FROM vocabulary v 
        JOIN learned_items l ON v.id = l.item_id 
        WHERE l.username = ? AND l.item_type = 'word'
    """, (username,))
    words = [dict(row) for row in cursor.fetchall()]
    
    # Öğrenilen kalıpları getir
    cursor.execute("""
        SELECT p.id, p.phrase as title, p.meaning, 'Kalıp (Phrase)' as type 
        FROM phrases p 
        JOIN learned_items l ON p.id = l.item_id 
        WHERE l.username = ? AND l.item_type = 'phrase'
    """, (username,))
    phrases = [dict(row) for row in cursor.fetchall()]
    
    conn.close()
    return {"archive": words + phrases}
