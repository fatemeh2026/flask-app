from flask import Blueprint
products= Blueprint("products", __name__)

@products.route("/")
def home():
    return "products"

@products.route("/list")
def list_products():
    return "All products"