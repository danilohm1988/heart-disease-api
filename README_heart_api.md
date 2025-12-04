# Heart Disease Prediction API – Backend Flask

Este repositorio contiene el **backend en Flask** para exponer como API el modelo entrenado de predicción de enfermedad cardíaca.

El modelo se entrena en Google Colab y se exporta como:

- `heart_model.pkl`

Luego, este backend carga ese archivo y permite hacer predicciones vía HTTP.

---

## 📁 Archivos principales

- `app.py` → Código del servidor Flask.
- `heart_model.pkl` → Modelo entrenado (pipeline scikit-learn).
- `requirements.txt` → Dependencias del proyecto.

---

## 🚀 Cómo ejecutar localmente

1. Crear y activar entorno virtual (opcional pero recomendado):

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate    # Windows
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

3. Asegurarse de que `heart_model.pkl` esté en la misma carpeta que `app.py`.
4. Ejecutar la aplicación:

```bash
python app.py
```

La API estará disponible en:

- `http://127.0.0.1:5000/`
- `http://127.0.0.1:5000/predict` (POST)

---

## 📡 Endpoints

### `GET /`

Devuelve información básica de la API y un ejemplo de body para `/predict`.

---

### `POST /predict`

Realiza la predicción de riesgo de enfermedad cardíaca.

#### Body (JSON):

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

#### Respuesta (ejemplo):

```json
{
  "status": "success",
  "input": {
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
  },
  "prediction": {
    "label": "High Risk",
    "value": 1,
    "probability_positive": 0.87
  },
  "message": "High risk of heart disease"
}
```

---

## 🌐 Deploy en la nube (Render, Railway, etc.)

### Render (recomendado)

1. Subir este proyecto a un repositorio en GitHub.
2. Crear cuenta en [Render](https://render.com/).
3. Crear un nuevo **Web Service**:
   - Conectar el repo de GitHub.
   - Build command:
     ```bash
     pip install -r requirements.txt
     ```
   - Start command:
     ```bash
     gunicorn app:app
     ```
4. Esperar a que se haga el deploy.

Render te dará una URL del tipo:

```text
https://heart-api.onrender.com
```

Entonces podrás hacer:

- `GET https://heart-api.onrender.com/`
- `POST https://heart-api.onrender.com/predict`

---

## 👤 Autor

Proyecto desarrollado por **Daniel Huasace** como parte de un trabajo práctico de Machine Learning con despliegue de modelo en producción.
