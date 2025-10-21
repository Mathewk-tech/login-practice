from flask import Flask
from flask_cors import CORS
from flask_migrate import Migrate
from dotenv import load_dotenv
import os
from extensions import db,jwt
from auth import auth_bp


load_dotenv()
migrate=Migrate()
def create_app():
    app=Flask(__name__)
    #create a .env file and put the database url
    app.config["SQLALCHEMY_DATABASE_URI"]=os.getenv("Database_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"]=os.getenv("Flask_JWT_SECRET_KEY")
    db.init_app(app)
    jwt.init_app(app)

    app.register_blueprint(auth_bp,url_prefix='/auth')
    @app.route("/")
    def home():
        return "Server is running"
    for rule in app.url_map.iter_rules():
        print(rule)

    return app


if __name__=="__main__":
    app=create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True,port=5000)

