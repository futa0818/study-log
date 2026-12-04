from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField, IntegerField, DateField, TextAreaField
from wtforms.validators import DataRequired, Length, Optional, Email, EqualTo
from wtforms import PasswordField

class StudyLogForm(FlaskForm):
    title = StringField(
        "タイトル",
        validators=[
            DataRequired(message="タイトルを入力してください"),
            Length(max=100, message="100文字以内で入力してください")
        ]
    )

    category = SelectField(
        "カテゴリー",
        choices=[
            ("", "選択してください"),
            ("html", "HTML"),
            ("css", "CSS"),
            ("javascript", "JavaScript"),
            ("python", "Python"),
            ("other", "その他")
        ],
        validators=[
            DataRequired(message="カテゴリーを選択してください")
        ]
    )

    study_time = IntegerField(
        "学習時間(分)",
        validators=[
            DataRequired(message="学習時間を入力してください")
        ]
    )

    studied_on = DateField(
        "学習日",
        format="%Y-%m-%d",
        validators=[
            DataRequired(message="学習日を入力してください")
        ]
    )

    body = TextAreaField(
        "本文",
        validators=[
            Optional(),
            Length(max=2000, message="2000文字以内で入力してください")
        ]
    )

    submit = SubmitField("登録")


class RegisterForm(FlaskForm):
    username = StringField(
        "ユーザー名",
        validators=[DataRequired(message="ユーザー名を入力してください")]
    )

    email = StringField(
        "メールアドレス",
        validators=[
            DataRequired(message="メールアドレスを入力してください"),
            Email(message="有効なメールアドレスを入力してください")
        ]
    )

    password = PasswordField(
        "パスワード",
        validators=[DataRequired(message="パスワードを入力してください")]
    )

    confirm_password = PasswordField(
        "パスワード確認",
        validators=[
            DataRequired(message="確認用パスワードを入力してください"),
            EqualTo("password", message="パスワードが一致しません")
        ]
    )

    submit = SubmitField("登録")


class LoginForm(FlaskForm):
    email = StringField(
        "メールアドレス",
        validators=[
            DataRequired(message="メールアドレスを入力してください"),
            Email(message="有効なメールアドレスを入力してください")
        ]
    )

    password = PasswordField(
        "パスワード",
        validators=[DataRequired(message="パスワードを入力してください")]
    )

    submit = SubmitField("ログイン")