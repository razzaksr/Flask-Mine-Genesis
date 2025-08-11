from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, RadioField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class FeedbackForm(FlaskForm):
    name = StringField('Name', validators=[DataRequired(message="name is required"), Length(min=2, max=50)])
    email = StringField('Email', validators=[DataRequired(message="email is required"), Email(message="Invalid email address")])
    subscribe = BooleanField('Subscribe to newsletter')
    '''
    password = PasswordField(
        'Password',
        validators=[DataRequired(), Length(min=6)]
    )
    confirm_password = PasswordField(
        'Confirm Password',
        validators=[DataRequired(), EqualTo('password', message="Passwords must match")]
    )
    '''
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
    comments = TextAreaField('Additional Comments', validators=[DataRequired(message="comments are required"),Length(max=500)])
    '''
    terms = BooleanField(
        'I agree to the Terms & Conditions',
        validators=[DataRequired(message="You must agree to continue")]
    )
    '''
    submit = SubmitField('Submit')