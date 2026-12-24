from django.contrib import admin

# Register your models here.
from . models import *

@admin.register(Product_model)
class Product_admin(admin.ModelAdmin):
    list_display=['id','name','price','category','stock','is_avillable']
    prepopulated_fields={'slug':('name',)}


@admin.register(Product_Variation)
class product_variation_admin(admin.ModelAdmin):
    list_display=['id','product_name','variation_category','variation_value','is_active']
 