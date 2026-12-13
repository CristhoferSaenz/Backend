from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from db import db
from models import MemberModel
from schemas import MemberCreate, MemberResponse


class MemberListResource(Resource):
    def get(self):
        members = MemberModel.query.all()
        return [MemberResponse.model_validate(m).model_dump(mode="json") for m in members], 200

    def post(self):
        try:
            data = MemberCreate(**(request.get_json() or {}))
        except ValidationError as err:
            return {"msg": "Datos inválidos", "errores": err.errors()}, 400

        if MemberModel.query.filter_by(email=data.email).first():
            return {"msg": "Ya existe un socio con ese correo"}, 409

        member = MemberModel(
            full_name=data.full_name,
            email=data.email,
            plan_name=data.plan_name,
            active=data.active,
        )
        db.session.add(member)
        db.session.commit()
        return MemberResponse.model_validate(member).model_dump(mode="json"), 201