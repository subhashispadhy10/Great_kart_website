from django.urls import path
from . import views
urlpatterns=[
    path('',views.stores,name='store'),
    path('category/<slug:category>/',views.stores,name='store_category'),
    path('category/<slug:category>/<slug:product>/',views.product_detail,name='product_details'),
    path('search/',views.search,name='search'),

    
]