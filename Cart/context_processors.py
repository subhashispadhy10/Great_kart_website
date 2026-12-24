from . models import cart_model,cart_item_model
from . views import _cart_id

def cart_count(request):
    count_cart=0
    if 'admin' in request.path:
        return {}
    else:
        try:
            cart=cart_model.objects.filter(cart_id=_cart_id(request))
            cart_item=cart_item_model.objects.all().filter(cart=cart[:1])
            for i in cart_item:
                count_cart+=i.quantity
        except cart_model.DoesNotExist:
            count=0
    return dict(cart_count=count_cart)
