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
