FROM python:3.11-slim

WORKDIR /app

# sentence-transformers bəzi kitabxanaları kompilyasiya etmək üçün
# build alətləri tələb edir
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Əvvəlcə yalnız requirements.txt kopyalanır ki, Docker onu cache edə bilsin —
# kod dəyişəndə kitabxanalar yenidən yüklənməsin
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# İndi qalan bütün kodu kopyalayırıq
COPY . .

EXPOSE 8080

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
