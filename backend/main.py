import sys
import os
import time
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from database import get_db_connection

app = FastAPI(title="CyberLang API (Secured)")

# 🌐 CORS Köprüsü Ekledik
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🛡️ GÜVENLİK VERİ YAPILARI (Hafızada Tutulur)
REQUEST_LOGS = {}  
BANNED_IPS = set() 

class UserRegister(BaseModel):
    username: str
    selected_path: str

# 🕵️‍♀️ GÜVENLİK DUVARI (MIDDLEWARE) - Her istek önce buradan geçer!
@app.middleware("http")
async def siber_guvenlik_duvari(request: Request, call_next):
    client_ip = request.client.host
    current_time = time.time()

    # 1. Kontrol: IP zaten banlı listesinde mi? (Kesilen kısım onarıldı)
    if client_ip in BANNED_IPS:
        raise HTTPException(status_code=403, detail="IP adresiniz siber tehdit şüphesiyle BANLANMIŞTIR!")

    # 2. Kontrol: Hız Sınırlama (DDoS / Rate Limit)
    if client_ip not in REQUEST_LOGS:
        REQUEST_LOGS[client_ip] = []

    # Son 1 saniye içindeki istekleri filtrele
    REQUEST_LOGS[client_ip] = [t for t in REQUEST_LOGS[client_ip] if current_time - t < 1.0]
    REQUEST_LOGS[client_ip].append(current_time)

    # Eğer 1 saniyede 10'dan fazla istek atarsa BANLA!
    if len(REQUEST_LOGS[client_ip]) > 10:
        BANNED_IPS.add(client_ip)
        print(f"[🚨] TEHDİT ALGILANDI: {client_ip} DDoS şüphesiyle banlandı!")
        raise HTTPException(status_code=429, detail="Çok fazla istek! Saldırı şüphesiyle banlandınız.")

    response = await call_next(request)
    return response


@app.get("/")
def read_root():
    return {"status": "online", "message": "CyberLang API (WAF ve CORS Korumalı) Aktif!"}

@app.get("/vocabulary/{path_type}/{level}")
def get_vocabulary(path_type: str, level: str):
    if path_type not in ['general', 'cybersecurity']:
        raise HTTPException(status_code=400, detail="Geçersiz patika türü!")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    # SQL Injection Korumalı Parametrik Sorgu
    cursor.execute(
        "SELECT id, word, meaning, level, path_type FROM vocabulary WHERE path_type = ? AND level = ?", 
        (path_type, level.upper())
    )
    words = cursor.fetchall()
    conn.close()
    return [dict(word) for word in words]
@app.get("/grammar/{path_type}")
def get_grammar_examples(path_type: str):
    """Seçilen patikaya göre gramer örneklerini getirir."""
    if path_type not in ['general', 'cybersecurity']:
        raise HTTPException(status_code=400, detail="Geçersiz patika türü!")
        
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, topic_name, english_sentence, turkish_translation FROM grammar_examples WHERE path_type = ?", 
        (path_type,)
    )
    examples = cursor.fetchall()
    conn.close()
    return [dict(ex) for ex in examples]




@app.post("/users/register")
def register_user(user: UserRegister):
    """Kullanıcı adını ve seçtiği patikayı veritabanına güvenli bir şekilde kaydeder."""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # SQL Injection korumalı parametrik kayıt sorgusu
    cursor.execute(
        "INSERT INTO users (username, selected_path) VALUES (?, ?)",
        (user.username, user.selected_path)
    )
    
    conn.commit()
    conn.close()
    return {"status": "success", "message": f"Kullanıcı {user.username} başarıyla {user.selected_path} patikasına kaydedildi!"}
