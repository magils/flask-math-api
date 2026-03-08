from flask_smorest import Blueprint, abort
from flask.views import MethodView
import random
import sys
from api.schemas import RandomizerQueryArgs

blp = Blueprint("randomizer", "randomizer", url_prefix="/math/random")

@blp.route("/")
class MathRandomizer(MethodView):

    def random_int(self, start, end):
        return random.randint(start, end)
    
    def random_float(self, start, end):
        return random.uniform(start, end)

    def random_bool(self):
        return random.choice([True, False])
    
    @blp.arguments(RandomizerQueryArgs, location="query")
    @blp.response(200)
    def get(self, query_args):
        start_range = query_args.get("range_start")
        end_range = query_args.get("range_end")
        type = query_args.get("type")
        rand_value = None

        if type in ("integer", "float") and start_range > end_range:
            return abort(400, message=f"Start value cannot be greater than end value. Start value: {start_range} - End value: {end_range}")
        
        if type == "bool":
            rand_value = self.random_bool()
        elif type == "float":
            rand_value = self.random_float(start_range, end_range)
        else:
            rand_value = self.random_int(start_range, end_range)

        return {
            "value": rand_value
        }
    
