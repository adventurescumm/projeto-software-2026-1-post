import uuid
from db import db

class Post(db.Model):
    __tablename__ = "post"

    id = db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    titulo = db.Column(db.String(100), nullable=False, unique=False)
    mensagem = db.Column(db.String(120), nullable=False, unique=False)
    data = db.Column(db.DateTime)
    id_usuario = db.Column(db.String(120), nullable=False)