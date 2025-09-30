from __future__ import print_function
import datetime
import os.path
import json
from django.shortcuts import render
from home.models import *
from .models import *

# from account.models import *
from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, user_logged_in
from django.contrib.auth.decorators import login_required
import datetime, time
from datetime import date
from django.utils.dateformat import DateFormat
from django.utils.formats import get_format
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.contrib import messages
from django.core.mail import send_mail

# If modifying these scopes, delete the file token.json.
from django.contrib.auth.decorators import login_required

@login_required
def teams(request):
    if request.method == 'POST':
         emp = request.user
         leaveType = request.POST.get('leave_Type')
         title = request.POST.get('title')
         description = request.POST.get('description')
         from_date = request.POST.get('from_date')
         to_date = request.POST.get('to_date')
         print("title==",title,"==leaveType==",leaveType,"==description==",description,"==from_date==",from_date,"==to_date==",to_date)
         leaveapp = Leave.objects.create(employee=emp,leave_Type=leaveType)
         leaveapp.title = title
         leaveapp.description = description
         leaveapp.from_date = from_date
         leaveapp.to_date = to_date
         leaveapp.save()

    allLeave = Leave.objects.filter(employee=request.user).order_by('-id')

    appLeave = Leave.objects.filter(employee=request.user,approved="Approved").count()
    remaining = 18-appLeave
    d = datetime.date.today()
    if Attendance.objects.filter(employee=request.user,date=d).last():
        punching="punched"
    else:
        punching=False
    context ={
    'allLeave':allLeave,
    'punching':punching,
    'appLeave':appLeave,
    'remaining':remaining
    }
    return render(request,"teams.html",context)

# @login_required
# def leaverequest(request):
