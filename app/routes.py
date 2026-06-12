from flask import Blueprint

bq= Blueprint("main", __name__,url_prefix="")

@bq.route("/")
def home():
    return "home (blueprint)"