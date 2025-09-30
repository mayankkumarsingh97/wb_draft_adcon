from django.shortcuts import render
from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, user_logged_in
from django.contrib.auth.decorators import login_required

# Create your views here.


@login_required
def dashboard(request):

    context={

    }
    return render(request,"dashboard.html",context)
