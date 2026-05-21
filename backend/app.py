from flask import Flask, request, jsonify
from flask_cors import CORS

from recommender import recommend_all
from auth import auth

app = Flask(__name__)

CORS(app)

app.register_blueprint(auth)


@app.route("/")
def home():

    return "Backend Running"


@app.route("/recommend", methods=["POST"])
def recommend():

    data = request.json

    query = data["query"]

    print("QUERY:", query)

    results = recommend_all(query)

    return jsonify(results)


app.run(
    host="0.0.0.0",
    port=5001,
    debug=True
)