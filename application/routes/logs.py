from flask import Blueprint, render_template, redirect, url_for
from application.extensions import db
from application.models import StudyLog
from application.forms import StudyLogForm
from flask_login import login_required
from flask_login import current_user

logs_bp = Blueprint("logs_bp", __name__)

# ログ一覧
@logs_bp.route("/logs")
@login_required
def studylogs():
    studylogs_list = db.session.scalars(
        db.select(StudyLog)
        .filter_by(user_id=current_user.id)  # ← ログイン中のユーザーで絞り込む
        .order_by(StudyLog.id)
    ).all()

    return render_template(
        "logs/list.html",
        studylogs=studylogs_list
    )

# ログ登録
@logs_bp.route("/logs/new", methods=["GET", "POST"])
@login_required
def studylog_new():
    form = StudyLogForm()

    if form.validate_on_submit():
        new_studylog = StudyLog(
            title=form.title.data,
            category=form.category.data,
            study_time=form.study_time.data,
            studied_on=form.studied_on.data,
            body=form.body.data,
            user_id=current_user.id
        )

        db.session.add(new_studylog)
        db.session.commit()

        return redirect(url_for("logs_bp.studylogs"))

    return render_template(
        "logs/form.html",
        form=form
    )

# ログ詳細
@logs_bp.route("/logs/<int:studylog_id>")
def studylog_detail(studylog_id):
    # データベースから指定されたIDのデータを1件だけ取得する（見つからなかったら404エラーを出す）
    studylog = db.get_or_404(StudyLog, studylog_id)

    return render_template(
        "logs/detail.html",
        studylog=studylog
    )

# 学習記録の編集
@logs_bp.route("/logs/<int:studylog_id>/edit", methods=["GET", "POST"])
def studylog_edit(studylog_id):
    # 編集する対象のデータをデータベースから探す（なければ404）
    studylog = db.get_or_404(StudyLog, studylog_id)

    # 既存のデータをフォームにあらかじめセット（obj=studylog）してフォームを作る
    form = StudyLogForm(obj=studylog)

    if form.validate_on_submit():
        # 送信されてきた新しい内容でデータを上書きする
        studylog.title = form.title.data
        studylog.category = form.category.data
        studylog.study_time = form.study_time.data
        studylog.studied_on = form.studied_on.data
        studylog.body = form.body.data

        # データベースを更新
        db.session.commit()

        # 編集が終わったら、その記録の詳細ページへリダイレクト
        return redirect(url_for("logs_bp.studylog_detail", studylog_id=studylog.id))

    # GETアクセスのときは、今のデータがすでに入った状態で form.html を表示する
    return render_template(
        "logs/form.html",
        form=form,
        edit_mode=True  # テンプレート側で「新規作成か編集か」を判別したい場合に便利です
    )


# 学習記録の削除
@logs_bp.route("/logs/<int:studylog_id>/delete", methods=["POST"])
def studylog_delete(studylog_id):
    # 削除する対象のデータを取得
    studylog = db.get_or_404(StudyLog, studylog_id)

    # データベースから削除してコミットする
    db.session.delete(studylog)
    db.session.commit()

    # 削除が終わったら一覧画面へリダイレクト
    return redirect(url_for("logs_bp.studylogs"))