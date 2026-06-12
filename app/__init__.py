from flask import Flask
from config import Config

def create_app():
    app= Flask(__name__)

    app.config.from_object(Config)

    from app.auth.routes import auth
    from app.products.routes import products

    app.register_blueprint(auth, url_prefix="/auth")
    app.register_blueprint(products, url_prefix="/products")

    return app