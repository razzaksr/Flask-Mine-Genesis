from flask import Flask, render_template, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, EmailField, SelectField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo
from forms import FeedbackForm

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # For CSRF

@app.route('/', methods=['GET', 'POST'])
def feedback():
    form = FeedbackForm()
    if form.validate_on_submit():
        # Process user input
        name = form.name.data
        email = form.email.data
        subscribe = form.subscribe.data
        experience = form.experience.data
        category = form.category.data
        comments = form.comments.data

        # Simulate saving or processing
        flash(f'Thank you {name} for your feedback!', 'success')
        return redirect(url_for('feedback'))

    # If form not valid or GET request
    return render_template('feedback.html', form=form)

if __name__ == '__main__':
    app.run(debug=True)
