from django.shortcuts import render,redirect

# Create your views here

from django.views.generic import View,UpdateView

from expense_app.forms import ExpenseForm

from expense_app.models import Expense

from django.shortcuts import get_object_or_404

from django.urls import reverse_lazy

from django.db.models import Q


class Add_expense_View(View):

    def get(self,request):

        form  = ExpenseForm

        return render (request,"add_expense.html",{"form":form})
    
    def post(self,request):

        print(request.POST)

        form = ExpenseForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            expense = form.save(commit=False)

            expense.user = request.user

            expense.save()

        return render (request,"add_expense.html",{"form":form})



# expense list
# only get method needed

class ExpenseListView(View):

    def get(self,request):

        expenses = Expense.objects.filter(user = request.user)

        return render(request,"expense_list.html",{"expenses":expenses})
    


# update view 
# get and post method needed

# class ExpenseUpdateView(View):

#     def get(self,request,**kwargs):

#         id = kwargs.get("pk")

#         expense = Expense.objects.get(user = request.user, id = id)

#         form = ExpenseForm(instance=expense)

#         return render(request,"expense_update.html",{"form":form})

#     def post(self,request,**kwargs):

#         ....

#         ....

# instead of the above code you can write the update code using updateview class which is inbuilt

class Expense_UpdateView(UpdateView):

    model = Expense

    form_class = ExpenseForm

    template_name = "expense_update.html"

    success_url = reverse_lazy("home")

    def get_queryset(self):

        return Expense.objects.filter(user = self.request.user)



class ExpenseDeleteView(View):

    def get(self,request,**kwargs):

        id = kwargs.get("pk")

        expense = get_object_or_404(Expense, id = id, user = request.user)

        expense.delete()

        return redirect("home")



# search bar

class ExpenseSearchView(View):

    template_name = "expense_search.html"

    def get(self,request):

        query = request.GET.get("q")   #food

        # filtering all expenses of the logged in user
        expenses = Expense.objects.filter(user = request.user)

        # filtering using the given query from the filtered expenses above 

        if query:

            expenses = expenses.filter(Q(title__icontains = query) | Q(category__icontains = query))

            return render(request,self.template_name,{"expenses":expenses})    # self.template_name => cause we assigned the template name to  variable first so thats how we call that

