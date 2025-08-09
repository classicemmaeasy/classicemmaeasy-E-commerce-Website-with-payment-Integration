from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import Product, Category, Customer, Order
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .forms import SignUpForm
from django import forms

# Create your views here.


def category(request, foo):
   foo = foo.replace('-', ' ')
   
   try:
       # Fetch the category based on the name provided in the URL
       category = Category.objects.get(name=foo)
       products = Product.objects.filter(category=category)
       return render(request, 'category.html', {'products': products, 'category': category})
   
   except Category.DoesNotExist:
       messages.success(request, 'that category does not exist.')
       return redirect('/') 

def product(request, pk):
   product = Product.objects.get(id=pk)

   return render(request, 'product.html', {'product': product})


def home(request):
    prod = Product.objects.all()
    return render(request, 'home.html', {'products': prod})


def about(request):
    return render(request, 'about.html',{})


def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'You have logged in successfully.')
            return redirect('/')
        else:   
          messages.success(request, 'You have inputed the wrong or null details. Pls try again ')
          return redirect('/login')
    else: 
     return render(request, 'login.html',{})


def logout_user(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('/login')



def register_user(request):
   
   form = SignUpForm()
   if request.method == 'POST':
      form  = SignUpForm(request.POST)
      if form.is_valid():
         form.save()
         username = form.cleaned_data['username']
         password = form.cleaned_data['password1']

         #login the user after registration
         user = authenticate(username=username, password=password)
         login(request, user)
         messages.success(request, 'You have been Registered successfully.')
         return redirect('/')
      else:
         messages.success(request, 'you have a problem registering. Please try again.')
         return redirect('/register')
   else:

    return render(request, 'register.html', {'form': form})




# def register_user(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         email = request.POST['email']
#         password = request.POST['password']
#         confirm_password = request.POST['confirm_password']

#         if password == confirm_password:
#             if Customer.objects.filter(email=email).exists():
#                 messages.error(request, 'Email already exists. Please use another email.')
#                 return redirect('/register')
#             else:
#                 customer = Customer(
#                     username=username,
#                     email=email,
#                     password=password
#                 )
#                 customer.save()
#                 messages.success(request, 'You have registered successfully.')
#                 return redirect('/login')
#         else:
#             messages.error(request, 'Passwords do not match. Please try again.')
#             return redirect('/register')   
#     else:
#         return redirect('/')