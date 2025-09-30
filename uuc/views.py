from django.shortcuts import render
from .models import UUCMaster
from .forms import *
from django.http import HttpResponseRedirect
from procedure.models import ProcedureMaster

from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect

# Create your views here.

@login_required
def add_new_uuc(request):
    # quolist = Quotation.objects.all()
    # form1 = QuotationItemForm()
    #
    procedure_master = ProcedureMaster.objects.all()
    # print(procedure_master)
    print("API called")
    form = UUCForm()
    if request.method == "POST":
        instrument_name = request.POST.get('instrument_name')
        size = request.POST.get('size')
        parameter = request.POST.get('parameter')
        # image = request.POST.get('image')
        lc_resolution = request.POST.get('lc_resolution')
        material_type = request.POST.get('material_type')
        Price = request.POST.get('Price')
        procedure_master = request.POST.get('procedure_master')
        # allvalue = request.POST.getlist('arrayOID[]')
        # print("uuc details1..:",allvalue)
        # allvalueN = request.POST.getlist('arrayOIN[]')
        # print("uuc detailsssss....", allvalueN)


        new_instr = UUCMaster.objects.create(instrument_name=instrument_name)
        new_instr.size = size
        new_instr.parameter = parameter
        new_instr.lc_resolution = lc_resolution
        # new_instr.image = items['image']
        new_instr.material_type = material_type
        new_instr.Price = Price
        new_instr.procedure_master = ProcedureMaster.objects.get(id=procedure_master)
        new_instr.save()
        return redirect('instrument:instrumentdashboard')

        # for items in allvalueN:
        #      new_instr = UUCMaster.objects.create(instrument_name=items['itemName'])
        #      new_instr.size = items['size']
        #      new_instr.parameter = items['parameter']
        #      new_instr.lc_resolution = items['lc_resolution']
        #      new_instr.image = items['image']
        #      new_instr.material_type = items['material_type']
        #      new_instr.procedure_master = ProcedureMaster.objects.get(id=items['procedure_master'])
        #      new_instr.save()
    context = {
        'form': form,
        'procedure_master': procedure_master
    }
    return render(request, "createuuc.html", context)



@login_required
def update_uuc(request, id):
    uuc = UUCMaster.objects.get(id=id)
    procedure_master = ProcedureMaster.objects.all()
    # print(procedure_master)
    print("API called")
    form = UUCForm(instance=uuc)
    if request.method == "POST":
        instrument_name = request.POST.get('instrument_name')
        size = request.POST.get('size')
        parameter = request.POST.get('parameter')
        image = request.POST.get('image')
        lc_resolution = request.POST.get('lc_resolution')
        material_type = request.POST.get('material_type')
        Price = request.POST.get('Price')
        procedure_master = request.POST.get('procedure_master')
        # allvalue = request.POST.getlist('arrayOID[]')
        # print("uuc details1..:",allvalue)
        # allvalueN = request.POST.getlist('arrayOIN[]')
        # print("uuc detailsssss....", allvalueN)
        # new_instr = UUCMaster.objects.create(instrument_name=instrument_name)
        new_instr = uuc
        new_instr.instrument_name = instrument_name
        new_instr.Price = Price
        new_instr.size = size
        new_instr.parameter = parameter
        new_instr.lc_resolution = lc_resolution
        # new_instr.image = items['image']
        new_instr.material_type = material_type
        new_instr.procedure_master = ProcedureMaster.objects.get(id=procedure_master)
        new_instr.save()
        return redirect('instrument:instrumentdashboard')

        # for items in allvalueN:
        #      new_instr = UUCMaster.objects.create(instrument_name=items['itemName'])
        #      new_instr.size = items['size']
        #      new_instr.parameter = items['parameter']
        #      new_instr.lc_resolution = items['lc_resolution']
        #      new_instr.image = items['image']
        #      new_instr.material_type = items['material_type']
        #      new_instr.procedure_master = ProcedureMaster.objects.get(id=items['procedure_master'])
        #      new_instr.save()


    context = {
        'form': form,
        'procedure_master': procedure_master,
        'uuc':uuc
    }
    return render(request, "updateuuc.html", context)




@login_required
def view_uuc(request, id):
    uuc = UUCMaster.objects.get(id=id)
    procedure_master = ProcedureMaster.objects.all()
    # print(procedure_master)
    print("API called")
    form = UUCForm(instance=uuc)

    context = {
        'form': form,
        'uuc':uuc
    }
    return render(request, "viewuuc.html", context)


@login_required
def delete_uuc(request, id):
    instru = UUCMaster.objects.get(id=id).delete()
    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))


def addUUC(request):
    return render(request, "adduuc.html")

