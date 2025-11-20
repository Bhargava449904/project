from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import products
from cloudinary.uploader import upload,cloudinary
# Create your views here.
def welcome(request):
    return HttpResponse("hello django")

@csrf_exempt
def allproducts(request):
    title=request.POST.get("title")
    price=request.POST.get("price")
    description=request.POST.get("description")
    category=request.POST.get("category")
    image=request.FILES.get("image")
    img_url=cloudinary.uploader.upload(image)
    new=products.objects.create(title=title,price=price,description=description,category=category,image=img_url["secure_url"])
    return HttpResponse("created...")

@csrf_exempt
def get_products(request):
    data=products.objects.all().values()
    data=list(data)
    return JsonResponse( data,safe=False)
