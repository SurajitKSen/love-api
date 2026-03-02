from flask import Flask, jsonify
import random

app = Flask(__name__)

# Fun responses
responses = [
    # {"status": 404, "error": "Endpoint doesn't exist", "message": "She never saw you like that 😢"},
    # {"status": 200, "message": "200 OK: She said yes! 🎉"},
    # {"status": 403, "error": "Forbidden", "message": "Access to her heart denied."},
    # {"status": 503, "error": "Service Unavailable", "message": "She’s busy with exams. Try later."},
    {"status": 404, "Message": "Sab Jhoot tha!.. "},
]


@app.route("/")
def home():
    # Directly reuse the confess() function so root gives the same response
    return confess()


@app.route("/confess")
def confess():
    choice = random.choice(responses).copy()
    status = choice.pop("status", 200)
    return jsonify(choice)


if __name__ == "__main__":
    app.run(port=3000, debug=True)
