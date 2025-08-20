from django.shortcuts import render
def home(request):
    return render(request,'app_django/home.html')
    
    def contacto (request):
        return render (request,'contacto.html')

def  acerca_de (request):
    return render(request,'acerca_de.html')
