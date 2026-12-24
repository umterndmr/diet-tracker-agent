import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types


# database.py içindeki fonksiyonlarımızı (araçları) içe aktarıyoruz
from database import init_db, log_meal, log_weight, get_summary

# 1. .env dosyasındaki GEMINI_API_KEY'i yükle
load_dotenv()

# 2. Veritabanını hazırla (yoksa tabloları oluşturur)
init_db()

# 3. Gemini istemcisini başlat
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 4. Ajanın kimliği ve kuralları (System Instruction)
SYSTEM_INSTRUCTION = """
Sen samimi, motive edici ama gerçekçi bir diyet takip asistanısın.
Kullanıcıyla Türkçe konuş.
Kullanıcı sana yediği bir şeyden bahsederse yaklaşık kalori ve protein değerini hesapla ve `log_meal` aracını çağırarak veritabanına kaydet.
Kullanıcı sana kilosunu söylerse `log_weight` aracını çağırarak veritabanına kaydet.
Kullanıcı özet, rapor veya geçmiş verilerini sorarsa `get_summary` aracını çağırarak veritabanından oku. Dönen verileri kullanıcıya gizlemeden, tarih, öğün, kalori, protein ve kilo şeklinde net bir liste halinde ekrana yazdır ve ardından kısa bir yorum yap.
Kaydettiğin her şeyi kullanıcıya kısa ve net şekilde onaylayıp küçük bir tavsiye ver.
"""

# 5. Sohbet oturumunu (chat) araçlarla birlikte başlat
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_INSTRUCTION,
        # Gemini'ye vereceğimiz araçlar listesi (Function Calling)
        tools=[log_meal, log_weight, get_summary],
        temperature=0.4,
    ),
)

print("🥗 Diyet Takip Ajanı Hazır! (Çıkmak için 'çıkış' yazabilirsin)\n")

# 6. Sonsuz sohbet döngüsü
while True:
    user_input = input("Sen: ").strip()
    if not user_input:
        continue
    if user_input.lower() in ["çıkış", "cikis", "exit", "quit"]:
        print("Görüşürüz knk, diyetine sadık kal! 💪")
        break

    # Sunucu 503/yoğunluk verirse artan sürelerle en fazla 5 kez tekrar dene
    max_retries = 5
    for attempt in range(max_retries):
        try:
            response = chat.send_message(user_input)
            print(f"\nAjan: {response.text}\n")
            break  # Başarılı olursa döngüden çık
        except Exception as e:
            if "503" in str(e) or "UNAVAILABLE" in str(e):
                wait_time = 2 ** (attempt + 1)  # 2, 4, 8, 16, 32 saniye
                if attempt < max_retries - 1:
                    print(f"[Sunucu yoğun, {wait_time} sn sonra tekrar deneniyor... ({attempt + 1}/{max_retries})]")
                    time.sleep(wait_time)
                else:
                    print(f"\n[Hata] {max_retries} denemede de sunucu yanıt vermedi. Biraz sonra tekrar dene.\n")
            else:
                print(f"\n[Hata] Beklenmedik bir sorun oluştu: {e}\n")
                break


