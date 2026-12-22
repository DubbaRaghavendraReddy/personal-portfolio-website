from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    data = request.get_json(silent=True) or {}
    name = data.get("name", "").strip()
    email = data.get("email", "").strip()
    message = data.get("message", "").strip()

    if not name or not email or not message:
        return jsonify({"success": False, "message": "Please complete all fields."}), 400

    # Demo only: this endpoint validates the form; it does not send email.
    return jsonify({"success": True, "message": "Thanks! Your message passed validation."})

if __name__ == "__main__":
    app.run(debug=True)
