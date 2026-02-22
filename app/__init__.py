from flask import Flask
from flask_cors import CORS
from .config import Config
from .extensions import mongo
from .routes import main

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app)
    mongo.init_app(app)

    app.register_blueprint(main)

    return app