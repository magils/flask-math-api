from flask.views import MethodView
from flask_smorest import Blueprint, abort
from api.math_service import convert_to_base

blp = Blueprint("base-convertion", "base-convertion", url_prefix="/math/numbers/base")

@blp.route("/<string:base>/<string:value>")
class BaseConvetion(MethodView):
    
    @blp.response(200)
    def get(self, base, value):
        try:
            value = int(value)
            result = convert_to_base(value, base)
            return {
                "value": result
            }
        except ValueError as ex:
            abort(400, message=str(ex))
