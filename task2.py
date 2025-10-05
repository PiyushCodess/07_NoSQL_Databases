from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

client = MongoClient("mongodb+srv://<username>:<password>@<cluster-url>/test")
db = client["mydatabase"]
collection = db["users"]

@app.route("/add_user", methods=["POST"])
def add_user():
    data = request.json
    collection.insert_one(data)
    return jsonify({"msg": "User added successfully!"})

if __name__ == "__main__":
    app.run(debug=True)
