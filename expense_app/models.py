from django.db import models

from user_app.models import User

# Create your models here.

# expense_app (model table fields needed)
# ---------------------------------
# 1. category field (such s food,rent,vehicle,shopping)
# 2. user field  (which user added the various categories and data)  (it uses foreign key to User table i.e., one to many relationship)
# title, date, price, note
 
class Expense(models.Model):

    category_choices = [('Food','Food'),
                        ('Travel','Travel'),
                        ('Shopping','Shopping'),
                        ('Rent','Rent'),
                        ('Other','Other')]
    

    category = models.CharField(max_length=50, choices=category_choices)

    user = models.ForeignKey(User,on_delete=models.CASCADE)

    title = models.CharField(max_length=100)

    amount = models.DecimalField(max_digits=10,decimal_places=2)

    payment_date = models.DateField()

    created_date = models.DateTimeField(auto_now_add=True)