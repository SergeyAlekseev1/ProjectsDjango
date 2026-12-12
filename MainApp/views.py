from django.http import HttpResponse
from django.shortcuts import render
from pprint import pprint
from MainApp.models import Item, Color
from django.core.exceptions import ObjectDoesNotExist
# Create your views here.
class views:


    @staticmethod
    def home(request):
        context = {
            "name":"Иван",
            "surname":"Петрович",
            "middle_name":"Иванович",
            "telephone":"8-923-600-01-02",
            "email":"vasya@mail.ru"
        }
        return render(request, "index.html", context=context)


    @staticmethod
    def about(request):
        author = {
            "name":"Иван",
            "surname":"Петрович",
            "middle_name":"Иванович",
            "telephone":"8-923-600-01-02",
            "email":"vasya@mail.ru"
        }
        context = {
            "author": author
        }
        return render(request, "about.html", context=context)

    @staticmethod
    def item(request, number = None):   
        try:
            item = Item.objects.get(id=number)
            colors = item.colors.all()
        except ObjectDoesNotExist:  
            return render(request, "errors.html", {"errors": [f"Item with id={number} not found"]})
        else:
            context = {"item": item, "colors": colors}
            return render(request, "item_page.html", context=context)
                
        

    @staticmethod
    def getItems(request):
        items = Item.objects.all()
        context = {"items": items}
        return render(request, "items_list.html", context=context)
