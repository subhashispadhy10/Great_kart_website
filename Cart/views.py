from django.shortcuts import render,redirect
# Create your views here.
from django.http import HttpResponse
from store.models import Product_model,Product_Variation
from . models import cart_model,cart_item_model
from category.models import Category_model

def _cart_id(request):
    cart=request.session.session_key
    if not cart:
        cart=request.session.create()
    return cart


def add_cart(request,product_id):
    product=Product_model.objects.get(id=product_id)
    prod_variant_list=[]

    if request.method=='POST':
        for i in request.POST:
            key=i
            value=request.POST.get(i)

            try:
                variation=Product_Variation.objects.get(
                    product_name=product,
                    variation_category__iexact=key,
                    variation_value__iexact=value
                )
                prod_variant_list.append(variation)

            except:
                pass

    try:
        cart=cart_model.objects.get(cart_id=_cart_id(request))

    except cart_model.DoesNotExist:
        cart=cart_model.objects.create(cart_id=_cart_id(request))

    cart.save()

    is_cart_exist=cart_item_model.objects.filter(
        product=product,cart=cart
    ).exists()

    if is_cart_exist:

        cart_item=cart_item_model.objects.filter(
            product=product,cart=cart
        )

        for i in cart_item:

            existing_variation=i.variation.all()

            if set(prod_variant_list)==set(existing_variation):

                i.quantity+=1
                i.save()
                break

        else:

            cart_item=cart_item_model.objects.create(
                product=product,cart=cart,quantity=1
            )

            for i in prod_variant_list:
                cart_item.variation.add(i)

            cart_item.save()

    else:

        cart_item=cart_item_model.objects.create(
            product=product,cart=cart,quantity=1
        )

        for i in prod_variant_list:
            cart_item.variation.add(i)

        cart_item.save()

    return redirect('cart')

 
 


def cart(request,total=0,quantity=0,cart_item=None):
    try:
        grand_total=0
        tax=40
        cart_id=cart_model.objects.get(cart_id=_cart_id(request))
        cart_item=cart_item_model.objects.filter(cart=cart_id,is_active=True)
        
        for c in cart_item:
            total+=c.quantity*c.product.price
        grand_total=total+tax
    
    except Exception:
        pass
    context={
        'cart_item':cart_item,
        'total':total,
        'tax':tax,
        'grand_total':grand_total

    }

    return render(request,"store/cart.html",context)
def cart_minus(request,product_id,cart_item_id):
    cart_id=cart_model.objects.get(cart_id=_cart_id(request))
    product=Product_model.objects.get(id=product_id)
    cart_item=cart_item_model.objects.get(product=product,cart=cart_id,id=cart_item_id)
    if cart_item.quantity > 1:
        cart_item.quantity-=1
        cart_item.save()
    return redirect('cart')

def remove_cart(request,product_id,cart_item_id):
    cart_id=cart_model.objects.get(cart_id=_cart_id(request))
    product=Product_model.objects.get(id=product_id)
    cart_item=cart_item_model.objects.get(cart=cart_id,product=product,id=cart_item_id)
    cart_item.delete()
    return redirect('cart')
    