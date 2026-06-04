from flask_wtf import FlaskForm
from wtforms import StringField,PasswordField,SubmitField,ValidationError
from wtforms.validators import DataRequired,Length,Email,EqualTo
from market.models import User

class Register_form(FlaskForm):

    def validate_username(self,username_to_check):
        user=User.query.filter_by(username=username_to_check.data).first()
        if user:
            raise ValidationError('Alreay Exits Username')
    def validate_email_address(self,email_to_check):
        email=User.query.filter_by(email_address=email_to_check.data).first()
        if email:
            raise ValidationError('Alreay Exits Email')     
    username=StringField(label='User Name',validators=[DataRequired(),Length(max=10)])
    email_address=StringField(label='Email',validators=[DataRequired(),Email()])
    password1=PasswordField(label='Password',validators=[DataRequired(),Length(min=8)])
    password2=PasswordField(label='Confirm Password',validators=[DataRequired(),EqualTo('password1',message='Password Must be Match')])
    submit=SubmitField(label='Create Account')

class Login_form(FlaskForm):
    email_address=StringField(label='Email',validators=[DataRequired(),Email()])
    password=PasswordField(label='Password',validators=[DataRequired(),Length(min=8)])
    submit=SubmitField(label='Sign In')
