# Acá se importan todos los modelos para que SQLAlchemy los descubra.
# Cada vez que crees un modelo nuevo, importalo acá.
from .trainer import TrainerModel
from .member import MemberModel
from .routine import RoutineModel

__all__ = ["TrainerModel", "MemberModel", "RoutineModel"]
