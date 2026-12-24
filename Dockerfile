FROM python:3.11-slim

WORKDIR /app

# Kütüphaneleri kopyala ve kur
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Projenin geri kalanını kutunun içine al
COPY . .

# Varsayılan olarak ajanı çalıştır
CMD ["python", "agent.py"]
