import os

from flask import Flask
from service.config import configByName
from service.models import db
from service.routes import api_bp

def createApp(configName=None):

    app = Flask(__name__)

    if configName is None:
        configName = os.getenv("FlaskENV","development")

    configClass = configByName.get(configName, configByName['development'])
    app.config.from_object(configClass)

    db.init_app(app)

    app.register_blueprint(api_bp)
    return app

app = createApp()

