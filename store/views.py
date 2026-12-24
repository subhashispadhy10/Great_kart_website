from django.shortcuts import render
from django.http import HttpResponse
from store.models import Product_model
from category.models import Category_model
from Cart.models import cart_item_model,cart_model
from Cart.views import _cart_id
from django.core.paginator import EmptyPage,Paginator,PageNotAnInteger
from django.db.models import Q
# Create your views here.
def stores(request,category=None):
    products=None
    categories=None
    if category!=None:
        try:
          categories=Category_model.objects.get(slug=category)
          products=Product_model.objects.filter(category=categories,is_avillable=True)
          paginator=Paginator(products,6)
          page=request.GET.get('page')
          page_products=paginator.get_page(page)
          pc=products.count()
        except:
            return HttpResponse("The product is not found")
    else:
        products=Product_model.objects.all()
        paginator=Paginator(products,6)
        page=request.GET.get('page')
        page_products=paginator.get_page(page)
        pc=products.count()
    context={
        'products':page_products,
        'pc':pc,

    }
    return render(request,"store/store.html",context)

def product_detail(request,category=None,product=None):
    try: 
        sp=Product_model.objects.get(category__slug=category,slug=product)
        cart_item=cart_item_model.objects.filter(cart__cart_id=_cart_id(request),product=sp).exists()
        
    except Exception as e:
        return Exception

    return render(request,"store/product_detail.html",locals())

def search(request):
     if request.GET.get('keyword'):
         keyword=request.GET.get('keyword')
         if keyword:
             search_product=Product_model.objects.filter(Q(description__icontains=keyword)and Q(slug__icontains=keyword)and Q(name__icontains=keyword))
             pc=search_product.count()

     context={
         'products':search_product,
          'pc':pc
    }

     return render(request,"store/store.html",context)


