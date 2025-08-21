
Academic Stress Django Project
==============================

This is a ready-to-run Django project skeleton that integrates a machine learning pipeline
for predicting a student's academic stress index.

Structure (important files)
- dataset/academicStress.csv            # sample dataset (replace with your dataset)
- models/model.pkl                      # trained model (created after training)
- models/scaler.pkl                     # trained scaler (created after training)
- scripts/train.py                      # script to train the model and create model.pkl & scaler.pkl
- manage.py                             # Django manage file
- academic_stress_project/              # Django project package (settings, urls, wsgi)
- stress_app/                           # Django app (views, forms, templates)

How to use
1. Install dependencies:
   pip install -r requirements.txt

2. Place your dataset at dataset/academicStress.csv (or use included sample).

3. Train the ML model (creates models/model.pkl and models/scaler.pkl):
   python scripts/train.py

4. Run Django server:
   python manage.py migrate
   python manage.py runserver

5. Open browser to http://127.0.0.1:8000/ to see the prediction form.

Notes
- The ML training script is intentionally simple and uses scikit-learn RandomForest.
- The web form expects human-readable inputs; the view maps them to numeric form before prediction.
