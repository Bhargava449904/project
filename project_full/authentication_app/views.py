from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from .models import authentication
import bcrypt
from django.views.decorators.csrf import csrf_exempt

# Create your views here.
def welcome(request):
    return HttpResponse("hello django")


# -------------------------------------------------------------
#              REGISTRATION
# -------------------------------------------------------------


@csrf_exempt
def register(request):
    username=request.POST.get("username")
    password=request.POST.get("password")
# ----------password hashing ----------------------
    password=password.encode("utf-8")
    salt=bcrypt.gensalt(rounds=13)
    encrypted_password=bcrypt.hashpw(password=password,salt=salt)
    encrypted_password=encrypted_password.decode("utf-8")
# --------------------------------------
    mobile=request.POST.get("mobile")
    email=request.POST.get("email")
    new=authentication.objects.create(username=username,password=encrypted_password,mobile=mobile,email=email)
    return HttpResponse("user register succesfully..")








# ---------------------------------------------------------------------------------
#                LOGIN
# ---------------------------------------------------------------------------------


@csrf_exempt
def login(request):
 try:
    username=request.POST.get("username")
    password=request.POST.get("password")

    database_data=authentication.objects.get(username=username)
    database_data_hashpassword=database_data.password
    
    issame=bcrypt.checkpw(password.encode("utf-8"),database_data_hashpassword.encode("utf-8")) 
    if issame:
        return HttpResponse("login successfull...")
    else:
        return HttpResponse("invalid credentinals")
 except:
    return HttpResponse("user not found")

