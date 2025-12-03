# Heart Disease Prediction API – Proyecto Final

Este proyecto implementa un modelo de **Machine Learning supervisado** para predecir riesgo de enfermedad cardíaca, usando el dataset de Kaggle:

🔗 https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset

El proyecto contiene:

- ✔ Entrenamiento del modelo en Google Colab
- ✔ Exportación del modelo como `heart_model.pkl`
- ✔ Backend Flask
- ✔ API desplegada en la nube
- ✔ Documentación profesional

---

## 📌 Estructura del Proyecto

```
heart-api/
│
├── app.py
├── heart_model.pkl
├── requirements.txt
└── README.md
```

---

## 📌 API – Endpoint

### POST `/predict`

Body JSON:

```json
{
  "age": 52,
  "sex": 1,
  "cp": 0,
  "trestbps": 140,
  "chol": 298,
  "fbs": 0,
  "restecg": 1,
  "thalach": 170,
  "exang": 0,
  "oldpeak": 1.2,
  "slope": 2,
  "ca": 0,
  "thal": 2
}
```

Respuesta:

```json
{
  "prediction": 1,
  "message": "High risk of heart disease"
}
```

---

## 📌 Instalación

```
pip install -r requirements.txt
python app.py
```

---

## 📌 Deploy recomendado

### Render

https://render.com/

Start command:

```
gunicorn app:app
```

---

## 👤 Autor

Proyecto realizado por **Daniel Huasace Melgar**
