from django.shortcuts import render, redirect
from .models import Product, Category, User
from django.contrib import messages
import re

from django.contrib.auth import login, logout, authenticate


# Create your views here.



def home(request):

    products = Product.objects.all()



 

    context = {
        'age' : 12,
        'name' : 'john',
        'isLogin' : False,
        'products' : products,
    }
    return render(request, 'index.html', context)


def profile(request):
    skills = ['Python', 'HTML', 'CSS', 'JavaScript', 'Django']
    courses = [
        {'title': 'Math', 'score': 18},
        {'title': 'Physics', 'score': 15},
        {'title': 'Chemistry', 'score': 10},
        {'title': 'Biology', 'score': 19},
    ]

    context = {
        'username': 'sara',
        'age': 17,
        'is_active': True,
        'is_admin': False,
        'skills': skills,
        'courses': courses,
        'favorite_language': 'Python',
        'empty_list': [],
    }
    return render(request, 'profile.html', context)


def detail(request, pk):
    product = Product.objects.get(id=pk)
    context = {
        'product': product
    }
    return render(request, 'detail.html', context)



def products(request):

    q = request.GET.get('q') if request.GET.get('q') != None else ''
    cat = request.GET.get('cat')

    # request.POST.get('q')
 

    products = Product.objects.filter(title__icontains = q)
    if cat == 'all':
        pass

    elif cat:
        products = products.filter(category__title = cat)

    # if price_lt:
    #     products.filter(prise__lte = price_lt)

    # if price_gt:
    #     products.filter(prise__gte = price_gt)
    # if tag:
    #     products.filter(tag=tag)


    categories = Category.objects.all()
    context = {
        'products': products,
        'categories' : categories
    }
    return render(request, 'search_filter.html', context)


def register_page(request):

    password_regex = re.compile(r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#^()_\-+=])[A-Za-z\d@$!%*?&#^()_\-+=]{8,}$')

    if request.method == 'POST':
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password and not password_regex.match(password):

            messages.error(request, 'password shojma mored dare')
            messages.error(request, 'in ye errore')
            return redirect('register_url')

        elif False:
            messages.error(request, 'message text')
            return redirect('home_url')
            pass
        elif False:
            pass
        elif False:
        
            pass
        else: 
            User.objects.create(
                username = username,
                first_name = firstname,
                last_name = lastname,
                email = email,
                password = password
            )

            messages.success(request, 'user created!')
            return redirect('login_url')






    
    return render(request, 'register.html')


def login_page(request):



    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:

            login(request, user)
            messages.success(request, 'you are logged in!')
            return redirect('home_url')

        else : 
            
            messages.error(request, 'username or password is incorrect!')
            return redirect('login_url')





    return render(request, 'login.html')