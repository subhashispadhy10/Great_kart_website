from django.db import models
from store.models import Product_model,Product_Variation
# Create your models here.
class cart_model(models.Model):
    cart_id=models.CharField(max_length=20)
    date_added=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.cart_id


class cart_item_model(models.Model):
      product=models.ForeignKey(Product_model,on_delete=models.CASCADE)
      variation=models.ManyToManyField(Product_Variation,blank=True)
      cart=models.ForeignKey(cart_model,on_delete=models.CASCADE)
      quantity=models.IntegerField()
      is_active=models.BooleanField(default=True)


      def sub_total(self):
           return self.product.price *self.quantity


      def __str__(self):
           return self.product.name

