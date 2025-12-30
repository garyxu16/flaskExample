from flask import Blueprint, request, jsonify
from database import db, User, Post

main_bp = Blueprint('main', __name__)

# --- GET ROUTES ---
@main_bp.route("/", methods = ["GET"])
def default_index():
    return "Hello Flask!"


# --- GET BY SPECIFIC FIELDS ---

@main_bp.route("/users/<username>", methods=["GET"])
def get_user_by_username(username):
    """Fetches a single user by their unique username."""
    # Use .filter_by() for non-primary key lookups
    user = db.session.execute(
        db.select(User).filter_by(username=username)
    ).scalar_one_or_none()

    if user is None:
        return jsonify({"error": f"User '{username}' not found"}), 404

    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "posts": [{"id": p.id, "title": p.title} for p in user.posts]
    }), 200

@main_bp.route("/posts/<int:post_id>", methods=["GET"])
def get_post_by_id(post_id):
    """Fetches a single post by its primary key ID."""
    # Use .get() for primary key lookups (fastest method)
    post = db.session.get(Post, post_id)

    if post is None:
        return jsonify({"error": f"Post ID {post_id} not found"}), 404

    return jsonify({
        "id": post.id,
        "title": post.title,
        "author": post.author.username,
        "user_id": post.user_id
    }), 200


@main_bp.route("/users", methods=["GET"])
def get_all_users():
    """Fetches all users from the database."""
    # modern SQLAlchemy 2.0+ select statement
    users = db.session.execute(db.select(User)).scalars().all()
    
    result = [
        {
            "id": user.id, 
            "username": user.username, 
            "email": user.email,
            "post_count": len(user.posts) # Accessing the relationship
        } 
        for user in users
    ]
    return jsonify(result), 200

@main_bp.route("/posts", methods=["GET"])
def get_all_posts():
    """Fetches all posts from the database."""
    posts = db.session.execute(db.select(Post)).scalars().all()
    
    result = [
        {
            "id": post.id, 
            "title": post.title, 
            "author": post.author.username, # Accessing the relationship
            "user_id": post.user_id
        } 
        for post in posts
    ]
    return jsonify(result), 200

# --- POST ROUTES ---

@main_bp.route("/add_user", methods=["POST"])
def add_user_route():
    data = request.get_json()
    if not data or "username" not in data or "email" not in data:
        return jsonify({"error": "Missing username or email"}), 400
    try:
        new_user = User(username=data["username"], email=data["email"])
        db.session.add(new_user)
        db.session.commit()
        return jsonify({"message": "User created", "id": new_user.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@main_bp.route("/add_post", methods=["POST"])
def add_post_route():
    data = request.get_json()
    if not data or "title" not in data or "user_id" not in data:
        return jsonify({"error": "Missing title or user_id"}), 400
    try:
        new_post = Post(title=data["title"], user_id=data["user_id"])
        db.session.add(new_post)
        db.session.commit()
        return jsonify({"message": "Post created", "id": new_post.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
