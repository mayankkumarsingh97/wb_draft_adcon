from django.shortcuts import render

from django.contrib.auth.decorators import login_required
from accounts.forms import *
from common.forms import *
import datetime, time

from datetime import date
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.shortcuts import render
from django.shortcuts import render, redirect
# import os.path
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse
from django.contrib.auth.decorators import login_required
import json
import datetime, time
from datetime import date
from django.utils.dateformat import DateFormat
from django.db.models import F
from django.db.models import Q
from django.utils import timezone
from datetime import datetime
from django.db.models import Count

# Create your views here.
from datetime import date
from user.models import User
from job.models import Jobs
from .models import Account
from common.utils import INDCHOICES

monthN = timezone.now().month
yearN = timezone.now().year
todayN = timezone.now().day
dayN = timezone.now().day
getsuga = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec']



@login_required
def accountdashboard(request):
    allocated = Jobs.objects.all()

    accounts = Account.objects.all().order_by('-id')

    account = Account.objects.filter(is_active=True).count()
    print(account)
    accountTM = Account.objects.filter(created_on__month=monthN).count()
    job = Jobs.objects.filter(created_on__month=monthN).values('client').distinct()
    csT = Jobs.objects.filter(created_on__day=todayN).values('client').distinct()
    jobC = job.count()
    jobN = Jobs.objects.all().order_by('id')[:1]
    csTC = csT.count()
    clientArr = []
    topfc = Jobs.objects.values('client__company_name').annotate(client_count=Count('client')).order_by('-client_count')[:5]
    Dict = {1: 'Geeks', 2: 'For', 3: 'Geeks'}
    for item in topfc:
          # print(item.client)
          for key in item:
             print(key)
             print(value)
    for item in topfc:
        clientArr.append(item)
        # weNeed1=item.Jobs_client.all().count()

    clientArr = sorted(clientArr, key=lambda k: k['client_count'])



    thisdict={}
    # userN = User.objects.get(id=1)
    for itemd in User.objects.all():
        crmN = Account.objects.filter(assigned_to=itemd)
        jobArr = 0
    for item in crmN:
        weNeed = item.Jobs_client.filter(status='Success')

        for items in weNeed:
            jobArr += items.invoice.get_total()
    weNeedR = itemd.first_name + ' ' + itemd.last_name

    thisdict[weNeedR]=jobArr
    thisdict= sorted(thisdict.items(), reverse=True, key=lambda x:x[1])

    context={
    'allocated':allocated,
    'account':account,
    'jobC': jobC,
    'jobN': jobN,
    'accountTM': accountTM,
    'csTC': csTC,
    'thisdict':thisdict,
    'topfc':topfc,
    'clientArr':clientArr,
     'accounts':accounts
    }
    return render(request,"accountdashboard.html",context)




@login_required
def addaccount(request):
    form = AccountForm()
    form1 = AddressForm()
    # leadstatus = LEAD_STATUS
    # status= ACCOUNT_STATUS_CHOICE
    if request.method == 'POST':
        company_name= request.POST.get('company_name')
        email = request.POST.get('email')
        print(email)
        phone = request.POST.get('phone')
        industry = request.POST.get('industry')
        department = request.POST.get('department')
        address_line = request.POST.get('billing_address_line')
        shipping_address = request.POST.get('shipping_address')
        street = request.POST.get('billing_street')
        print(street)
        city = request.POST.get('billing_city')
        state = request.POST.get('billing_state')
        postcode = request.POST.get('billing_postcode')
        country = request.POST.get('billing_country')
        website = request.POST.get('website')
        description = request.POST.get('description')
        active = request.POST.get('is_active')
        company_logo = request.POST.get('company_logo')
        tags = request.POST.getlist('tags')
        status = request.POST.get('status')
        lead = request.POST.get('lead')
        contact_name = request.POST.get('contact_name')
        contacts = request.POST.getlist('contacts')
        assigned_to = request.POST.getlist('assigned_to')
        teams = request.POST.getlist('teams')

        clients = Account.objects.create(company_name=company_name,email=email,phone=phone,industry=industry,department=department)
        clients.billing_address_line = address_line
        # clients.shipping_address = shipping_address
        clients.billing_street=street
        clients.billing_city=city
        clients.billing_state = state
        clients.billing_postcode = postcode
        clients.billing_country = country
        clients.website = website
        clients.company_logo = company_logo
        clients.contact_name=contact_name
        clients.description = description
        print(description)
        clients.created_by = request.user
        clients.created_on = date.today()
        # if active == 'on':
        #     clients.is_active = True
        # else:
        #     clients.is_active = False
        clients.is_active = True
        # for item in tags:
        #     clients.teams.add(Tags.objects.get(id=item))
        #     clients.save()
        clients.status = status
        # clients.lead = Lead.objects.get(id=lead)
        # clients.contact_name = contact_name
        # print(contact_name)
        # for item in contacts:
        #     clients.contacts.add(Contact.objects.get(id=item))
        #     clients.save()
        for item in assigned_to:
            clients.assigned_to.add(User.objects.get(id=item))
            clients.save()
        # print(client)
        # clients.active = active
        xy = Address.objects.create(shipping_address=shipping_address)
        xy.save()
        clients.calibration_address.add(xy)
        # for item in calibration_address:
        #     clients.calibration_address.add(Address.objects.get(id=item))
        #     clients.save()
        clients.save()

    context={
    'form':form,
    'form1':form1
    # 'leadstatus':leadstatus,
    # 'status':status


    }
    return render(request,"addaccount.html",context)

@login_required
def updateaccount(request,id):
    assigned = User.objects.all()
    team = Teams.objects.all()
    tags = Tags.objects.all()
    leads = Lead.objects.all()

    contact = Contact.objects.all()
    account = Account.objects.get(id=id)
    country = COUNTRIES
    leadstatus = LEAD_STATUS
    status= ACCOUNT_STATUS_CHOICE
    form = AccountForm()
    form1 =AddressForm()
    if request.method == 'POST':
        print("OK")
        company_name= request.POST.get('company_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        industry = request.POST.get('industry')
        department = request.POST.get('department')

        address_line = request.POST.get('billing_address_line')
        shipping_address = request.POST.get('shipping_address_line')
        street = request.POST.get('billing_street')
        city = request.POST.get('billing_city')
        state = request.POST.get('billing_state')
        postcode = request.POST.get('billing_postcode')
        country = request.POST.get('billing_country')
        website = request.POST.get('website')
        description = request.POST.get('description')
        active = request.POST.get('is_active')
        tags = request.POST.getlist('tags')
        status = request.POST.get('status')
        lead = request.POST.getlist('lead')
        contact_name = request.POST.get('contact_name')
        contacts = request.POST.getlist('contacts')
        assigned_to = request.POST.getlist('assigned_to')
        teams = request.POST.getlist('teams')

        # clients = Account.objects.create(name=name,email=email,phone=phone,industry=industry)
        # print("billing>>>", address_line)
        clients = account
        clients.company_name= company_name
        clients.email = email
        clients.phone =phone
        clients.industry = industry
        clients.department = department
        clients.billing_address_line = address_line
        # clients.shipping_address = shipping_address
        clients.billing_street=street
        clients.billing_city=city
        clients.billing_state = state
        clients.billing_postcode = postcode
        clients.billing_country = country
        clients.website = website
        clients.contact_name = contact_name
        clients.status = status

        clients.description = description
        print(description)
        clients.created_by = request.user
        clients.created_on = date.today()
        # if active == 'on':
        #     clients.is_active = True
        # else:
        #     clients.is_active = False
        clients.is_active = True
        clients.save()

        # for item in tags:
        #     clients.teams.add(Tags.objects.get(id=item))
        #     clients.save()
        # clients.status = status
        # clients.lead = Lead.objects.get(id=lead)
        # clients.contact_name = contact_name
        # for item in contacts:
        #     clients.contacts.add(Contact.objects.get(id=item))
        #
        #     clients.save()
         #clients.assigned_to.all().remove()
        # clients.assigned_to.remove(User.objects.get(id=id))
        clients.assigned_to.clear()
        for item in assigned_to:
            # print(item,'sdajkasdjkdajkgda')

            clients.assigned_to.add(User.objects.get(id=item))
            # clients.delete()
            clients.save()

        # clients.active = active
        clients.calibration_address.clear()
        # print("Shiii>>>>", shipping_address)
        xy = Address.objects.create(shipping_address=shipping_address)
        print("Errors",Address.objects.all() )
        xy.save()
        clients.calibration_address.add(xy)
        # for item in teams:
        #     clients.teams.add(Teams.objects.get(id=item))
        #     clients.save()
        clients.save()
        return redirect('leads:lead')

    context={
    'form':form,
    'form1':form1,

    'status':status,
    'assigned':assigned,
    'team':team,
    'tags':tags,
    'contact':contact,
    # 'country':country,
    'leadstatus':leadstatus,
    'account':account,
    'leads':leads
    }
    return render(request,"updateaccount.html",context)


@login_required
def viewaccount(request,id):
    assigned = User.objects.all()

    team = Teams.objects.all()
    tags = Tags.objects.all()
    leads = Lead.objects.all()

    contact = Contact.objects.all()
    accountss = Account.objects.all()
    country = COUNTRIES
    leadstatus = LEAD_STATUS
    status= ACCOUNT_STATUS_CHOICE
    # form = AccountForm()
    account = Account.objects.get(id=id)
    form = AccountForm(instance=account)
    # print(accoutN)
    context={
    'form':form,
    # 'opportunity':opportunity,
    'status':status,
    'assigned':assigned,
    'team':team,
    'tags':tags,
    'contact':contact,
    'country':country,
    'leadstatus':leadstatus,
    'account':accountss,
    'leads':leads,
    'account': account
    }
    return render(request,"viewaccount.html",context)


@login_required
def deleteaccount(request,id):
    account = Account.objects.get(id=id)
    account.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
