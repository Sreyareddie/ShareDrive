from flask import Flask
from app.extensions import db, bcrypt, jwt,cors,mail
from app.main.controllers import blueprint

def create_app():
    app = Flask(__name__)
    app.config.from_object('app.main.config.dev_config.DevConfig')
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    cors.init_app(app)
    mail.init_app(app)
    app.register_blueprint(blueprint)
    
    return app


