from flask_smorest import Api
from flask import Flask
from api.resources.math_operations_resource import blp as math_blp
from api.resources.math_constants_resource import blp as math_constants_blp
from api.resources.base_convertion_resource import blp as base_convertion_blp
from api.resources.randomizer_resource import blp as randomizer_blp
from api.resources.number_checks_resource import blp as number_checks_blp


def create_app():
    app = Flask(__name__)
    app.config["API_TITLE"] = "learning-flask-smorest"
    app.config["API_VERSION"] = "1.0"
    app.config["OPENAPI_VERSION"] = "3.0.3"

    api = Api(app)

    api.register_blueprint(math_blp)
    api.register_blueprint(math_constants_blp)
    api.register_blueprint(base_convertion_blp)
    api.register_blueprint(randomizer_blp)
    api.register_blueprint(number_checks_blp)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)