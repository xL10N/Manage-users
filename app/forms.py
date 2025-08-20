from flask_wtf import FlaskForm
from wtforms import StringField, EmailField, SubmitField
from wtforms.validators import DataRequired, Email


class AddUser(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    email = EmailField("Email", validators=[DataRequired(), Email()])
    submit = SubmitField("Add user")

class AddTask(FlaskForm):
    email = EmailField("Email", validators=[DataRequired(), Email()])
    title =  StringField("Title", validators=[DataRequired()])
    description = StringField("Description")
    submit = SubmitField("Add task")

class UpdateUser(FlaskForm):
    email = EmailField("Enter the email of the user you want to update", validators=[Email(), DataRequired()])
    new_name = StringField("New name (leave blank to stay the same)")
    new_email = EmailField("New email", validators=[Email(), DataRequired()])
    submit = SubmitField("Update user")

class UpdateTask(FlaskForm):
    title = StringField("Enter the title of the task you want to update", validators=[DataRequired()])
    new_title = StringField("New title (leave blank to stay the same)")
    new_description = StringField("New Description (leave blank to stay the same)")
    submit = SubmitField("Update task")

class DeleteUser(FlaskForm):
    email = EmailField("Email of the user to delete", validators=[DataRequired(), Email()])
    submit = SubmitField("Delete user")

class DeleteTask(FlaskForm):
    title = StringField("Title of the task to delete", validators=[DataRequired()])
    submit = SubmitField("Delete user")
