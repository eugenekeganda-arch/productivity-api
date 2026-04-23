from flask import Blueprint, request, jsonify
from .models import User, Note
from .extensions import db
from flask_jwt_extended import (
    create_access_token,
    jwt_required,
    get_jwt_identity
)

api = Blueprint("api", __name__)

# SIGNUP
@api.route("/signup", methods=["POST"])
def signup():
    data = request.get_json()

    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "User exists"}), 400

    user = User(username=data["username"])
    user.set_password(data["password"])

    db.session.add(user)
    db.session.commit()

    return jsonify({"message": "User created"}), 201


# LOGIN
@api.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(username=data["username"]).first()

    if not user or not user.check_password(data["password"]):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=user.id)

    return jsonify({"token": token}), 200


# ME
@api.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)

    return jsonify({"id": user.id, "username": user.username}), 200


# CREATE NOTE
@api.route("/notes", methods=["POST"])
@jwt_required()
def create_note():
    user_id = get_jwt_identity()
    data = request.get_json()

    note = Note(
        title=data["title"],
        content=data["content"],
        user_id=user_id
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({"message": "Note created"}), 201


# GET NOTES (WITH PAGINATION)
@api.route("/notes", methods=["GET"])
@jwt_required()
def get_notes():
    user_id = get_jwt_identity()

    page = int(request.args.get("page", 1))
    per_page = 5

    notes = Note.query.filter_by(user_id=user_id).paginate(page=page, per_page=per_page)

    return jsonify({
        "notes": [
            {"id": n.id, "title": n.title, "content": n.content}
            for n in notes.items
        ],
        "total": notes.total
    })


# UPDATE NOTE
@api.route("/notes/<int:id>", methods=["PATCH"])
@jwt_required()
def update_note(id):
    user_id = get_jwt_identity()

    note = Note.query.get_or_404(id)

    if note.user_id != user_id:
        return jsonify({"error": "Unauthorized"}), 403

    data = request.get_json()

    note.title = data.get("title", note.title)
    note.content = data.get("content", note.content)

    db.session.commit()

    return jsonify({"message": "Updated"}), 200


# DELETE NOTE
@api.route("/notes/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_note(id):
    user_id = get_jwt_identity()

    note = Note.query.get_or_404(id)

    if note.user_id != user_id:
        return jsonify({"error": "Unauthorized"}), 403

    db.session.delete(note)
    db.session.commit()

    return jsonify({"message": "Deleted"}), 200