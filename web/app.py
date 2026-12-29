"""Project 01: Flask web calculator."""
from flask import Flask, jsonify, render_template, request
app = Flask(__name__)

def calculate(first, operator, second):
    if operator == "+": return first + second
    if operator == "-": return first - second
    if operator == "*": return first * second
    if operator == "/":
        if second == 0: raise ZeroDivisionError("Cannot divide by zero.")
        return first / second
    raise ValueError("Unsupported operator.")

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/calculate")
def calculate_api():
    data = request.get_json(silent=True) or {}
    try:
        result = calculate(float(data["first"]), str(data["operator"]), float(data["second"]))
        return jsonify({"result": result})
    except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
        return jsonify({"error": str(error) or "Enter valid numbers."}), 400

if __name__ == "__main__":
    app.run(debug=True)
