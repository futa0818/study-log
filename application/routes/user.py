from flask import Blueprint
from flask import render_template, redirect, url_for, flash
from application.extensions import db
from application.models import Account
from application.forms import RegisterForm
from flask_login import login_user
from application.forms import LoginForm
from flask_login import login_required, logout_user
from flask_login import current_user, login_required

user_bp = Blueprint(
    "user",
    __name__,
    url_prefix="/user"
)

@user_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()

    if form.validate_on_submit():

        existing_user = db.session.scalar(
            db.select(Account).filter_by(
                email=form.email.data
            )
        )

        if existing_user:
            flash("このメールアドレスは登録済みです。")
            return render_template(
                "user/register.html",
                form=form
            )

        user = Account(
            username=form.username.data,
            email=form.email.data
        )

        user.set_password(form.password.data)

        db.session.add(user)
        db.session.commit()

        flash("ユーザー登録が完了しました。")
        return redirect(url_for("user.login"))

    return render_template(
        "user/register.html",
        form=form
    )


@user_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():

        user = db.session.scalar(
            db.select(Account).filter_by(
                email=form.email.data
            )
        )

        if user and user.check_password(
            form.password.data
        ):
            login_user(user)

            return redirect(
                url_for("user.mypage")
            )

        flash("メールアドレスまたはパスワードが正しくありません。")

    return render_template(
        "user/login.html",
        form=form
    )

@user_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()

    return redirect(
        url_for("user.login")
    )

@user_bp.route("/mypage")
@login_required
def mypage():
    return render_template(
        "user/mypage.html",
        user=current_user
    )