from flask import request
from flask_restful import Resource
from pydantic import ValidationError
from db import db
from models import RoutineModel, TrainerModel, MemberModel
from schemas import RoutineCreate, RoutineUpdate, RoutineResponse
from utils import upload_routine_image, delete_routine_image


def _get_payload_and_file():
    if request.content_type and request.content_type.startswith("multipart/form-data"):
        raw = dict(request.form)
        if "duration_minutes" in raw and raw["duration_minutes"] != "":
            raw["duration_minutes"] = int(raw["duration_minutes"])
        if "trainer_id" in raw and raw["trainer_id"] != "":
            raw["trainer_id"] = int(raw["trainer_id"])
        if "member_id" in raw:
            if raw["member_id"] in ("", "null", "None", None):
                raw["member_id"] = None
            else:
                raw["member_id"] = int(raw["member_id"])
        return raw, request.files.get("image")
    return request.get_json() or {}, None


class RoutineListResource(Resource):
    def get(self):
        routines = RoutineModel.query.all()
        return [RoutineResponse.model_validate(r).model_dump(mode="json") for r in routines], 200

    def post(self):
        raw_data, image_file = _get_payload_and_file()
        try:
            data = RoutineCreate(**raw_data)
        except ValidationError as err:
            return {"msg": "Datos inválidos", "errores": err.errors()}, 400

        if not db.session.get(TrainerModel, data.trainer_id):
            return {"msg": "El entrenador indicado no existe"}, 404

        if data.member_id is not None and not db.session.get(MemberModel, data.member_id):
            return {"msg": "El socio indicado no existe"}, 404

        image_url = None
        image_public_id = None
        if image_file and image_file.filename:
            uploaded = upload_routine_image(image_file)
            image_url = uploaded["image_url"]
            image_public_id = uploaded["image_public_id"]

        routine = RoutineModel(
            title=data.title,
            description=data.description,
            difficulty=data.difficulty,
            duration_minutes=data.duration_minutes,
            trainer_id=data.trainer_id,
            member_id=data.member_id,
            image_url=image_url,
            image_public_id=image_public_id,
        )
        db.session.add(routine)
        db.session.commit()
        return RoutineResponse.model_validate(routine).model_dump(mode="json"), 201


class RoutineResource(Resource):
    def get(self, routine_id: int):
        routine = db.session.get(RoutineModel, routine_id)
        if not routine:
            return {"msg": "Rutina no encontrada"}, 404
        return RoutineResponse.model_validate(routine).model_dump(mode="json"), 200

    def put(self, routine_id: int):
        return self._update(routine_id)

    def patch(self, routine_id: int):
        return self._update(routine_id)

    def _update(self, routine_id: int):
        routine = db.session.get(RoutineModel, routine_id)
        if not routine:
            return {"msg": "Rutina no encontrada"}, 404

        raw_data, image_file = _get_payload_and_file()
        try:
            data = RoutineUpdate(**raw_data)
        except ValidationError as err:
            return {"msg": "Datos inválidos", "errores": err.errors()}, 400

        updates = data.model_dump(exclude_unset=True)

        if "trainer_id" in updates and not db.session.get(TrainerModel, updates["trainer_id"]):
            return {"msg": "El entrenador indicado no existe"}, 404

        if "member_id" in updates and updates["member_id"] is not None:
            if not db.session.get(MemberModel, updates["member_id"]):
                return {"msg": "El socio indicado no existe"}, 404

        if image_file and image_file.filename:
            delete_routine_image(routine.image_public_id)
            uploaded = upload_routine_image(image_file)
            updates["image_url"] = uploaded["image_url"]
            updates["image_public_id"] = uploaded["image_public_id"]

        for field, value in updates.items():
            setattr(routine, field, value)

        db.session.commit()
        return RoutineResponse.model_validate(routine).model_dump(mode="json"), 200

    def delete(self, routine_id: int):
        routine = db.session.get(RoutineModel, routine_id)
        if not routine:
            return {"msg": "Rutina no encontrada"}, 404

        delete_routine_image(routine.image_public_id)
        db.session.delete(routine)
        db.session.commit()
        return {"msg": "Rutina eliminada correctamente"}, 200