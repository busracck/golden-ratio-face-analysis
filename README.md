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


