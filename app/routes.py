from flask import render_template, redirect, url_for, flash
from app import app, db
from app.forms import AddUser, AddTask, UpdateUser, UpdateTask, DeleteUser, DeleteTask
from app.models import User, Task
from sqlalchemy import text
from sqlalchemy.orm import joinedload

@app.route("/", methods=["GET", "POST"])
@app.route("/index", methods=["GET", "POST"])
def index():
    return render_template("index.html", title="Homepage")


@app.route("/add_user",methods=["GET", "POST"])
def add_user():
    form = AddUser()
    if form.validate_on_submit():
        check_if_user_exist = db.session.query(User).filter_by(email=form.email.data).first()
        if check_if_user_exist:
            flash(f"User with following email already exists: {form.email.data}")
            return redirect(url_for("add_user"))
        
        new_user = User(name=form.username.data, email=form.email.data)
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("add_user.html", form=form)

@app.route("/query_users",methods=["GET", "POST"])
def query_users():
    users = db.session.query(User).all()
    return render_template("query_users.html", users=users)

@app.route("/add_task", methods=["GET", "POST"])
def add_task():
    form = AddTask()
    if form.validate_on_submit():
        user = db.session.query(User).filter_by(email=form.email.data).first()
        if not user:
            flash("No user with that email")
            return redirect(url_for("add_task"))
        task = db.session.query(Task).filter_by(title=form.title.data).first()
        if task:
            flash("Task with that title already exist")
            return redirect(url_for("add_task"))
        db.session.add(Task(title=form.title.data, description=form.description.data, user_id=user.id))
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("add_task.html", form=form)


@app.route("/query_tasks",methods=["GET", "POST"])
def query_tasks():
    tasks = Task.query.options(joinedload(Task.user)).all()
    return render_template("query_tasks.html", tasks=tasks)

@app.route("/update_user",methods=["GET", "POST"])
def update_user():
    form = UpdateUser()
    
    if form.validate_on_submit():
        user = db.session.query(User).filter_by(email=form.email.data).first()
        if not user:
            flash("No user with that email")
            return redirect(url_for("update_user"))
        user.name = form.new_name.data or user.name
        user.email = form.new_email.data
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("update_user.html", form=form)

@app.route("/update_task",methods=["GET", "POST"])
def update_task():
    form = UpdateTask()
    if form.validate_on_submit():
        task = db.session.query(Task).filter_by(title=form.title.data).first()
        if not task:
            flash("No task with that title")
            return redirect(url_for("update_task"))
        task.title = form.new_title.data or task.title
        task.description = form.new_description.data or task.description
        db.session.commit()
        return redirect("index")
    return render_template("update_task.html", form=form)

@app.route("/delete_user",methods=["GET", "POST"])
def delete_user():
    form = DeleteUser()
    if form.validate_on_submit():
        user =  db.session.query(User).filter_by(email=form.email.data).first()
        if not user:
            flash("No user with that email")
            return redirect(url_for("delete_user"))
        db.session.delete(user)
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("delete_user.html", form=form)

@app.route("/delete_task",methods=["GET", "POST"])
def delete_task():
    form = DeleteTask()
    if form.validate_on_submit():
        task =  db.session.query(Task).filter_by(title=form.title.data).first()
        if not task:
            flash("No task with that title")
            return redirect(url_for("delete_task"))
        db.session.delete(task)
        db.session.commit()
        return redirect(url_for("index"))
    return render_template("delete_task.html", form=form)

