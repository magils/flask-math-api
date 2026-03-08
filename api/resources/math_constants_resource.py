from flask_smorest import Blueprint, abort 
from flask.views import MethodView
from api.constants import constants_map

blp = Blueprint("math-constants", "math-constants", url_prefix="/math/constants")

@blp.route("/<constant_name>")
class MathConstants(MethodView):

    @blp.response(200)  
    def get(self, constant_name):
        constant_value = constants_map.get(constant_name)

        if not constant_value:
            abort(404, message=f"Constant '{constant_name}' not found")

        return {
            "value": constant_value
        }