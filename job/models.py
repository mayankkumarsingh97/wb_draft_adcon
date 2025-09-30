from django.db import models
import datetime
# Create your models here.
from phonenumber_field.modelfields import PhoneNumberField

from django.utils.translation import ugettext_lazy as _
from common.utils import *
from django.utils.text import slugify
import datetime
from num2words import num2words
from contacts.models import *
from user.models import *
from accounts.models import *

# Create your models here.
class JobItems(models.Model):


    instrumentName = models.CharField(max_length=200, verbose_name="Instrument Name",null=True,blank=True)
    instrumentSpec = models.CharField(max_length=300,verbose_name="Instrument Specification",null=True,blank=True)
    manufacturer = models.CharField(max_length=200, verbose_name="Manufacturer Name",null=True,blank=True)
    serialNo = models.CharField(max_length=100, verbose_name="Serial No.",null=True,blank=True)
    modelNo = models.CharField(max_length=100, verbose_name="Model No.",null=True,blank=True)
    is_active = models.BooleanField(default=False,verbose_name="Is Active",blank=True)
    is_converted = models.BooleanField(default=False,verbose_name="Is Converted",blank=True)
    assigned_to = models.ForeignKey("user.User", related_name="JobItem_assigned_to", on_delete=models.SET_NULL, null=True,blank=True)
    siteType = models.CharField(choices=SITE_CHOICE,default="Lab",max_length=200,null=True,blank=True)
    Location = models.CharField(max_length=100, verbose_name="Location",null=True,blank=True)
    Specification = models.CharField(max_length=500, verbose_name="Specification",null=True,blank=True)
    cycle = models.CharField(max_length=500, verbose_name="Cycle",null=True,blank=True)
    created_by = models.ForeignKey("user.User", related_name="Job_created_by", on_delete=models.SET_NULL, null=True,blank=True)
    created_on = models.DateTimeField(verbose_name="Created on", auto_now_add=True, blank=True)
    is_started = models.BooleanField(default=False,verbose_name="Is Started",blank=True)
    is_completed = models.BooleanField(default=False,verbose_name="Is Completed",blank=True)
    stared_on = models.DateTimeField(verbose_name="Started on", auto_now_add=True,blank=True,null=True)
    completed_on = models.DateTimeField(verbose_name="Completed on", auto_now_add=True, blank=True,null=True)


    def __str__(self):
        return str(self.serialNo)

class Jobs(models.Model):
    STATUS_CHOICE=(
    ('Created','Created'),
    ('Callibrated','Callibrated'),
    ('Approved','Approved'),
    ('Drafted','Drafted'),
    ('Draft Approval 1','Draft Approval 1'),
    ('Draft Approval 2','Draft Approval 2'),
    ('Certified','Certified'),
    ('Closed','Closed')
    )
    client = models.ForeignKey("accounts.Account", related_name="Jobs_client", on_delete=models.SET_NULL, null=True,blank=True)
    enquiry = models.ForeignKey("enquiry.Enquiry", related_name="Jobs_enquiry", on_delete=models.SET_NULL, null=True,blank=True)
    quotation = models.ForeignKey("quotation.Quotation", related_name="Jobs_quotation", on_delete=models.SET_NULL, null=True,blank=True)
    opportunity = models.ForeignKey("opportunity.Opportunity", related_name="Jobs_opportunity", on_delete=models.SET_NULL, null=True,blank=True)
    # work_order = models.ForeignKey("home.workingorder", related_name="Jobs_opportunity", on_delete=models.SET_NULL, null=True,blank=True)
    srf= models.ForeignKey("srf.ServiceRequirement", related_name="job_srf", on_delete=models.SET_NULL, null=True,blank=True)
    assigned_to = models.ForeignKey("user.User", related_name="Jobsassigned_to", on_delete=models.SET_NULL, null=True,blank=True)
    # draft = models.ForeignKey("master.Draft", related_name="Jobs_draft", on_delete=models.SET_NULL, null=True,blank=True)
    # certificate = models.ForeignKey(Certificate, related_name="Jobs_certificate", on_delete=models.SET_NULL, null=True,blank=True)
    invoice = models.ForeignKey("invoices.Invoice", related_name="Jobs_invoice", on_delete=models.SET_NULL, null=True,blank=True)
    # jobItem = models.ForeignKey(JobItems,on_delete=models.SET_NULL,null=True,verbose_name="Job Items", related_name="Job_Items",blank=True)
    status = models.CharField(choices=STATUS_CHOICE,default="Lab",max_length=200,null=True,blank=True)
    created_by = models.ForeignKey("user.User", related_name="Jobs_created_by", on_delete=models.SET_NULL, null=True,blank=True)
    created_on = models.DateTimeField(verbose_name="Created on", auto_now_add=True,null=True,blank=True)
    # is_approved = models.BooleanField(default=False,verbose_name="Is Active",blank=True)

    def __str__(self):
        return f'{self.client}'
