from django.contrib import admin

# Register your models here.
from . models import *

@admin.register(Category_model)
class category_Admin(admin.ModelAdmin):
    list_display=['id','category','cat_image']
    prepopulated_fields={'slug':('category',)}
    

