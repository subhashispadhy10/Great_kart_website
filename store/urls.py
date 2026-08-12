from django.urls import path
from . import views
urlpatterns=[
    path('',views.stores,name='store'),
    path('<slug:category>/',views.stores,name='store_category'),
    path('<slug:category>/<slug:product>/',views.product_detail,name='product_details'),

    
]