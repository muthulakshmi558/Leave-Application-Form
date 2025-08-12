from flask import Flask, render_template, flash, redirect, url_for, request
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SubmitField
from wtforms.validators import DataRequired
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)

class LeaveForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    department = StringField("Department", validators=[DataRequired()])
    reason = TextAreaField("Reason", validators=[DataRequired()])
    start_date = DateField("Start Date", format='%Y-%m-%d', validators=[DataRequired()])
    end_date = DateField("End Date", format='%Y-%m-%d', validators=[DataRequired()])
    submit = SubmitField("Apply Leave")

@app.route("/", methods=["GET", "POST"])
@app.route("/leaveapplication", methods=["GET", "POST"])
def leave():
    form = LeaveForm()
    if form.validate_on_submit():
        if form.end_date.data < form.start_date.data:
            form.end_date.errors.append("End Date cannot be earlier than Start Date.")
        else:
            delta = (form.end_date.data - form.start_date.data).days + 1
            flash(f"Leave applied successfully for {delta} day(s).", "success")
            return redirect(url_for("leave"))
    return render_template("leaveapplication.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
