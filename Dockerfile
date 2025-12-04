# 1. BAZA
FROM python:3.10-slim

# 2. KATALOG ROBOCZY
WORKDIR /app

# 3. ZALEŻNOŚCI SYSTEMOWE (Poprawka z poprzedniego kroku)
RUN apt-get update && apt-get install -y libgl1 libglib2.0-0 && rm -rf /var/lib/apt/lists/*

# 4. INSTALACJA PYTORCH (CUDA) - TO JEST NOWOŚĆ
# Instalujemy Torch ręcznie, wskazując URL do wersji pod karty graficzne
# Używamy wersji bezpiecznej, która na pewno zadziała
RUN pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# 5. KOPIOWANIE WYMAGAŃ (Reszta bibliotek: opencv, ultralytics itp.)
COPY requirements.txt .

# 6. INSTALACJA RESZTY
# --no-cache-dir zmniejsza wagę obrazu
RUN pip install --no-cache-dir -r requirements.txt

# 7. KOPIOWANIE KODU
COPY main.py .
COPY best.pt .

# 8. URUCHOMIENIE
CMD ["python", "main.py"]