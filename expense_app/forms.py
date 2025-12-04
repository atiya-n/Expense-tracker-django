from django import forms

from expense_app.models import Expense

class ExpenseForm(forms.ModelForm):

    class Meta:

        model = Expense

        fields = ["category","title","amount","payment_date"]    # here we didnt use the user field because user should not be able to select wich user once they are logged in. So we set which user is currently logged in in the backend and not with this.

