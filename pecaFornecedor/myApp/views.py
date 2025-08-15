from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, mundo do Django!")
