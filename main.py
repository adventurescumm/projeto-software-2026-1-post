from flask import Flask, request, jsonify
from db import db
from models import Post
import os
from datetime import datetime

postgres_user = os.environ.get('POSTGRES_USER', 'appuser')
postgres_password = os.environ.get('POSTGRES_PASSWORD', 'apppass')
postgres_url = os.environ.get('POSTGRES_URL', 'localhost')

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = f"postgresql://{postgres_user}:{postgres_password}@{postgres_url}:5432/post"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/post", methods=["POST"])
def create_post():
    data = request.json

    post = Post(
        titulo=data["titulo"],
        mensagem=data["mensagem"],
        id_usuario=data["id_usuario"],
        data=datetime.now()
    )

    db.session.add(post)
    db.session.commit()

    return jsonify({
        "id": str(post.id),
        "titulo": post.titulo,
        "mensagem": post.mensagem,
        "data": post.data,
        "id_usuario": post.id_usuario
    }), 201

@app.route("/posts", methods=["GET"])
def list_posts():
    posts = Post.query.all()

    return [
        {
            "id": str(post.id),
            "titulo": post.titulo,
            "mensagem": post.mensagem,
            "data": post.data,
            "id_usuario": post.id_usuario
        }
        for post in posts
    ], 200

if __name__ == "__main__":
    app.run(debug=True, port=5000)
