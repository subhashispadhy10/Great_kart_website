from django.shortcuts import render
from store.models import Product_model
def home(request):
    products=Product_model.objects.all()
    return render(request,"home.html",locals())