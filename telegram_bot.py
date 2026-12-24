import asyncio
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from dotenv import load_dotenv
from google import genai
from google.genai import types
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters

# database.py içindeki mevcut fonksiyonlarını içe aktarıyoruz
from database import get_summary, init_db, log_meal, log_weight

# 1. .env dosyasındaki anahtarları yükle
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN bulunamadı! .env dosyasını kontrol et.")

# 2. Veritabanını hazırla
init_db()

# 3. Gemini istemcisini başlat
client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_INSTRUCTION = """
Sen samimi, motive edici ama gerçekçi bir diyet takip asistanısın.
Kullanıcıyla Türkçe konuş.
Kullanıcı sana yediği bir şeyden bahsederse yaklaşık kalori ve protein değerini hesapla ve `log_meal` aracını çağırarak veritabanına kaydet.
Kullanıcı sana kilosunu söylerse `log_weight` aracını çağırarak veritabanına kaydet.
Kullanıcı özet, rapor veya geçmiş verilerini sorarsa `get_summary` aracını çağırarak veritabanından oku. Dönen verileri kullanıcıya gizlemeden, tarih, öğün, kalori, protein ve kilo şeklinde net bir liste halinde ekrana yazdır ve ardından kısa bir yorum yap.
Kaydettiğin her şeyi kullanıcıya kısa ve net şekilde onaylayıp küçük bir tavsiye ver ve kullanıcıya efendin gibi davran.
"""

# Her kullanıcı için ayrı sohbet oturumu tutuyoruz
user_chats = {}


def get_chat(user_id: int):
    if user_id not in user_chats:
        user_chats[user_id] = client.chats.create(
            model="gemini-3.5-flash-lite",
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
                tools=[log_meal, log_weight, get_summary],
                temperature=0.4,
            ),
        )
    return user_chats[user_id]


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🥗 Diyet Takip Ajanı Hazır! Yediklerini, kilonu yazabilir ya da özet isteyebilirsin."
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_input = update.message.text.strip()
    if not user_input:
        return

    chat = get_chat(user_id)

    # 503/yoğunluk olursa artan sürelerle en fazla 5 kez tekrar dene
    max_retries = 5
    for attempt in range(max_retries):
        try:
            response = chat.send_message(user_input)
            await update.message.reply_text(response.text)
            break
        except Exception as e:
            if "503" in str(e) or "UNAVAILABLE" in str(e):
                wait_time = 2 ** (attempt + 1)
                if attempt < max_retries - 1:
                    await asyncio.sleep(wait_time)
                else:
                    await update.message.reply_text(
                        "Sunucu şu an çok yoğun efendim, biraz sonra tekrar deneyin."
                    )
            else:
                await update.message.reply_text(f"Beklenmedik bir hata oluştu: {e}")
                break


# Render'ın uygulamayı ayakta tutması için küçük HTTP sunucusu
class HealthHandler(BaseHTTPRequestHandler):
    class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot ayakta!")

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()



def run_health_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


def main():
    # Uyuma önleyici web sunucusunu arka planda başlat
    threading.Thread(target=run_health_server, daemon=True).start()

    # Python 3.14 uyumluluğu için event loop'u açıkça oluştur
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)

    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🤖 Telegram Diyet Botu çalışıyor... (Durdurmak için Ctrl+C)")
    app.run_polling()



if __name__ == "__main__":
    main()
