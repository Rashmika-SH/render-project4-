from django.shortcuts import render

# Create your views here.

def mani(request):
    return render(request,'mani.html')

def table(request):
    return render(request,'tables.html')

def form(request):
    return render(request,'forms.html')

