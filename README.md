# 🥗 Diet Tracker AI Agent

Python ve Google Gemini API (`google-genai`) kullanılarak geliştirilmiş, **Function Calling (Araç Çağırma)** ve **SQLite kalıcı hafıza** destekli bir yapay zeka diyet takip ajanı.

## ✨ Özellikler
- **Doğal Dil ile Kayıt:** Türkçe yazılan öğünleri ve kiloları otomatik algılar.
- **Otomatik Kalori ve Protein Tahmini:** Yenilen öğünlerin yaklaşık besin değerlerini hesaplar.
- **Function Calling (Araç Çağırma):** Model kendi başına karar vererek `log_meal`, `log_weight` ve `get_summary` Python fonksiyonlarını çalıştırır.
- **Multi-Tool Calling:** Tek bir mesajda birden fazla aracı (örneğin hem kilo kaydı hem özet getirme) ardışık olarak çağırabilir.
- **Kalıcı Hafıza:** Tüm veriler yerel bir `SQLite` veritabanında (`diet_data.db`) saklanır.

## 🛠️ Kurulum (Yerel)

1. Depoyu klonlayın:
   ```bash
   git clone https://github.com/umterndmr/diet-tracker-agent.git
   cd diet-tracker-agent
   ```

2. Sanal ortam oluşturun ve aktif edin:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

4. Ana dizinde `.env` dosyası oluşturun ve Google AI Studio'dan aldığınız anahtarı ekleyin:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

5. Ajanı çalıştırın:
   ```bash
   python agent.py
   ```

## 🐳 Docker ile Çalıştırma

Uygulamayı yerel Python veya sanal ortam kurulumu yapmadan Docker üzerinde çalıştırmak için:

1. İmajı oluşturun:
   ```bash
   docker build -t diyet-ajani .
   ```

2. Container'ı çalıştırın:
   ```bash
   docker run -it --rm -e PYTHONUNBUFFERED=1 diyet-ajani
   ```

> **Not:** Verilerin container kapandıktan sonra da kalıcı olmasını isterseniz, bulunduğunuz klasörü container'a bağlayarak çalıştırabilirsiniz:
> ```powershell
> # PowerShell
> docker run -it --rm -e PYTHONUNBUFFERED=1 -v "${PWD}:/app" diyet-ajani
> ```


## 🤖 Telegram Bot Entegrasyonu (7/24 Bulut Çalıştırma)

Proje, bilgisayar kapalıyken bile telefondan erişilebilmesi için Telegram botu olarak **Render.com** üzerinde 7/24 çalışacak şekilde yapılandırılmıştır.

### Özellikler
- **Telegram Bot (`telegram_bot.py`):** Google Gemini (`gemini-3.5-flash-lite`) ve SQLite (`database.py`) araçlarını (`log_meal`, `log_weight`, `get_summary`) kullanarak kullanıcı mesajlarına yanıt verir.
- **Kişiye Özel Oturum:** Her Telegram kullanıcısı (`user_id`) için ayrı bir sohbet oturumu tutulur.
- **Hata Toleransı:** Sunucu yoğunluğu (`503 / UNAVAILABLE`) durumunda artan bekleme süreleriyle (2, 4, 8, 16, 32 sn) otomatik yeniden deneme yapar.
- **Uyuma Önleyici (Keep-Alive):** Render'ın ücretsiz servislerinin 15 dakika sonra uykuya geçmesini önlemek için arka planda hafif bir HTTP sunucusu (`GET` ve `HEAD` destekli) çalışır.

### Ortam Değişkenleri (Environment Variables)
Local'de `.env` dosyasında, Render'da ise **Environment** sekmesinde tanımlanmalıdır:
- `GEMINI_API_KEY`: Google Gemini API anahtarı
- `TELEGRAM_BOT_TOKEN`: `@BotFather` üzerinden alınan Telegram bot token'ı

### Kurulum ve Çalıştırma
```bash
pip install -r requirements.txt
python telegram_bot.py

---

