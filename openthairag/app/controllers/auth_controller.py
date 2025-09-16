from werkzeug.security import check_password_hash
from flask_jwt_extended import (
    create_access_token, jwt_required, JWTManager,
    get_jwt_identity, unset_jwt_cookies, get_jwt
)
from datetime import timedelta
from flask import jsonify, Flask, request
from bson import ObjectId
import logging
from db import Connection

# === Flask setup ===
app = Flask(__name__)
app.config["JWT_SECRET_KEY"] = "your-secret-key"  # ⚠️ change to strong secret
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(days=1)

jwt = JWTManager(app)

# === DB connection ===
mongo = Connection('otg_db')
blacklist = set()
logger = logging.getLogger(__name__)

# === Blacklist check ===
@jwt.token_in_blocklist_loader
def check_if_token_revoked(jwt_header, jwt_payload):
    jti = jwt_payload["jti"]
    return jti in blacklist


# === Auth routes ===
@app.route("/auth/login", methods=["POST"])
def login_route():
    data = request.get_json()
    return login(data)


@app.route("/auth/logout", methods=["POST"])
@jwt_required()
def logout_route():
    jti = get_jwt()["jti"]
    return logout(jti)


@app.route("/auth/profile", methods=["GET"])
@jwt_required()
def profile_route():
    identity = get_jwt_identity()
    return profile(identity)


# === Core functions ===
def login(data):
    username = data.get("username")
    password = data.get("password")
    remember = data.get("remember", False)

    user = mongo.accounts.find_one({"username": username})
    if user and check_password_hash(user["password"], password):
        expiration = timedelta(days=7) if remember else timedelta(days=1)

        # ✅ identity = string user_id, extra info in claims
        access_token = create_access_token(
            identity=str(user["_id"]),
            additional_claims={
                "username": username,
                "role": user.get("role", "user")
            },
            expires_delta=expiration
        )

        return jsonify({
            "message": "Login successful",
            "access_token": access_token
        }), 200

    return jsonify({"message": "Invalid username or password"}), 401


def logout(jti):
    blacklist.add(jti)
    resp = jsonify({"message": "Logout successful"})
    unset_jwt_cookies(resp)
    return resp, 200


def profile(identity):
    user_id = identity  # identity = string user_id now
    user = mongo.accounts.find_one({'_id': ObjectId(user_id)})

    if user:
        return jsonify({
            "username": user["username"],
            "email": user.get("email")
        }), 200

    return jsonify({"message": "User not found"}), 400


