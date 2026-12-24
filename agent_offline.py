import ollama
from database import init_db, log_meal, log_weight, get_summary

init_db()

SYSTEM_PROMPT = """
Sen samimi, motive edici ama gerçekçi bir diyet takip asistanısın.
Kullanıcıyla Türkçe konuş.
- Kullanıcı yediği bir şeyden bahsederse yaklaşık kalori ve protein değerini hesapla ve log_meal aracını çağırarak kaydet.
- Kullanıcı kilosunu söylerse log_weight aracını çağırarak kaydet.
- Kullanıcı özet veya rapor sorarsa get_summary aracını çağır. Dönen verileri tarih, öğün, kalori, protein ve kilo şeklinde net bir liste halinde ekrana yazdır.
"""

# Ollama'nın çağırabileceği fonksiyonları bir sözlükte topluyoruz
AVAILABLE_TOOLS = {
    "log_meal": log_meal,
    "log_weight": log_weight,
    "get_summary": get_summary,
}

# Sohbet geçmişini hafızada tutacağımız liste
messages = [{"role": "system", "content": SYSTEM_PROMPT}]

print("🥗 Çevrimdışı Diyet Takip Ajanı (Ollama) Hazır! (Çıkmak için 'çıkış' yaz)\n")

while True:
    user_input = input("Sen: ").strip()
    if not user_input:
        continue
    if user_input.lower() in ["çıkış", "cikis", "exit", "quit"]:
        print("Görüşürüz knk, diyetine sadık kal! 💪")
        break

    messages.append({"role": "user", "content": user_input})

    # Modele mesajı ve araçları gönder
    response = ollama.chat(
        model="qwen2.5:7b",
        messages=messages,
        tools=[log_meal, log_weight, get_summary],
    )
    messages.append(response.message)

    # Eğer model bir Python fonksiyonu (tool) çağırmak isterse:
    if response.message.tool_calls:
        for tool in response.message.tool_calls:
            func_name = tool.function.name
            func_args = tool.function.arguments

            if func_name in AVAILABLE_TOOLS:
                # Fonksiyonu çalıştır ve sonucu al
                result = AVAILABLE_TOOLS[func_name](**func_args)
                # Sonucu modele geri bildir ki cevabını buna göre oluştursun
                messages.append({
                    "role": "tool",
                    "content": str(result),
                    "name": func_name,
                })

        # Araç sonuçlarıyla birlikte modelden son cevabı al
        final_response = ollama.chat(model="qwen2.5:7b", messages=messages)
        messages.append(final_response.message)
        print(f"\nAjan: {final_response.message.content}\n")
    else:
        print(f"\nAjan: {response.message.content}\n")
