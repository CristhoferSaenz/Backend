from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from db import db
from models import TrainerModel
from schemas import TrainerCreate, TrainerResponse


class TrainerListResource(Resource):
    def get(self):
        trainers = TrainerModel.query.all()
        return [TrainerResponse.model_validate(t).model_dump(mode="json") for t in trainers], 200

    def post(self):
        try:
            data = TrainerCreate(**(request.get_json() or {}))
        except ValidationError as err:
            return {"msg": "Datos inválidos", "errores": err.errors()}, 400

        if TrainerModel.query.filter_by(email=data.email).first():
            return {"msg": "Ya existe un entrenador con ese correo"}, 409

        trainer = TrainerModel(
            name=data.name, specialty=data.specialty, email=data.email
        )
        db.session.add(trainer)
        db.session.commit()
        return TrainerResponse.model_validate(trainer).model_dump(mode="json"), 201