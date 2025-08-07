from django.shortcuts import render
from .models import *

def main(request):
    manu1 = menu.objects.all()
    return render(request, 'main.html', {'context': manu1})
