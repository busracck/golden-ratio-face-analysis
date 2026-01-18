 Golden Ratio Face Analysis

This project analyzes facial proportions based on the golden ratio using
computer vision and machine learning techniques.



- Real-time face analysis using webcam
- Facial landmark detection with MediaPipe
- Rule-based golden ratio scoring
- Dataset generation for facial ratios
- Machine Learning model trained on rule-based scores
- Hybrid scoring (Rule-based + ML)
- Batch analysis with test images
- REST API built with FastAPI
- Simple web interface for image upload and analysis



How it is works?

1. Face landmarks are detected using MediaPipe
2. Key facial ratios are calculated
3. A rule-based system computes an initial golden ratio score
4. A regression model (Random Forest) predicts a learned score
5. Final score is computed as a weighted combination of rule-based and ML scores




Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy
- Pandas
- Scikit-learn
- FastAPI
- HTML / CSS / JavaScript


****************************************


Golden Ratio Face Analysis

Bu proje, bilgisayarlı görü ve makine öğrenmesi tekniklerini kullanarak
yüz oranlarını altın oran temelinde analiz etmeyi amaçlar.



 Özellikler

Webcam kullanarak gerçek zamanlı yüz analizi

MediaPipe ile yüz noktalarının (landmark) tespiti

Kural tabanlı altın oran skorlama sistemi

Yüz oranlarından veri seti (dataset) oluşturma

Kural tabanlı skorlar ile eğitilmiş makine öğrenmesi modeli

Hibrit skor sistemi (Kural tabanlı + ML)

Test görselleriyle toplu (batch) analiz

FastAPI ile geliştirilmiş REST API

Görsel yükleme ve analiz için basit web arayüzü



 Nasıl Çalışır?

MediaPipe kullanılarak yüz üzerindeki önemli noktalar tespit edilir

Bu noktalardan anlamlı yüz oranları hesaplanır

Kural tabanlı sistem ile ilk altın oran skoru üretilir

Random Forest regresyon modeli, öğrenilmiş bir skor tahmini yapar

Nihai skor, kural tabanlı skor ile ML skorunun ağırlıklı birleşimiyle elde edilir



 Kullanılan Teknolojiler

Python

OpenCV

MediaPipe

NumPy

Pandas

Scikit-learn

FastAPI

HTML / CSS / JavaScript




NOT!!!!

Bu proje akademik olarak “güzellik ölçümü” iddiasında bulunmaz.
Amaç; veri işleme, oran hesaplama, makine öğrenmesi entegrasyonu ve uçtan uca sistem geliştirme becerilerini göstermektir.