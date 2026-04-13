from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
from .models import Dish

def menu_view(request):
    # Fetch all dishes from the "Pantry"
    all_dishes = Dish.objects.all()

    # Handing the data to the "Plating Station"
    return render(request, 'menu.html', {'menu_items': all_dishes})

def home(request):
    bistro = "<h1>My Cool Bistro</h1>"
    return HttpResponse(bistro)
