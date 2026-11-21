from .extensions import db
from datetime import datetime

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
        db.Integer,
        nullable=False
    )

    # データベースに登録した日
    created_at = db.Column(
        db.Date,
        nullable=False, 
        default=datetime.now
    )