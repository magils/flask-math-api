from flask_smorest import Blueprint
from flask.views import MethodView
from api import math_service

blp = Blueprint("number-checks", "number-checks", url_prefix = "/math/checks")

@blp.route("/is-prime/<int:value>")
class NumberIsPrimeCheck(MethodView):

    @blp.response(200)
    def get(self, value):
        return {"result": math_service.check_is_prime(value)}


@blp.route("/is-palindrome/<int:value>")
class NumberIsPalindromeCheck(MethodView):

    @blp.response(200)
    def get(self, value):
        return {"result": math_service.check_is_palindrome(value)}


@blp.route("/is-square/<int:value>")
class NumberIsSquareCheck(MethodView):

    @blp.response(200)
    def get(self, value):
        return {"result": math_service.check_is_square(value)}


@blp.route("/is-cube/<int:value>")
class NumberIsCubeCheck(MethodView):

    @blp.response(200)
    def get(self, value):
        return {"result": math_service.check_is_cube(value)}


@blp.route("/is-perfect/<int:value>")
class NumberIsPerfectCheck(MethodView):

    @blp.response(200)
    def get(self, value):
        return {"result": math_service.check_is_perfect(value)}


@blp.route("/is-fibonacci/<int:value>")
class NumberIsFibonacciCheck(MethodView):

    @blp.response(200)
    def get(self, value):
        return {"result": math_service.check_is_fibonacci(value)}