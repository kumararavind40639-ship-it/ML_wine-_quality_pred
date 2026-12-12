
from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load the trained machine learning model
with open("Wine_Quality_Prediction.pkl", "rb") as file:
    model = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get input values from HTML form
        features = [
            float(request.form["fixed_acidity"]),
            float(request.form["volatile_acidity"]),
            float(request.form["citric_acid"]),
            float(request.form["residual_sugar"]),
            float(request.form["chlorides"]),
            float(request.form["free_sulfur_dioxide"]),
            float(request.form["total_sulfur_dioxide"]),
            float(request.form["density"]),
            float(request.form["ph"]),
            float(request.form["sulphates"]),
            float(request.form["alcohol"])
        ]

        # Convert input into NumPy array
        input_data = np.array([features])

        # Make prediction
        prediction = model.predict(input_data)

        result = int(prediction[0])

        return render_template(
            "index.html",
            prediction_text=f"Predicted Wine Quality: {result}"
        )

    except ValueError:
        return render_template(
            "index.html",
            prediction_text="Please enter valid numerical values."
        )

    except Exception as e:
        return render_template(
            "index.html",
            prediction_text=f"Prediction error: {str(e)}"
        )


if __name__ == "__main__":
    app.run(debug=True)
