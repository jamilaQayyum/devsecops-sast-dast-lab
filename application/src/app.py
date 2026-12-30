from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify({
        "message": "Welcome to DevSecOps SAST DAST Lab",
        "status": "running"
    })

@app.get("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.get("/api/users")
def get_users():
    return jsonify([
        {"id": 1, "name": "Ali"},
        {"id": 2, "name": "Ahmed"},
        {"id": 3, "name": "Sara"}
    ])

@app.get("/api/users/<int:user_id>")
def get_user(user_id):
    users = {1: "Ali", 2: "Ahmed", 3: "Sara"}
    user = users.get(user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"id": user_id, "name": user})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
