from flask import Flask, jsonify, redirect, url_for
import random

app = Flask(__name__)

responses = [
    {"status": 404, "error": "Endpoint doesn't exist", "message": "She never saw you that way :("},
    {"status": 200, "message": "200 OK: She said yes! 🎉"},
    {"status": 403, "error": "Forbidden", "message": "Access to her heart denied."},
    {"status": 503, "error": "Service Unavailable", "message": "She’s busy with exams. Try later."},
]


@app.route("/")
def home():
    # Redirect root to /confess
    return redirect(url_for("confess"))


@app.route("/confess")
def confess():
    choice = random.choice(responses)
    status = choice.get("status", 200)
    return jsonify(choice), status


if __name__ == "__main__":
    app.run(port=3000, debug=True)
