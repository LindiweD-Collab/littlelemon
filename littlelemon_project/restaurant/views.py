from django.shortcuts import render
from .models import Menu

def home(request):
    return render(request, 'index.html')

def menu(request):

    menu_items = Menu.objects.all().order_by('name')
    return render(request, 'menu.html', {'menu': menu_items})

def display_menu_item(request, pk):
    if pk:
        menu_item = Menu.objects.get(pk=pk)
    else:
        menu_item = ""
    return render(request, 'menu_item.html', {"menu_item": menu_item})
