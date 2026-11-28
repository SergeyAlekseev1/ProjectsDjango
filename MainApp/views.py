from django.http import HttpResponse, HttpRequest
from django.shortcuts import render

# Create your views here.
def home(request: HttpRequest):
    from pprint import pprint
    print(type(request))
    print(vars(request)) # __dict__ - instace 
    

    text = """
    <h1>  "Изучаем django" <h1>
    <strong> Автор </strong>: <i> Ivan I. I. </i>
    """
    return HttpResponse(text)