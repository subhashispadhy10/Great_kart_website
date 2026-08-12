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