from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Hello World from Olga and PythonAnywhere!</h1>")