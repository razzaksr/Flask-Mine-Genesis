from flask_wtf import FlaskForm
from wtforms import *
from wtforms.validators import *

class KYCForm(FlaskForm):
    fullName = StringField("Fullname",validators=[
        DataRequired(message="Fullname is mandate"),
        Regexp(r"^[A-Za-z ]{2,50}$",message="invalid fullname")
    ])
    email = EmailField("Email",validators=[
        DataRequired(message="Email is mandate"),
        Email(message="invalid email")
    ])
    aadhaar = StringField("Aadhaar",validators=[
        DataRequired(message="Aadhaar is mandate"),
        Regexp(r"^[0-9]{12}$",message="invalid aadhaar")
    ])
    pan = StringField("Pan",validators=[
        DataRequired(message="PAN is mandate"),
        Regexp(r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$",message="invalid pan")
    ])
    passcode = PasswordField("Passcode",validators=[
        DataRequired(message="Password is mandate"),
        Regexp(r"(?=.*[@#$!])(?=.+[0-9])[A-Za-z0-9@#$!*]{8,}$",message="invalid password")
    ])
    confirmPasscode = PasswordField('Confirm Password',validators=[
            DataRequired(message="Confirm Passcode is mandate"), 
            EqualTo('passcode', message="Passwords must match")
    ])
    accountType = RadioField('Account Type', choices=[
        ('savings', 'Savings'),
        ('current', 'Current'),
        ('fixed', 'Fixed Deposit')
    ], validators=[DataRequired(message="Account type is mandate")])
    branch = SelectField('Preferred Branch', choices=[
        ('001', 'Main Branch'),
        ('002', 'City Center'),
        ('003', 'Suburban Branch')
    ], validators=[DataRequired(message="Select branch")])
    terms = BooleanField('I agree to the bank’s terms and conditions', validators=[DataRequired(message="Terms are mandate")])
    open = SubmitField("Open Account")