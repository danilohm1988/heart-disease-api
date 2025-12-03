from flask import Flask, request, jsonify
import joblib
import pandas as pd

# Cargar el modelo entrenado
model = joblib.load("heart_model.pkl")

app = Flask(__name__)

# Orden correcto de características
FEATURE_ORDER = [
    "age", "sex", "cp", "trestbps", "chol",
    "fbs", "restecg", "thalach", "exang",
    "oldpeak", "slope", "ca", "thal"
]

@app.route("/", methods=["GET"])
def home():
    """Endpoint informativo"""
    return jsonify({
        "message": "Heart Disease Prediction API",
        "description": "API que predice riesgo de enfermedad cardíaca usando un modelo de ML entrenado.",
        "endpoints": {
            "predict": {
                "method": "POST",
                "path": "/predict",
                "content_type": "application/json",
                "example_body": {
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
            }
        }
    })

@app.route("/predict", methods=["POST"])
def predict():
    """Endpoint de predicción"""
    data = request.get_json()

    if data is None:
        return jsonify({
            "status": "error",
            "message": "El cuerpo de la solicitud debe ser JSON válido."
        }), 400

    # Validar campos faltantes
    missing = [feat for feat in FEATURE_ORDER if feat not in data]
    if missing:
        return jsonify({
            "status": "error",
            "message": "Faltan campos obligatorios en el JSON.",
            "missing_fields": missing
        }), 400

    # Construir DataFrame de entrada
    input_row = {feat: data[feat] for feat in FEATURE_ORDER}
    df_input = pd.DataFrame([input_row])

    try:
        # Predicción de clase
        pred_class = int(model.predict(df_input)[0])

        # Probabilidad si existe
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(df_input)[0]
            prob_positive = float(proba[1])
        else:
            prob_positive = None

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": "Error al realizar la predicción.",
            "details": str(e)
        }), 500

    # Interpretación amigable
    if pred_class == 1:
        label = "High Risk"
        message = "High risk of heart disease"
    else:
        label = "Low Risk"
        message = "Low risk of heart disease"

    return jsonify({
        "status": "success",
        "input": input_row,
        "prediction": {
            "label": label,
            "value": pred_class,
            "probability_positive": prob_positive
        },
        "message": message
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    