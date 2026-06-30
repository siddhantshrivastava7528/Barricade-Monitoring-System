from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import flash

from flask_login import login_user
from flask_login import logout_user
from flask_login import login_required
from flask_login import current_user

from database.db import db
from database.user import User

auth_bp = Blueprint(
    "auth",
    __name__
)


# ---------------------------------------------------------
# LOGIN
# ---------------------------------------------------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:

        if current_user.role == "Admin":
            return redirect(url_for("admin.dashboard"))

        elif current_user.role == "Committee":
            return redirect(url_for("committee.dashboard"))

        elif current_user.role == "Sectional Head":
            return redirect(url_for("sectional.dashboard"))

        return redirect(url_for("home.home"))

    if request.method == "POST":

        cpf = request.form.get("cpf_number")
        password = request.form.get("password")

        user = User.query.filter_by(
            cpf_number=cpf
        ).first()

        if user and user.check_password(password):

            login_user(user)

            # -------------------------------
            # First Login → Force Password Reset
            # -------------------------------

            if user.first_login:

                return redirect(
                    url_for("auth.reset_password")
                )

            flash(
                "Login Successful",
                "success"
            )

            if user.role == "Admin":
                return redirect(url_for("admin.dashboard"))

            elif user.role == "Committee":
                return redirect(url_for("committee.dashboard"))

            elif user.role == "Sectional Head":
                return redirect(url_for("sectional.dashboard"))

            return redirect(url_for("home.home"))

        flash(
            "Invalid CPF Number or Password",
            "danger"
        )

    return render_template(
        "login.html"
    )


# ---------------------------------------------------------
# RESET PASSWORD
# ---------------------------------------------------------
@auth_bp.route("/reset-password", methods=["GET", "POST"])
@login_required
def reset_password():

    if request.method == "POST":

        password = request.form.get("password")
        confirm = request.form.get("confirm_password")

        if password != confirm:

            flash(
                "Passwords do not match.",
                "danger"
            )

            return redirect(
                url_for("auth.reset_password")
            )

        current_user.set_password(password)

        current_user.first_login = False

        db.session.commit()

        flash(
            "Password changed successfully.",
            "success"
        )

        if current_user.role == "Admin":
            return redirect(url_for("admin.dashboard"))

        elif current_user.role == "Committee":
            return redirect(url_for("committee.dashboard"))

        elif current_user.role == "Sectional Head":
            return redirect(url_for("sectional.dashboard"))

        return redirect(url_for("home.home"))

    return render_template(
        "reset_password.html"
    )

# ---------------------------------------------------------
# LOGOUT
# ---------------------------------------------------------
@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    flash(
        "Logged Out Successfully",
        "info"
    )

    return redirect(
        url_for("auth.login")
    )