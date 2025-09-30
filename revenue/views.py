from django.shortcuts import render
from django.contrib.auth import authenticate, user_logged_in
from django.contrib.auth.decorators import login_required
from job.models import *
from invoices.models import *
from workorder.models import *


monthN = timezone.now().month
yearN = timezone.now().year
todayN = timezone.now().day
dayN = timezone.now().day
# Create your views here.
# @login_required
# def revenue_dashboard(request):
#     # running = JobItems.objects.filter(is_started=True).count()
#     jobcomplete = JobItems.objects.filter(is_completed=True).count()
#     totalI=0
#     totalY=0
#     totalW=0
#     totalLW=0
#     totalM=0
#     totalLM=0
#     totalYY=0
#     totalLY=0
#
#     Rev = []
#     thisdict =	{}
#     thisdict1 =	{}
#     revenueT = Invoice.objects.filter(created_on__day=todayN)
#     revenueY = Invoice.objects.filter(created_on__day=(todayN-1))
#
#     userN = User.objects.get(id=2)
#     for itemd in User.objects.all():
#         crmN = Account.objects.filter(assigned_to=itemd)
#         jobArr = 0
#         for item in crmN:
#             weNeed = item.Jobs_client.filter(status='Success')
#
#             for items in weNeed:
#                 jobArr += items.invoice.get_total()
#         weNeedR = itemd.first_name + ' ' + itemd.last_name
#         thisdict[weNeedR]=jobArr
#
#     userNN = User.objects.get(id=2)
#     for itemd in User.objects.all():
#          jobArr = 0
#
#          weNeed = item.Jobs_client.filter(status='Success')
#
#          for items in weNeed:
#                 jobArr += items.invoice.get_total()
#          weNeedR = itemd.first_name + ' ' + itemd.last_name
#
#          thisdict1[weNeedR]=jobArr
#
#
#
#
#
#     for item in revenueT:
#         totalI+= item.get_total()
#
#     for item in revenueY:
#         totalY+= item.get_total()
#     revenueW = Invoice.objects.filter(created_on__day=todayN+7)
#     revenueLW = Invoice.objects.filter(created_on__day=(todayN-14))
#     for item in revenueT:
#        totalW+= item.get_total()
#     for item in revenueT:
#              totalLW+= item.get_total()
#
#
#     revenueM = Invoice.objects.filter(created_on__day=monthN)
#     revenueLM = Invoice.objects.filter(created_on__day=monthN-1)
#     for item in revenueT:
#          totalM+= item.get_total()
#     for item in revenueT:
#         totalLM+= item.get_total()
#     revenueY = Invoice.objects.filter(created_on__day=yearN)
#     revenueLY = Invoice.objects.filter(created_on__day=yearN-1)
#     for item in revenueT:
#          totalYY+= item.get_total()
#     for item in revenueT:
#            totalLY+= item.get_total()
#     jobbacklog = Jobs.objects.filter(srf__isnull=True,created_on__month=monthN).order_by("-id")[:5]
#     jobbacklogC = jobbacklog.count()
#     passingJob = Jobs.objects.filter(srf__isnull=False, certificate__isnull=True, invoice__isnull=True,created_on__month=monthN).order_by("-id")[:5]
#     siteJ = workingorder.objects.filter(location='On Site').count()
#     acc = Account.objects.all()
#     allJobs = Jobs.objects.all()
#     # print(siteJ)
#
#
#
#     context={
#      # 'running':running,
#      'jobcomplete':jobcomplete,
#      'siteJ':siteJ,
#      'jobbacklog': jobbacklog,
#      'passingJob': passingJob,
#      'allJobs': allJobs,
#      # 'revenueT': revenueT,
#      'totalY': totalY,
#      'totalI':totalI,
#      'totalW': totalW,
#      'totalLW':totalLW,
#      'totalM': totalM,
#      'totalLM':totalLM,
#      'totalYY': totalYY,
#      'totalLY':totalLY,
#      'acc':acc,
#      'thisdict': thisdict,
#      'thisdict1':thisdict1
#
#     }
#     return render(request,"revenue_dashboard.html",context)

@login_required
def revenuedashboard(request):
    # running = JobItems.objects.filter(is_started=True).count()
    jobcomplete = JobItems.objects.filter(is_completed=True).count()
    revenueT = Invoice.objects.filter(created_on__day=todayN).values('created_on').count()
    jobbacklog = Jobs.objects.filter(srf__isnull=True,created_on__month=monthN).order_by("-id")[:5]
    jobbacklogC = jobbacklog.count()

    passingJob = Jobs.objects.filter(srf__isnull=False,created_on__month=monthN).order_by("-id")[:5]
    siteJ = workingorder.objects.filter(location='On Site').count()
    allJobs = Jobs.objects.all()
    # print(siteJ)



    context={
     # 'running':running,
     'jobcomplete':jobcomplete,
     'siteJ':siteJ,
     'jobbacklog': jobbacklog,
     'passingJob': passingJob,
     'allJobs': allJobs,
     'revenueT': revenueT

    }
    return render(request,"revenuedashboard.html",context)