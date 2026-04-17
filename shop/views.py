from multiprocessing import context

from django.shortcuts import render


def home_page(request):
    contex= {}
    return render(request, 'index.html', contex)

def shop_page(request):
    return render(request, 'detail.html')

