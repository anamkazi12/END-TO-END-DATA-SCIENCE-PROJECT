from flask import Flask, render_template, request
import pandas as pd
import pickle
import os

app = Flask(__name__)

# Paths
MODEL_PATH = "house_price_model.pkl"
COLS_PATH = "model_columns.pkl"

# Check files
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError("house_price_model.pkl not found")

if not os.path.exists(COLS_PATH):
    raise FileNotFoundError("model_columns.pkl not found")

# Load model and columns
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(COLS_PATH, "rb") as f:
    model_columns = pickle.load(f)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        
        total_area = float(request.form.get("total_area", 0))
        bedrooms = int(request.form.get("bedrooms", 0))
        bathrooms = float(request.form.get("bathrooms", 0))
        city = request.form.get("city", "")
        country = request.form.get("country", "")

        # Create DataFrame
        input_data = pd.DataFrame(
            [[total_area, bedrooms, bathrooms, city, country]],
            columns=["total_area", "bedrooms", "bathrooms", "city", "country"]
        )

        # One-hot encoding
        input_data = pd.get_dummies(
            input_data,
            columns=["city", "country"],
            drop_first=True
        )

        # Align with training columns
        input_data = input_data.reindex(columns=model_columns, fill_value=0)

        # Prediction
        prediction = model.predict(input_data)[0]

        return render_template(
            "index.html",
            result=f"Predicted House Price: ${round(prediction, 2)}"
        )

    except Exception as e:
        return render_template(
            "index.html",
            result=f"Error occurred: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
