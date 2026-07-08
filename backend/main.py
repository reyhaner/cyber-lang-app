import sys
import os
import time
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

from database import get_db_connection

app = FastAPI(title="CyberLang API (Secured)")

# 🛡️ GÜVENLİK VERİ YAPILARI (Hafızada Tutulur)
REQUEST_LOGS = {}  # Hangi IP, ne zaman istek attı? {ip: [timestamp1, timestamp2]}
BANNED_IPS = set() # Banlanan IP'lerin listesi

class UserRegister(BaseModel):
    username: str
    selected_path: str

# 🕵️‍♀️ GÜVENLİK DUVARI (MIDDLEWARE) - Her istek önce buradan geçer!
@app.middleware("http")
async def siber_guvenlik_duvari(request: Request, call_next):
    client_ip = request.client.host
    current_time = time.time()

    # 1. Kontrol: IP zaten banlı listesinde mi?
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
    return {"status": "online", "message": "CyberLang API (WAF Korumalı) Aktif!"}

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
