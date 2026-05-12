from django.shortcuts import render
from.models import Food 


def home_view(request):
    foods = Food.objects.all()
    context = {"foods":  foods,  "welcome_msg":  "Welcome to our Food Shop!"}
    return render(request,  "food.html",  context)


