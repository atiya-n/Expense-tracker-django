from django.shortcuts import render,redirect

# Create your views here.

from django.views.generic import View

from user_app.forms import UserregistrationForm

from user_app.models import User

from django.contrib.auth import authenticate, login, logout    # these 3 are func of django that perform vrious functions acc to their name

from expense_app.models import Expense


# register view

class RegisterView(View):

    def get(self,request):

        form = UserregistrationForm()

        return render (request,"signup.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        username = request.POST.get('username')

        first_name = request.POST.get('first_name')

        last_name = request.POST.get('last_name')

        password = request.POST.get('password')

        email = request.POST.get('email')

        # now to enter this details we fetched using get into the database we use create as below
        # and we used create_user cause we use the create on user table thats why

        User.objects.create_user(username = username,
                                 first_name = first_name,
                                 last_name = last_name,
                                 password = password,
                                 email = email)
        
        form = UserregistrationForm()

        return redirect ("login")     # it gets redirected to login which is the name for the signin page url


# login view

class LoginView(View):

    def get(self,request):

        return render(request,"signin.html")
    
    def post(self,request):

        username = request.POST.get('username')

        password = request.POST.get('password')

        # authenticating user data we use authenticate()

        user = authenticate(request,username = username, password = password)

        if user:

            login(request,user)

            return redirect("home")
        
        return render(request,"signin.html")


# logout view 

class LogoutView(View):

    def get(self,request):

        logout(request)

        return redirect("home")
    


# home page view

class BaseView(View):

    def get(self,request):

        if request.user.is_authenticated:

            expenses = Expense.objects.filter(user = request.user) # collection of objects (object1, object2, object3)

            total_expense = 0

            for i in expenses:

                total_expense += i.amount

            return render(request,"home.html",{"expenses":expenses,"total_expense":total_expense})
        
        return render(request,"home.html")