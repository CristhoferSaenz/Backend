# Punto de entrada de la aplicación.
# Acá se configura Flask, la base de datos, las migraciones
# y se registran las rutas.
import os
from dotenv import load_dotenv
from flask import Flask, jsonify
from flask_migrate import Migrate
from flask_restful import Api
from db import db

load_dotenv()


def create_app() -> Flask:
    app = Flask(__name__)

    database_url = os.getenv("DATABASE_URL", "sqlite:///dev.db")
    # Neon y algunos proveedores usan postgres://; SQLAlchemy espera postgresql://
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)

    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    Migrate(app, db)
    api = Api(app)

    # Importa todos los modelos para que Flask-Migrate los detecte,
    # sin depender de que algún resource los importe.
    import models  # noqa: F401

    from router import register_routes

    register_routes(api)

    @app.get("/health")
    def health():
        return {"status": "ok", "service": "gym-api"}, 200

    @app.errorhandler(404)
    def not_found(_error):
        return jsonify({"msg": "Recurso no encontrado"}), 404

    return app


app = create_app()

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", 5000)),
        debug=os.getenv("DEBUG", "True").lower() == "true",
    )