import cv2
import torch
import time
from ultralytics import YOLO

# Sprawdzenie czy Docker widzi GPU
print(f"Docker widzi GPU? {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"Karta: {torch.cuda.get_device_name(0)}")

# Próba załadowania modelu
try:
    model = YOLO('best.pt')
    print("Model załadowany!")
except Exception as e:
    print("Nie udało się załadować modelu (to normalne, jeśli to pusty plik testowy).")
    # W celach edukacyjnych, pobieramy najmniejszy model z sieci automatycznie
    print("Pobieram model 'yolov8n.pt' z internetu do testów...")
    model = YOLO('yolov8n.pt') 

# Uruchomienie kamery
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Błąd: Nie widzę kamery wewnątrz Dockera!")
    exit()

print("Kamera działa! Naciśnij Ctrl+C w terminalu, aby zakończyć.")

while True:
    ret, frame = cap.read()
    if not ret: break

    # Prosta detekcja
    results = model(frame, verbose=False, stream=True)
    for r in results:
        pass # Tutaj normalnie byłaby logika, ale w Dockerze bez GUI (ekranu) nic nie wyświetlimy łatwo

    # Wypisujemy kropkę w terminalu, żebyś widział, że działa
    print(".", end="", flush=True) 

cap.release()