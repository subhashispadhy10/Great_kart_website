from django.shortcuts import render
from django.http import HttpResponse
from store.models import Product_model
from category.models import Category_model
# Create your views here.
def stores(request,category=None):
    products=None
    categories=None
    if category!=None:
        try:
          categories=Category_model.objects.get(slug=category)
          products=Product_model.objects.filter(category=categories,is_avillable=True)
          pc=products.count()
        except:
            return HttpResponse("The product is not found")
    else:
        products=Product_model.objects.all()
        pc=products.count()
    return render(request,"store/store.html",locals())

def product_detail(request,category=None,product=None):
    sp=Product_model.objects.get(category__slug=category,slug=product)

    return render(request,"store/product_detail.html",locals())

