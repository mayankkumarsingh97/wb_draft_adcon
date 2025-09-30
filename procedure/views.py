from django.shortcuts import render
from instrument.models import instrumentMaster
from .forms import *
# Create your views here.



def addprocedure(request):
    ints = instrumentMaster.objects.all()
    form = ProcedureMasterForm()

    context = {
        'ints': ints,
        'form' :form,
    }
    return render(request, 'addprocedure.html', context)