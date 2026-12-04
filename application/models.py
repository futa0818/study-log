from .extensions import db, login_manager
from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

class StudyLog(db.Model):
    __tablename__ = "studylog"

    # ID
    id = db.Column(
        db.Integer,
        primary_key=True
    )

    # タイトル
    title = db.Column(
        db.String(100),
        nullable=False
    )

    # 本文
    body = db.Column(
        db.String(100),
        nullable=False
    )

    # カテゴリー
    category = db.Column(
        db.String(100),
        nullable=False
    )

    # 勉強時間
    study_time = db.Column(
        db.Integer,
        nullable=False
    )

    # 勉強した日付
    studied_on = db.Column(
        db.Date,
        nullable=False
    )

    # データベースに登録した日
    created_at = db.Column(
        db.Date,
        nullable=False, 
        default=datetime.now
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("accounts.id"),
        nullable=False
    )

class Account(UserMixin, db.Model):
    __tablename__ = "accounts"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(80),
        nullable=False
    )

    email = db.Column(
        db.String(255),
        # 重複をさせない
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    created_at = db.Column(
        db.Date,
        nullable=False, 
        default=datetime.now
    )
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(Account, int(user_id))