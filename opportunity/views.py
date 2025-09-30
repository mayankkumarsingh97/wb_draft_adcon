from django.shortcuts import render
from opportunity.forms import *
import datetime, time

from datetime import date
from datetime import date
from datetime import date
from opportunity.models import *
from accounts.models import *
from .forms import *
from accounts.forms import *

from .models import *
from leads.models import *
from django.shortcuts import render,redirect
from django.http import HttpResponseRedirect, HttpResponse, JsonResponse

# Create your views here.
from django.contrib.auth.decorators import login_required


@login_required
def addopportunity(request):
    form = OpportunityForm()
    if request.method == 'POST':
        company_name= request.POST.get('company_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        contact_name = request.POST.get('contact_name')

        status =request.POST.get('status')
        source =request.POST.get('source')
        address_line=request.POST.get('address_line')
        street=request.POST.get('street')
        city=request.POST.get('city')
        state=request.POST.get('state')
        postcode=request.POST.get('postcode')
        country=request.POST.get('country')
        account= request.POST.get('account')
        stage= request.POST.get('stage')
        currency = request.POST.get('currency')
        amount = request.POST.get('amount')
        lead_source = request.POST.get('lead_source')
        probability = request.POST.get('probability')
        contacts = request.POST.getlist('contacts')
        closed_by = request.POST.get('closed_by')
        closed_on = request.POST.get('closed_on')
        description = request.POST.get('description')
        assigned_to = request.POST.getlist('assigned_to')
        active = request.POST.get('is_active')
        tags = request.POST.getlist('tags')
        teams = request.POST.getlist('teams')

        opportunity = Opportunity.objects.create(company_name=company_name,email=email,phone=phone,stage=stage,currency=currency,lead_source=lead_source)
        opportunity.status =status
        opportunity.source =source
        opportunity.contact_name =contact_name
        opportunity.address_line=address_line
        opportunity.street=street
        opportunity.city=city
        opportunity.state=state
        opportunity.postcode=postcode
        opportunity.country=country
        try:
            opportunity.account = Account.objects.get(id=account)
        except:
            pass
        if amount== "":
            opportunity.amount = 0.0
        else:
            opportunity.amount = amount
        if probability== "":
            opportunity.probability=0.0
        else:
            opportunity.probability=probability
        for item in contacts:
            opportunity.contacts.add(Contact.objects.get(id=item))
            opportunity.save()
        try:
            opportunity.closed_by= User.objects.get(id=closed_by)
        except:
            pass
        opportunity.closed_on=closed_on

        opportunity.description = description
        opportunity.created_on = date.today()
        opportunity.created_by = request.user
        for item in assigned_to:
            opportunity.assigned_to.add(User.objects.get(id=item))
            opportunity.save()

        if active == 'on':
            opportunity.is_active = True
        else:
            opportunity.is_active = False
        # opportunity.active = active
        for item in tags:
            opportunity.teams.add(Tags.objects.get(id=item))
            opportunity.save()
        for item in teams:
            opportunity.teams.add(Teams.objects.get(id=item))
            opportunity.save()
        opportunity.save()

    context={
    'form':form,


    }
    return render(request,"addopportunity.html",context)

# __________________________________________________________ opportunity-delete ____________________________________________________________________________________-


@login_required
def deleteopportunity(request,id):
    opportunity = Opportunity.objects.get(id=id)
    opportunity.delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


# __________________________________________________________ opportunity-update ____________________________________________________________________________________-


@login_required
def updateopportunity(request,id):
    form = OpportunityForm()
    assigned = User.objects.all()
    team = Teams.objects.all()
    tags = Tags.objects.all()
    contact = Contact.objects.all()
    accountss = Account.objects.all()
    country = COUNTRIES
    leadstatus = LEAD_STATUS
    opportunity = Opportunity.objects.get(id=id)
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
        amount = request.POST.get('amount')
        source = request.POST.get('source')
        probability = request.POST.get('probability')
        contacts = request.POST.getlist('contacts')
        closed_by = request.POST.get('closed_by')
        closed_on = request.POST.get('closed_on')
        description = request.POST.get('description')
        assigned_to = request.POST.getlist('assigned_to')
        created_by = request.POST.getlist('created_by')
        active = request.POST.get('is_active')
        tags = request.POST.getlist('tags')
        teams = request.POST.getlist('teams')

        opportunity = Opportunity.objects.get(id=id)
        opportunity.company_name=company_name
        opportunity.email=email
        opportunity.phone=phone
        opportunity.status =status
        opportunity.contact_name =contact_name
        opportunity.source = source
        opportunity.address_line=address_line
        opportunity.street=street
        opportunity.city=city
        opportunity.state=state
        opportunity.postcode=postcode
        # opportunity.account = Account.objects.get(id=account)
        opportunity.stage=stage


        if amount== "":
            opportunity.amount = 0.0
        elif amount== "None":
            opportunity.amount=0.0
        else:
            opportunity.amount = amount
        if probability== "":
            opportunity.probability=0
        elif probability== "None":
            opportunity.probability=0
        else:
            opportunity.probability=probability

        opportunity.lead_source=lead_source

        opportunity.closed_by= User.objects.get(id=closed_by)
        opportunity.description = description
        opportunity.created_on = date.today()
        opportunity.created_by = request.user
        opportunity.assigned_to.clear()
        opportunity.teams.clear()
        for item in contacts:
            opportunity.contacts.add(Contact.objects.get(id=item))
            opportunity.save()

        for item in assigned_to:
            opportunity.assigned_to.add(User.objects.get(id=item))
            opportunity.save()

        if active == 'on':
            opportunity.is_active = True
        else:
            opportunity.is_active = False
        # opportunity.active = active
        for item in tags:
            opportunity.teams.add(Tags.objects.get(id=item))
            opportunity.save()

        for item in teams:
            opportunity.teams.add(Teams.objects.get(id=item))
            opportunity.save()
        opportunity.save()
        # return redirect('opportunity:lead')

    context={
    'form':form,
    'opportunity':opportunity,
    'assigned':assigned,

    'team':team,
    'tags':tags,
    'contact':contact,
    'country':country,
    'leadstatus':leadstatus,
    'account':accountss
    }
    return render(request,"updateopportunity.html",context)
# __________________________________________________________ account-add ____________________________________________________________________________________

@login_required
def viewopportunity(request,id):
    assigned = User.objects.all()
    team = Teams.objects.all()
    tags = Tags.objects.all()
    contact = Contact.objects.all()
    accountss = Account.objects.all()
    country = COUNTRIES
    leadstatus = LEAD_STATUS

    opportunity = Opportunity.objects.get(id=id)
    form = OpportunityForm(instance=opportunity)

    context={
    'form':form,
    'opportunity':opportunity,

    'assigned':assigned,
    'team':team,
    'tags':tags,
    'contact':contact,
    'country':country,
    'leadstatus':leadstatus,
    'account':accountss
    }
    return render(request,"viewopportunity.html",context)



@login_required
def convertedopportunity(request,id):
    assigned = User.objects.all()
    team = Teams.objects.all()
    tags = Tags.objects.all()
    leads = Lead.objects.all()

    contact = Contact.objects.all()
    print(id)

    # print(account)
    country = COUNTRIES
    leadstatus = LEAD_STATUS
    status= ACCOUNT_STATUS_CHOICE
    opp = Opportunity.objects.get(id=id)
    form = OpportunityForm(instance=opp)

    if request.method == 'POST':

        company_name= request.POST.get('company_name')
        print(company_name)
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        industry = request.POST.get('industry')
        department = request.POST.get('department')
        address_line = request.POST.get('address_line')
        street = request.POST.get('street')
        city = request.POST.get('city')
        state = request.POST.get('state')
        postcode = request.POST.get('postcode')
        country = request.POST.get('country')
        website = request.POST.get('website')
        description = request.POST.get('description')
        active = request.POST.get('is_active')
        tags = request.POST.getlist('tags')
        status = request.POST.get('status')
        lead = request.POST.get('lead')
        contact_name = request.POST.get('contact_name')
        contacts = request.POST.getlist('contacts')
        assigned_to = request.POST.getlist('assigned_to')
        teams = request.POST.getlist('teams')

        clients = Account.objects.create(email=email,phone=phone,industry=industry)
        opp.is_converted = True
        opp.save()
        # print(clients)
        clients.company_name = company_name
        clients.department = department
        clients.billing_address_line = address_line
        # print(clients)
        clients.billing_street=street
        # print(clients)
        clients.billing_city=city
        # print(clients)
        clients.billing_state = state
        # print(clients)
        clients.billing_postcode = postcode
        clients.billing_country = country
        clients.website = website
        clients.description = description
        clients.created_by = request.user
        # clients.created_on = datetime.date.today()
        if active == 'on':
            clients.is_active = True
        else:
            clients.is_active = False

        for item in tags:
            clients.teams.add(Tags.objects.get(id=item))

        clients.status = status
        # clients.lead = Lead.objects.get(id=lead)
        clients.contact_name = contact_name
        for item in contacts:
            clients.contacts.add(Contact.objects.get(id=item))


        for item in assigned_to:
            clients.assigned_to.add(User.objects.get(id=item))


        # clients.active = active
        for item in teams:
            clients.teams.add(Teams.objects.get(id=item))
        clients.save()
        print(clients.lead)
        return redirect('accounts:viewaccount', id=clients.id)
    context={
    'form':form,

    # 'status':status,
    'assigned':assigned,
    'team':team,
    'tags':tags,
    'contact':contact,
    'country':country,
    # 'leadstatus':leadstatus,
    'opp':opp,
    'leads':leads
    }
    return render(request,"convertedopportunity.html",context)
