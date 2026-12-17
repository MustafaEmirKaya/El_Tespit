# MediaPipe El Tespit Uygulaması

OpenCV ve MediaPipe Tasks (`HandLandmarker`) kullanarak gerçek zamanlı kamera görüntüsü üzerinden el ve 21 el eklem noktasını (landmark) tespit eden, eklem bağlantılarını çizen ve anlık FPS değerini gösteren Python uygulaması.

## Özellikler

- **Gerçek Zamanlı El Tespiti:** Web kamerasından alınan canlı görüntüde aynı anda birden fazla eli algılar (`num_hands=2`).
- **Eklem ve Bağlantı Çizimi:** Tespit edilen 21 el eklem noktasını ve bağlantılarını görüntü üzerine çizer.
- **Özel Nokta Vurgulama:** Örnek olarak başparmak ucu (`id == 4`) noktasını daire ile vurgular.
- **Anlık FPS Göstergesi:** Performansı takip edebilmek için ekranda saniyedeki kare sayısını (FPS) gösterir.

## Proje Yapısı

```text
.
├── el_tespit.py                   # Ana Python betiği (kamera akışı, tespit ve çizim)
├── hand_detector.tflite           # El algılama modeli
├── hand_landmarks_detector.tflite # El eklem noktası tahmin modeli
├── hand_landmarker.task           # MediaPipe HandLandmarker task modeli (betikte tanımlı yol)
└── README.md                      # Proje dokümantasyonu
```

> **Not:** `el_tespit.py` dosyasında model yolu olarak `hand_landmarker.task` tanımlıdır. Çalıştırmadan önce bu dosyanın proje klasöründe bulunduğundan emin olun.

## Gereksinimler

- Python 3.8 veya üzeri
- Web kamerası
- Gerekli Python kütüphaneleri:
  - `opencv-python`
  - `mediapipe`

## Kurulum

1. Depoyu bilgisayarınıza klonlayın:
   ```bash
   git clone https://github.com/MustafaEmirKaya/El_Tespit
   cd El_Tespit
   ```

2. Gerekli paketleri yükleyin:
   ```bash
   pip install opencv-python mediapipe
   ```

## Kullanım

Uygulamayı başlatmak için terminalde aşağıdaki komutu çalıştırın:

```bash
python el_tespit.py
```

- Kamera penceresi açıldığında ellerinizi kameraya gösterin.
- Çıkış yapmak için klavyeden **`q`** tuşuna basın.

