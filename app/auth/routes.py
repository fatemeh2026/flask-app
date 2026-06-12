from flask import Blueprint
auth=Blueprint("auth", __name__)

@auth.route("/login")
def logi():
    return "loging auth"

@auth.route("/register")
def register():
    return "register auth"