from flask import Blueprint, request, jsonify

import json
import os

auth = Blueprint("auth", __name__)

USERS_FILE = "users.json"


# CREATE FILE IF NOT EXISTS
if not os.path.exists(USERS_FILE):

    with open(USERS_FILE, "w") as f:

        json.dump([], f)


# SIGNUP
@auth.route("/signup", methods=["POST"])
def signup():

    data = request.json

    with open(USERS_FILE, "r") as f:

        users = json.load(f)

    users.append(data)

    with open(USERS_FILE, "w") as f:

        json.dump(users, f)

    return jsonify({

        "message":"Signup Success"

    })


# LOGIN
@auth.route("/login", methods=["POST"])
def login():

    data = request.json

    with open(USERS_FILE, "r") as f:

        users = json.load(f)

    for user in users:

        if (
            user["email"] == data["email"]
            and
            user["password"] == data["password"]
        ):

            return jsonify({

                "message":"Login Success"

            })

    return jsonify({

        "message":"Invalid Credentials"

    })