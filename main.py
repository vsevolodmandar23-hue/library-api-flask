from flasgger import Swagger
from flask import Flask
from flask_restful import Api

from api.books import BookListResource, BookResource


def create_app():
    app = Flask(__name__)
    app.config["SWAGGER"] = {"title": "Library API", "uiversion": 3}
    Swagger(app)

    api = Api(app)
    api.add_resource(BookListResource, "/books")
    api.add_resource(BookResource, "/books/<string:book_id>")

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
