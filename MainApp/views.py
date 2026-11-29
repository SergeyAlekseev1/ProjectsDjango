from django.http import HttpResponse
from django.shortcuts import render
from pprint import pprint

# Create your views here.

person = {
    "name":"Иван",
    "surname":"Петрович",
    "middle_name":"Иванович",
    "telephone":"8-923-600-01-02",
    "email":"vasya@mail.ru"
    }

def home(request):
    # from pprint import pprint # pretty print - красивый(вертикальный) вывод больших списков, словарей
    print("Я начала работать!")
    print(type(request))
    # pprint(vars(request)) # __dict__ - instance dict
    print(vars(request)['environ']['SERVER_NAME']) # __dict__ - instance dict
    print(vars(request)['environ']['SERVER_PORT']) # __dict__ - instance dict

    text = """
    <h1> "Изучаем django" </h1>
    <strong> Автор</strong>: <i> Иванов И.И. </i> 
    """
    return HttpResponse(text)

def about(reguest):
    text = f"""
    <dl>
        <dt>Имя: <strong>{person['name']}</strong></dt>
        <dt>Отчество: <strong>{person['middle_name']}</strong></dt>
        <dt>Фамилия: <strong>{person['surname']}</strong></dt>
        <dt>Телефон: <strong>{person['telephone']}</strong></dt>
        <dt>email: <strong>{person['email']}</strong></dt>
    </dl>
    """
    return HttpResponse(text)