from __future__ import print_function
import datetime
import os.path
import json
from django.shortcuts import render,redirect
from home.models import *
from opportunity.models import *
from accounts.models import *
from .models import *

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
from .forms import *
from accounts.models import Tags,Account
from common.utils import *
from django.db.models import F
from django.db.models import Q
from leads.models import *
from opportunity.models import *
from opportunity.views import *

# If modifying these scopes, delete the file token.json
import datetime
from django.contrib.auth import get_user_model
from common.models import User,Address
ACCOUNT_STATUS_CHOICE = (("open", "Open"), ("close", "Close"))
from django.utils import timezone
User = get_user_model()
from django.db.models import Func
from django.db.models import Sum
from opportunity.forms import *
getsuga = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sept', 'Oct', 'Nov', 'Dec']


class Month(Func):
    function = 'EXTRACT'
    template = '%(function)s(MONTH from %(expressions)s)'
    output_field = models.IntegerField()

@login_required
def leads(request):
    if request.user.is_admin == True:
        pass
    # else
    # else request.user:
    current_month = datetime.now().month
    ichigo = []
    kurosaki = []
    print(type(current_month))
    for item in range(1,current_month+1):
        gop =  Lead.objects.filter(created_on__month=item).count()
        ichigo.append(gop)
        kurosaki.append(getsuga[item-1])
    choices = [20 ,40 ,40 , 80, 60, 50, 100]

    satish = []
    atul = []
    for item in range(1,current_month+1):
        aop =  Opportunity.objects.filter(created_on__month=item).count()
        satish.append(aop)
        atul.append(getsuga[item-1])
    choices = [20 ,40 ,40 , 80, 60, 50, 100]

    rahul = []
    priyanka = []
    for item in range(1,current_month+1):
        acc =  Account.objects.filter(created_on__month=item).count()
        rahul.append(acc)
        priyanka.append(getsuga[item-1])
    choices = [20 ,40 ,40 , 80, 60, 50, 100]
    # print(rahul)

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
    if request.user.is_admin == True:
       leads = Lead.objects.all().order_by('-id')
    else:
       leads = Lead.objects.filter(created_by=request.user).order_by('-id')


    if request.user.is_admin == True:
        active_leads = Lead.objects.filter(is_converted=False)
    else:
        active_leads = Lead.objects.filter(is_converted=False, created_by=request.user)

    if request.user.is_admin == True:
       opp = Opportunity.objects.all().order_by('-id')

    else:
       opp = Opportunity.objects.filter(created_by=request.user).order_by('-id')


    if request.user.is_admin == True:
       active_opp = Opportunity.objects.filter(is_converted=False)
    else:
        active_opp =Opportunity.objects.filter(is_converted=False, created_by=request.user)



    if request.user.is_admin == True:
        accounts = Account.objects.all().order_by('-id')
    else:
        accounts = Account.objects.filter(created_by=request.user).order_by('-id')



    activeLead = Lead.objects.filter(is_active=True).count()

    activeOpp = Opportunity.objects.filter(is_active=True).count()
    activeCustomer = Opportunity.objects.filter(is_active=True).count()

    # allLeave = Leave.objects.filter(employee=request.user).order_by('-id')
    #
    # appLeave = Leave.objects.filter(employee=request.user,approved="Approved").count()
    # remaining = 18-appLeave
    # d = datetime.datetime.today()
    # if Attendance.objects.filter(employee=request.user,date=d).last():
    #     punching="punched"
    # else:
    #     punching=False
    context ={
    # 'allLeave':allLeave,
    # 'punching':punching,
    # 'appLeave':appLeave,
    # 'remaining':remaining,
    'ichigo': ichigo,
    'kurosaki': kurosaki,
    'satish': satish,
    'atul': atul,
    'priyanka': priyanka,
    'rahul': rahul,
    'leads': leads,
    'opp':opp,
    'accounts':accounts,
    'activeLead':activeLead,
    'activeOpp': activeOpp,
    'activeCustomer':activeCustomer,
    'active_leads':active_leads,
    'active_opp':active_opp
    }
    return render(request,"leads/leads.html",context)

# __________________________________________________________lead-add____________________________________________________________________________________-
@login_required
def addlead(request):
    if request.method == 'POST':
        # title= request.POST.get('title')
        # first_name= request.POST.get('first_name')
        # last_name= request.POST.get('last_name')
        company_name= request.POST.get('company_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        status = request.POST.get('status')
        contact_name = request.POST.get('contact_name')
        source = request.POST.get('source')
        address_line = request.POST.get('address_line')
        street = request.POST.get('street')
        city = request.POST.get('city')
        state = request.POST.get('state')
        postcode = request.POST.get('postcode')
        country = request.POST.get('country')
        description = request.POST.get('description')

        website = request.POST.get('website')
        assigned_to = request.POST.getlist('assigned_to')
        account_name = request.POST.get('account_name')
        opportunity_amount = request.POST.get('opportunity_amount')
        active = request.POST.get('is_active')
        enquiry_type = request.POST.get('enquiry_type')
        tags = request.POST.getlist('tags')
        contacts = request.POST.getlist('contacts')
        created_from_site = request.POST.get('created_from_site')
        teams = request.POST.getlist('teams')
        contacts_name = request.POST.get('contacts_name')

        lead = Lead.objects.create(company_name=company_name,email=email,phone=phone)
        lead.status = status
        lead.contacts_name = contacts_name
        lead.contact_name = contact_name
        lead.source = source
        lead.address_line=address_line
        lead.street=street
        lead.city=city
        lead.state=state
        lead.postcode=postcode
        lead.country=country
        lead.website=website
        lead.is_active=True
        lead.description = description
        for item in assigned_to:
            lead.assigned_to.add(User.objects.get(id=item))
            lead.save()
        lead.account_name = account_name
        if opportunity_amount== "":
            lead.opportunity_amount = 0.0
        else:
            lead.opportunity_amount = opportunity_amount
        lead.created_by = request.user
        lead.created_on = date.today()
        # if active == 'on':
        #     lead.is_active = True
        # else:
        #     lead.is_active = False


        lead.enquiry_type = enquiry_type
        for item in tags:
            lead.tags.add(Tags.objects.get(id=item))
            lead.save()
        for item in contacts:
            lead.contacts.add(Contact.objects.get(id=item))
            lead.save()
        if created_from_site == 'on':
            lead.created_from_site = True
        else:
            lead.created_from_site = False
        for item in teams:
            lead.teams.add(Teams.objects.get(id=item))
            lead.save()
        lead.save()

        return redirect('leads:lead')

    else:
        form = LeadForm()

    form = LeadForm()
    # team = TeamsForm()
    # address = AddressForm()

    context={
    'form':form,
    # 'team':team,
    }
    return render(request,"leads/addlead.html",context)
# __________________________________________________________lead-delete____________________________________________________________________________________-

@login_required
def deleteLead(request,id):
    lead = Lead.objects.get(id=id)
    lead.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

@login_required
def updateLead(request,id):
    form = LeadForm()
    assigned = User.objects.all()
    team = Teams.objects.all()
    tags = Tags.objects.all()
    contact = Contact.objects.all()
    country = COUNTRIES
    leadstatus = LEAD_STATUS
    status= ACCOUNT_STATUS_CHOICE
    lead = Lead.objects.get(id=id)
    if request.method == 'POST':
        # title= request.POST.get('title')
        # first_name= request.POST.get('first_name')
        # last_name= request.POST.get('last_name')
        company_name= request.POST.get('company_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        contact_name = request.POST.get('contact_name')
        status = request.POST.get('status')
        print(status,'asdsadesflsajfalfal')
        source = request.POST.get('source')
        address_line = request.POST.get('address_line')
        street = request.POST.get('street')
        city = request.POST.get('city')
        state = request.POST.get('state')
        postcode = request.POST.get('postcode')
        country = request.POST.get('country')
        description = request.POST.get('description')
        website = request.POST.get('website')
        assigned_to = request.POST.getlist('assigned_to')
        account_name = request.POST.get('account_name')
        opportunity_amount = request.POST.get('opportunity_amount')
        active = request.POST.get('is_active')
        enquiry_type = request.POST.get('enquiry_type')
        tags = request.POST.getlist('tags')
        contacts = request.POST.getlist('contacts')
        created_from_site = request.POST.get('created_from_site')
        teams = request.POST.getlist('teams')
        contacts_name = request.POST.get('contacts_name')

        lead = Lead.objects.get(id=id)
        # lead.title = title
        # lead.first_name=first_name
        # lead.last_name=last_name
        lead.company_name=company_name
        lead.contacts_name=contacts_name
        lead.contact_name=contact_name
        lead.email=email
        lead.phone=phone
        lead.status = status
        lead.source = source
        lead.address_line=address_line
        lead.street=street
        lead.city=city
        lead.state=state
        lead.postcode=postcode
        lead.country=country
        lead.website=website
        lead.description = description
        lead.assigned_to.clear()
        for item in assigned_to:
            lead.assigned_to.add(User.objects.get(id=item))
            lead.save()
        lead.account_name = account_name
        if opportunity_amount== "":
            lead.opportunity_amount = 0.0
        else:
            lead.opportunity_amount = opportunity_amount
        lead.created_by = request.user
        lead.created_on = date.today()
        if active == 'on':
            lead.is_active = True
        else:
            lead.is_active = False


        lead.enquiry_type = enquiry_type
        for item in tags:
            lead.tags.add(Tags.objects.get(id=item))
            lead.save()
        for item in contacts:
            lead.contacts.add(Contact.objects.get(id=item))
            lead.save()
        if created_from_site == 'on':
            lead.created_from_site = True
        else:
            lead.created_from_site = False
        for item in teams:
            lead.teams.add(Teams.objects.get(id=item))
            lead.save()
        lead.save()
        return redirect('leads:lead')
    context={
        'form':form,
        'lead':lead,
        'assigned':assigned,
        'team':team,
        'tags':tags,
        'contact':contact,
        'country':country,
        'status':status,
        'leadstatus':leadstatus
    }
    return render(request,"leads/updatelead.html",context)
# __________________________________________________________lead-view____________________________________________________________________________________-

@login_required
def viewLead(request,id):

    assigned = User.objects.all()
    team = Teams.objects.all()
    lead = Lead.objects.get(id=id)
    print(lead.description)
    print(lead.id)
    tags = Tags.objects.all()
    contact = Contact.objects.all()
    # print(contact.id)

    country = COUNTRIES
    leadstatus = LEAD_STATUS
    context={
        'lead':lead,
        'assigned':assigned,
        'team':team,
        'tags':tags,
        'contact':contact,
        'country':country,
        'leadstatus':leadstatus
    }
    return render(request,"leads/viewlead.html",context)





@login_required
def convertLead(request,id):
    lead = Lead.objects.get(id=id)
    country = COUNTRIES
    # fName = lead.first_name + ' ' + lead.last_name
    company_name= request.POST.get('company_name')
    data = {'lead': lead, 'name': company_name, 'email': lead.email }
    form = OpportunityForm(initial=data)
    opportunity = Opportunity(company_name=company_name,email=lead.email,phone=lead.phone,source=lead.source, status=lead.status, address_line=lead.address_line, street=lead.street, state=lead.state, city=lead.city, postcode=lead.postcode  )
    team = Teams.objects.all()
    tags = Tags.objects.all()
    contact = Contact.objects.all()
    accountss = Account.objects.all()
    assigned = User.objects.all()
    form = OpportunityForm()
    leadstatus = LEAD_STATUS
    if request.method == 'POST':
        company_name= request.POST.get('company_name')
        email= request.POST.get('email')
        phone =request.POST.get('phone')
        contact_name =request.POST.get('contact_name')
        status =request.POST.get('status')
        lead_source =request.POST.get('lead_source')
        address_line=request.POST.get('address_line')
        street=request.POST.get('street')
        city=request.POST.get('city')
        state=request.POST.get('state')
        postcode=request.POST.get('postcode')
        country=request.POST.get('country')
        account= request.POST.get('account')
        stage= request.POST.get('stage')
        currency = request.POST.get('currency')
        amount = request.POST.get('opportunity_amount')
        source = request.POST.get('source')
        probability = request.POST.get('probability')
        # contacts = request.POST.getlist('contacts')
        closed_by = request.POST.get('closed_by')

        closed_on = request.POST.get('closed_on')
        description = request.POST.get('description')
        assigned_to = request.POST.getlist('assigned_to')
        created_by = request.POST.getlist('created_by')
        active = request.POST.get('is_active')
        tags = request.POST.getlist('tags')
        teams = request.POST.getlist('teams')

        # name = first_name + ' ' + last_name
        opportunity = Opportunity.objects.create(company_name=company_name,email=email,phone=phone,stage=status,lead_source=lead_source)
        opportunity.status =status
        opportunity.source =source
        opportunity.contact_name =contact_name
        opportunity.address_line=address_line
        opportunity.street=street
        opportunity.stage=stage
        opportunity.city=city
        opportunity.state=state
        opportunity.postcode=postcode
        opportunity.country=country
        opportunity.currency=currency
        opportunity.amount=amount
        opportunity.source=source
        opportunity.probability=probability
        opportunity.created_on = date.today()
        if active == 'on':
            lead.is_active = True
        else:
            lead.is_active = False

        opportunity.closed_by=User.objects.get(id=closed_by)
        opportunity.closed_on=closed_on
        opportunity.description=description
        for item in assigned_to:
            opportunity.assigned_to.add(User.objects.get(id=item))
            opportunity.save()
        # for item in contacts:
        #     opportunity.contacts.add(Contact.objects.get(id=item))
        #     opportunity.save()


        lead.is_converted=True
        lead.save()
        opportunity.save()
        return redirect('opportunity:viewopportunity', id=opportunity.id)

        # assigned = User.objects.all()
        # team = Teams.objects.all()
        # tags = Tags.objects.all()
        # contact = Contact.objects.all()
        # country = COUNTRIES
        # leadstatus = LEAD_STATUS
    context={
        'lead':lead,
        'opportunity': opportunity,
        'form': form,
        'team': team,
        'contact': contact,
        'assigned': assigned,


        # 'contact':contact,
        'country':country,
        'leadstatus':leadstatus
    }
    return render(request,"leads/convertlead.html",context)
