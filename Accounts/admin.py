from django.contrib import admin

# Register your models here.

from . models import *
from django.contrib.auth.admin import UserAdmin

@admin.register(Account_model)
class account_admin(UserAdmin):
    list_display=['id','email','username','is_active']
    filter_horizontal=()
    list_filter=()
    fieldsets=()


