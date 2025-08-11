from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, RadioField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class FeedbackForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(), Length(min=2, max=50)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    subscribe = BooleanField('Subscribe to newsletter')
    experience = RadioField('How was your experience?', choices=[
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('average', 'Average'),
        ('poor', 'Poor')
    ], validators=[DataRequired()])
    category = SelectField('Category', choices=[
        ('bug', 'Bug Report'),
        ('feature', 'Feature Request'),
        ('other', 'Other')
    ], validators=[DataRequired()])
    comments = TextAreaField('Additional Comments', validators=[Length(max=500)])
    submit = SubmitField('Submit')