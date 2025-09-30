from django.db import models

# Create your models here.
import arrow
from django.db import models
from django.utils.translation import pgettext_lazy
from django.utils.translation import ugettext_lazy as _
from phonenumber_field.modelfields import PhoneNumberField

from accounts.models import *
from contacts.models import Contact
from common.models import User
from common.utils import COUNTRIES, LEAD_SOURCE, LEAD_STATUS, return_complete_address
from common.utils import STAGES, SOURCES, CURRENCY_CODES
from teams.models import Teams

# Create your models here.


class ProcedureMaster(models.Model):
    section_no= models.CharField(max_length=200,verbose_name="Section No.", null=True)
    section = models.CharField(max_length=200,verbose_name="Section/Procedure Name" , null= True)
    issue_no = models.CharField(max_length=200,verbose_name="Issue No." , null= True)
    purpose = models.CharField(max_length=200,verbose_name="Purpose", null=True)
    scope = models.CharField(max_length=200,verbose_name="Scope", null=True)
    master_equipment = models.ManyToManyField("instrument.instrumentMaster",verbose_name="Master Equipment Used")
    ref_standard = models.CharField(max_length=200,verbose_name="Ref Standard/ Guideline", blank=True,null=True,default=" ")
    environmental_condition_temp = models.CharField(max_length=200,verbose_name="Environmental Condition- Temprature", blank=True,null=True,default=" ")
    environmental_condition_humidity = models.CharField(max_length=200,verbose_name="Environmental Condition - Humidity", blank=True,null=True,default=" ")
    templateT = models.CharField(max_length=200,verbose_name="File Name", blank=True,null=True,default=" ")
    procedure_pdf= models.FileField(upload_to ='uploads',default="abcd.pdf")
    sample_certificate=models.FileField(upload_to ='uploads/',default="abcd.pdf")
    cycles = models.IntegerField(default=1, null=True, blank=False, verbose_name='No Of Repetitions')


    def __str__(self):
        return f'{self.section_no}'
