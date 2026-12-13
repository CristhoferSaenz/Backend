from flask_restful import Api
from resources import (
    TrainerListResource,
    MemberListResource,
    RoutineListResource,
    RoutineResource,
)


def register_routes(api: Api):
    api.add_resource(TrainerListResource, "/api/trainers")
    api.add_resource(MemberListResource, "/api/members")
    api.add_resource(RoutineListResource, "/api/routines")
    api.add_resource(RoutineResource, "/api/routines/<int:routine_id>")