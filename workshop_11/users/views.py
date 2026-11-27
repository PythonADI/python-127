from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login, authenticate

# Authentication - checks who are you?
# Authorization  - checks do you have access to certain action / object

def login_view(request):
    # იღებს GET request-ს რომ user-ს მისცეს ფორმა 
    if request.POST:
        # თუ მომხმარებელმა ჩაწერა დეტალები ამოვიღოთ ეს მონაცემები ფორმიდან
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        print(username, password)
        # რაც ჩაწერა სწორია?
        user = authenticate(username=username, password=password)
        if user is not None:
            print(user)
            # მიაბას მომხმარებელი და client-ის სესიას
            login(request, user)
            # გადაამისამართოს შემოსული მომხმარებელი ჰოუმ ფეიჯზე
            return redirect('home')
    # დაუბრუნოს ცარიელი ფორმა
    return render(request, "login.html")

def logout_view(request):
    return render(request, "logout.html")