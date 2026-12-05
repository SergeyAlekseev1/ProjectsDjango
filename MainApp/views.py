from django.http import HttpResponse
from django.shortcuts import render
from pprint import pprint

# Create your views here.
class views:

    items = [
        {"id" : 1, "name": "Кроссовки abibas", "quantity": 5},
        {"id" : 2, "name": "Куртка кожанная", "quantity": 2},
        {"id" : 5, "name": "Coca-Cola 1 литр", "quantity": 12},
        {"id" : 7, "name": "Картофель фри", "quantity": 0},
        {"id" : 8, "name": "Кепка", "quantity": 124},
    ]

    @staticmethod
    def home(request):
        # # from pprint import pprint # pretty print - красивый(вертикальный) вывод больших списков, словарей
        # print("Я начала работать!")
        # print(type(request))
        # # pprint(vars(request)) # __dict__ - instance dict
        # print(vars(request)['environ']['SERVER_NAME']) # __dict__ - instance dict
        # print(vars(request)['environ']['SERVER_PORT']) # __dict__ - instance dict

        # text = """
        # <h1> "Изучаем django" </h1>
        # <strong> Автор</strong>: <i> Иванов И.И. </i> 
        # """
        # return HttpResponse(text)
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
        for item in views.items:
            if(number == item['id']):
                context = {"item": item}
                return render(request, "item_page.html", context=context)
        return render(request, "errors.html", {"errors": [f"Item with id={number} not found"]})

    @staticmethod
    def getItems(request):
        context = {"items": views.items}
        return render(request, "items_list.html", context=context)
