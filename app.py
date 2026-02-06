from flask import Flask, render_template
import random

app = Flask(__name__)

reasons = [
    "You are my safest place ❤️",
    "Your are me everything💻✨",
    "You make my bad days better 😊",
    "You respect my dreams 💕",
    "You feel like home 🫶"
]

@app.route("/")
def home():
    reason = random.choice(reasons)
    return render_template("index.html", reason=reason)

if __name__ == "__main__":
    app.run(debug=True)
