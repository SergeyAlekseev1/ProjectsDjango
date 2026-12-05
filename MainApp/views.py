from django.http import HttpResponse
from django.shortcuts import render
from pprint import pprint

# Create your views here.
class views:

    # Ссылка на список товаров 
    url = "/items"
    link = f'<a href="{url}"> Назад к списку товаров </a>'

    person = {
        "name":"Иван",
        "surname":"Петрович",
        "middle_name":"Иванович",
        "telephone":"8-923-600-01-02",
        "email":"vasya@mail.ru"
        }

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
        text = f"""
        <dl>
            <dt>Имя: <strong>{views.person['name']}</strong></dt>
            <dt>Отчество: <strong>{views.person['middle_name']}</strong></dt>
            <dt>Фамилия: <strong>{views.person['surname']}</strong></dt>
            <dt>Телефон: <strong>{views.person['telephone']}</strong></dt>
            <dt>email: <strong>{views.person['email']}</strong></dt>
        </dl>
        """
        return HttpResponse(text)

    @staticmethod
    def item(request, number = None):
        for item in views.items:
            if(number == item['id']):
                return HttpResponse(views.toText(item) + views.link)
        text = f"""<h1> "Товар с id={number} не найден!!!"</h1>"""
        return HttpResponse(text + views.link)

    @staticmethod
    def getItems(request):
        text = "<ol>"
        for item in views.items:
            text += f"<li>{item['name']}</li>" + views.getItemLink(item["id"])
        text += "</ol>"    
        return HttpResponse(text)

    @staticmethod
    def toText(item:dict) -> str:
        text = f"""
                <dl>
                    <dt>id: <strong>{item['id']}</strong></dt>
                    <dt>name: <strong>{item['name']}</strong></dt>
                    <dt>quantity: <strong>{item['quantity']}</strong></dt>
                </dl>
                """
        return text

    # Ссылка на товаров
    @staticmethod
    def getItemLink(item_id: int) -> str:
        return f'<a href="/item/{item_id}"> ссылка на товар </a>'