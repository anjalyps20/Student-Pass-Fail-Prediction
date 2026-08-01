from flask import Flask, render_template, request, redirect, url_for
import joblib

app = Flask(__name__)

# Load the trained ML model
model = joblib.load("model.pkl")

# Simple login credentials
USERNAME = "admin"
PASSWORD = "1234"

# Login page
@app.route("/")
def login():
    return render_template("login.html")

# Check login
@app.route("/login", methods=["POST"])
def check_login():
    username = request.form["username"]
    password = request.form["password"]

    if username == USERNAME and password == PASSWORD:
        return redirect(url_for("home"))
    else:
        return "Invalid Username or Password"

# Home page after login
@app.route("/home")
def home():
    return render_template("home.html")

# Prediction page
@app.route("/predict")
def predict_page():
    return render_template("predict.html")

# Prediction result
@app.route("/prediction", methods=["POST"])
def prediction():
    try:
        attendance = float(request.form["attendance"])
        internal = float(request.form["internal"])
        assignment = float(request.form["assignment"])
        study = float(request.form["study"])

        print(attendance, internal, assignment, study)

        result = model.predict([[attendance, internal, assignment, study]])

        print(result)

        return render_template("result.html", prediction=result[0])

    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(debug=True)