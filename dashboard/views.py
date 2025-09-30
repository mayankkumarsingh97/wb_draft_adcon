from django.shortcuts import render
from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, user_logged_in
from django.contrib.auth.decorators import login_required
from job.models import Jobs
from accounts.models import Account
from quotation.models import Quotation
from opportunity.models import Opportunity
from workorder.models import workingorder
from uuc.models import UUCMaster

# Create your views here.


# @login_required
# def dashboard(request):
#   job= Jobs.objects.all().count()
#   account =Account.objects.all().count()
#   jobupcoming = Quotation.objects.filter(is_approved=False).count()
#   openjob = Opportunity.objects.filter(is_active=True).count()
#   context={
#    'job':job,
#    'account':account,
#    'jobupcoming':jobupcoming,
#    'openjob':openjob
#
#
#     }
#  return render(request,"dashboard.html",context)





@login_required
def dashboard(request):
    job= Jobs.objects.all().count()
    account =Account.objects.all().count()
    jobupcoming = Quotation.objects.filter(is_approved=False).count()
    openjob = Opportunity.objects.filter(is_active=True).count()
    quotation = Quotation.objects.all().order_by('-id')
    quoatForApproval = Quotation.objects.filter(is_active=True, ready_for_approval=True, is_rejected=False, is_approved=False)
    working = workingorder.objects.all().order_by('-id')
    context={
    'job':job,
    'account':account,
    'jobupcoming':jobupcoming,
    'openjob':openjob,
    'quotation':quotation,
    'quoatForApproval': quoatForApproval,
     'working':working
    }
    return render(request,"dashboard.html",context)

@login_required
def ownerdashboard(request):
    # job = Jobs.objects.filter(is_approved=True).count()
    job = Jobs.objects.all().count()
    quo = Quotation.objects.filter(is_approved=True).count()
    quotation = Quotation.objects.filter(is_approved=False,is_rejected=False).order_by('-id')
    # quotationapp = Quotation.objects.filter(is_approved=True,is_rejected=False,is_approved_by_customer=False,is_rejected_by_customer=False)
    quoatForApproval = Quotation.objects.filter(is_active=True, ready_for_approval=True, is_rejected=False, is_approved=False)




    context={
    'job':job,
    'quo':quo,
    'quotation':quotation,
    # 'quotationapp':quotationapp,
    'quoatForApproval':quoatForApproval

    }
    return render(request,"ownerdashboard.html",context)



def UUCDashBoard(request):
    uuc = UUCMaster.objects.all()
    context = {
        'uuc': uuc,
    }
    return render(request, "uucdashboard.html", context)


def uucDetails(request, id):


    return render(request, "uucdetails.html")