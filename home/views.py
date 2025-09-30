from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from user.models import *
from user.forms import *
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.shortcuts import render
from django.shortcuts import render, redirect




# Create your views here.


@login_required
def profile(request):
    # user = User.objects.get(id=id)
    #
    #
    context={


        }
    return render(request,"registration/profile.html",context)
    # return HttpResponse("Worked")

@login_required

def updateprofile(request,id):
    user = User.objects.get(id=id)
    print("fffffffffff",id)
    form = UserForm(instance=user)
    if request.method=='POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        empcode = request.POST.get('empcode')
        role = request.POST.get('role')
        short_introduction = request.POST.get('short_introduction')

        pro = user
        pro.username= username
        pro.first_name= first_name
        pro.last_name = last_name
        pro.email = email
        pro.empcode = empcode
        pro.role = role
        pro.short_introduction = short_introduction

        pro.save()
        return redirect('home:profile')

    context={
    'form':form,

    'user':user,


    }
    return render(request,"registration/updateprofile.html",context)
