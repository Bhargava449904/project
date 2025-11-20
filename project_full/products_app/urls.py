from django.urls import path
from . import views
urlpatterns=[
    path("welcome/",view=views.welcome),
    path("product/",view=views.allproducts),
    path("products_get/",view=views.get_products)
]