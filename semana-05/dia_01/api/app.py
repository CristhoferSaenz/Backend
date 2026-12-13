from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql+psycopg2://postgres:root@localhost:5432/restaurante"
db = SQLAlchemy(app)


class Artistas(db.Model):
    __tablename__ = "artistas"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False)
    genero = db.Column(db.String(50), nullable=False)
    pais_origen = db.Column(db.String(50))
    activo = db.Column(db.Boolean, default=True)
    fecha_creacion = db.Column(db.DateTime, server_default=db.func.now())

    def to_dic(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "genero": self.genero,
            "pais_origen": self.pais_origen,
            "activo": self.activo,
            "fecha_creacion": self.fecha_creacion.isoformat() if self.fecha_creacion else None,
        }


class Canciones(db.Model):
    __tablename__ = "canciones"
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    album = db.Column(db.String(150))
    duracion_segundos = db.Column(db.Integer)
    anio_lanzamiento = db.Column(db.Integer)
    artista_id = db.Column(db.Integer, db.ForeignKey("artistas.id"), nullable=False)


@app.route("/api/artistas", methods=["GET"])
def get_artistas():
    artistas = Artistas.query.all()
    return {
        "artistas": [artista.to_dic() for artista in artistas]
    }, 200


@app.route("/api/artistas/<int:id>", methods=["GET"])
def get_single_artist(id):
    artista = Artistas.query.get(id)
    if artista is None:
        return {"msg": "Artista no encontrado"}, 404

    return artista.to_dic(), 200


# Endpoint para crear un artista -> /api/add-artistas [POST]
@app.route("/api/add-artistas", methods=["POST"])
def add_artistas():
    data = request.get_json(silent=True)

    if not data:
        return {"msg": "Debes de enviar la informacion"}, 400

    if "nombre" not in data or not data["nombre"]:
        return {"msg": "Debes de enviar el nombre del artista"}, 400

    if "genero" not in data or not data["genero"]:
        return {"msg": "Debes de enviar el genero"}, 400

    nuevo_artista = Artistas(
        nombre=data["nombre"],
        genero=data["genero"],
        pais_origen=data.get("pais_origen")
    )

    db.session.add(nuevo_artista)
    db.session.commit()

    return {
        "msg": "Creacion exitosa",
        "artista": nuevo_artista.to_dic()
    }, 201


@app.route("/api/del-artistas/<int:id>", methods=["DELETE"])
def delete_artista(id):
    artista = Artistas.query.get(id)
    if artista is None:
        return {"msg": "Artista no encontrado"}, 404

    db.session.delete(artista)
    db.session.commit()

    return {"msg": "Artista eliminado exitosamente"}, 200


if __name__ == "__main__":
    app.run(debug=True)