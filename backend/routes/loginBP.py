from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user
from sqlalchemy import select

from ..authentication import get_hasher
from ..extensions import db
from ..forms.auth_form import LoginForm
from ..models.user_models import User

bp = Blueprint("auth", __name__)

def _safe_next(target: str | None) -> str:
    """Only follow ?next= to pages on this site, so it can't redirect to a phishing page."""
    if target and target.startswith("/") and not target.startswith("//") and "\\" not in target:
        return target
    return url_for("main.index")

@bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.index"))

    form = LoginForm()
    if form.validate_on_submit():
        email = (form.email.data or "").strip().lower()
        password = form.password.data or ""
        user = db.session.scalar(select(User).where(User.email == email))
        valid = False
        if user:
            valid = get_hasher().checkPassword(password, user.password_hash)

        if valid and login_user(user, remember=form.remember.data):
            return redirect(_safe_next(request.args.get("next")))

        flash("Invalid email or password", "error")

    return render_template("login.html", form=form)

@bp.get("/test-login")
@login_required
def login_test():
    return "You are currrently logged in as "+current_user.email

@bp.post("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))