from flask_smorest import Blueprint, abort
from flask.views import MethodView
from api.schemas import *
import math

blp = Blueprint("basic-math", "basic-math", url_prefix="/math/operators")

@blp.route("/")
class MathOperations(MethodView):
    
    @blp.arguments(MathOperatioRequestSchema)
    @blp.response(200)
    def post(self, math_request):
        value1 = math_request.get("value1")
        value2 = math_request.get("value2")
        operator = math_request.get("operator")
        result = 0

        if not operator:
            abort(400, message="Operator cannot be empty or None")

        if operator == "addition":
            result = value1 + value2
        elif operator == "substraction":
            result = value1 - value2
        elif operator == "multiplication":
            result = value1 * value2
        elif operator == "division":
            result = value1 / value2
        elif operator == "pow":
            result = math.pow(value1, value2)
        else:
            result = -1

        return {
            "result": result
        }
