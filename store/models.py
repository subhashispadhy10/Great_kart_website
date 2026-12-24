from django.db import models

# Create your models here.
from category.models import Category_model


class Product_model(models.Model):
    name=models.CharField(max_length=100)
    slug=models.SlugField(max_length=100,unique=True)
    description=models.TextField(blank=True)
    price=models.IntegerField()
    images=models.ImageField(upload_to='product_image/')
    stock=models.IntegerField()
    is_avillable=models.BooleanField(default=True)
    category=models.ForeignKey(Category_model,on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class variation_Manage(models.Manager):
    def colors(self):
        return super(variation_Manage,self).filter(variation_category='color',is_active=True)
    def sizes(self):
        return super(variation_Manage,self).filter(variation_category='size',is_active=True)

    
variation_choices=(
    ('size','Size'),
    ('color','Color')
)
class Product_Variation(models.Model):
     product_name=models.ForeignKey(Product_model,on_delete=models.CASCADE)
     variation_category=models.CharField(max_length=100,choices=variation_choices)
     variation_value=models.CharField(max_length=100)
     is_active=models.BooleanField(default=False)
     objects=variation_Manage()

     def __str__(self):
         return self.variation_category +" "+ self.variation_value