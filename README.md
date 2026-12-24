# 🥗 Diet Tracker AI Agent

Python ve Google Gemini API (`google-genai`) kullanılarak geliştirilmiş, **Function Calling (Araç Çağırma)** ve **SQLite kalıcı hafıza** destekli bir yapay zeka diyet takip ajanı.

## ✨ Özellikler
- **Doğal Dil ile Kayıt:** Türkçe yazılan öğünleri ve kiloları otomatik algılar.
- **Otomatik Kalori ve Protein Tahmini:** Yenilen öğünlerin yaklaşık besin değerlerini hesaplar.
- **Function Calling (Araç Çağırma):** Model kendi başına karar vererek `log_meal`, `log_weight` ve `get_summary` Python fonksiyonlarını çalıştırır.
- **Multi-Tool Calling:** Tek bir mesajda birden fazla aracı (örneğin hem kilo kaydı hem özet getirme) ardışık olarak çağırabilir.
- **Kalıcı Hafıza:** Tüm veriler yerel bir `SQLite` veritabanında (`diet_data.db`) saklanır.

## 🛠️ Kurulum

1. Depoyu klonlayın:
   ```bash
   git clone [https://github.com/umterndmr/diet-tracker-agent.git](https://github.com/umterndmr/diet-tracker-agent.git)
   cd diet-tracker-agent
2. Sanal ortam oluşturun ve aktif edin:
   python -m venv venv
   venv\Scripts\activate
3. Gerekli kütüphaneleri yükleyin:
   pip install -r requirements.txt
4. Ana dizinde .env dosyası oluşturun ve Google AI Studio'dan aldığınız anahtarı ekleyin:
   GEMINI_API_KEY=your_api_key_here
5. Ajanı çalıştırın:
   python agent.py


---

### Adım 2: `requirements.txt` Oluştur
VS Code terminalinde (`(venv)` açıkken) şu komutu çalıştır; projende kullanılan kütüphaneleri otomatik listeler:

```bash
pip freeze > requirements.txt

## Docker ile Çalıştırma

Uygulamayı yerel Python veya sanal ortam kurulumu yapmadan Docker üzerinde çalıştırmak için:

### 1. İmajı Oluşturma
```bash
docker build -t diyet-ajani .

docker run -it --rm -e PYTHONUNBUFFERED=1 diyet-ajani

#Not: Verilerin container kapandıktan sonra da kalıcı olmasını isterseniz, bulunduğunuz klasörü container'a bağlayarak çalıştırabilirsiniz:
