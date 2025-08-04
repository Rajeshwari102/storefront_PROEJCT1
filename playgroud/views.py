from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def hello_world(request):
    #return HttpResponse("hello world we are launching the first project of storefront one ")
    return render(request ,'hello.html',{'name':'Nandhini'})