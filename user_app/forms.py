
from django import forms

from user_app.models import User

class UserregistrationForm(forms.ModelForm):

    class Meta:

        model = User

        fields = ['username','first_name','last_name','password','email']

# class UserRegisterForm(forms.Form):

#     username = forms.CharField(max_length=30)

#     first_name = forms.CharField(max_length=30)

#     last_name = forms.CharField(max_length=30)

#     email = forms.EmailField()

#     password = forms.CharField(max_length=50)

# but the above has already been written in user so theres no need to write like above thus we use model class 



