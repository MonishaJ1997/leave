

from flask import Flask, render_template, flash, redirect, url_for

from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DateField, SubmitField
from wtforms.validators import DataRequired
from datetime import date

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # Change in production

# --- Leave Application Form ---
class LeaveApplicationForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(message="Name is required")])
    department = StringField("Department", validators=[DataRequired(message="Department is required")])
    reason = TextAreaField("Reason", validators=[DataRequired(message="Reason is required")])
    start_date = DateField("Start Date", format='%Y-%m-%d', validators=[DataRequired(message="Start date is required")])
    end_date = DateField("End Date", format='%Y-%m-%d', validators=[DataRequired(message="End date is required")])
    submit = SubmitField("Apply")

@app.route("/", methods=["GET", "POST"])
def leave():
    form = LeaveApplicationForm()
    if form.validate_on_submit():
        # Custom date validation
        if form.end_date.data < form.start_date.data:
            form.end_date.errors.append("End date cannot be earlier than start date")
        else:
            duration = (form.end_date.data - form.start_date.data).days + 1
            flash(f"Leave application submitted for {duration} day(s).", "success")
            return redirect(url_for("leave"))

    return render_template("leave.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
