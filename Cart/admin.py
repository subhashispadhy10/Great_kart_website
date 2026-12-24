from django.contrib import admin

# Register your models here.
from . models import *

@admin.register(cart_model)
class cart_admin(admin.ModelAdmin):
    list_display=['cart_id','date_added']

@admin.register(cart_item_model)
class cart_item_admin(admin.ModelAdmin):
    list_display=['id','product','cart','quantity','is_active']