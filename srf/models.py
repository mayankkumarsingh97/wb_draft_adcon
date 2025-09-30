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
from common.utils import *
from teams.models import Teams
from django.utils import timezone
# Create your models here.
import datetime

STATUS_CHOICE = (
    ("New", "New"),
    ("Assigned", "Assigned"),
    ("Pending", "Pending"),
    ("Closed", "Closed"),
    ("Rejected", "Rejected"),
    # ("Duplicate", "Duplicate"),
)


class ServiceRequirement(models.Model):

    decision_rule=(
       ('APPLICABLE', 'APPLICABLE'),
       ('NOT APPLICABLE', 'NOT APPLICABLE'),

    )

    validity_of_calibration_const = (
       ('3_month', '3 Months'),
       ('6_month', '6 Months'),
       ('1_year', '1 Year'),
       ('2_year', '2 Year'),

    )
    reviewed_By = (
       ('Technical Manager', 'Technical Manager'),
       ('Quality Manager', 'Quality Manager'),
       ('Admin', ' Admin'),


    )

    status = models.CharField(max_length=200,blank=True,null=True,choices=STATUS_CHOICE,verbose_name="Status")
    location = models.CharField(max_length=200, blank=True, null=True)
    priorities = models.CharField(default='Normal', max_length=200,blank=True,null=True,choices=PRIORITY_CHOICE,verbose_name="Priority Status")
    # job = models.ForeignKey("home.Jobs", related_name="jobSRF", on_delete=models.SET_NULL,blank=True,null=True)
    srfno = models.CharField(max_length=200,verbose_name="S.R.F. No.", null=True)

    applied_date = models.DateField(default=timezone.now,blank=True,verbose_name="Applied Date")
    customer_ref = models.CharField(max_length=200,blank=True,verbose_name="Customer Ref", null=True)
    cust_date = models.DateField(default=timezone.now,blank=True,null=True,verbose_name="Date")
    customer = models.ForeignKey("accounts.Account",verbose_name="Customer",blank=True, on_delete=models.SET_NULL,null=True, related_name="SRFcustomer")
    # customer_name = models.CharField(max_length=200,verbose_name="Customer's Name M/s", null=True)
    # adderess = models.CharField(max_length=600,verbose_name="Address", null=True)
    # contact_no = models.CharField(max_length=200,blank=True,verbose_name="Contact Number", null=True)

    contact = models.ForeignKey("contacts.Contact",related_name="srf_contact",verbose_name="Contact", blank=True, null=True, on_delete=models.SET_NULL)
    contact_name = models.CharField(
        pgettext_lazy("Name of Contact", "Contact Name"), max_length=120, null=True
    )

    instrument = models.ManyToManyField("srf.SRFItem",verbose_name="Instruments Detail", related_name='srfIt',blank=True)
    decision_rule = models.CharField(max_length=200,blank=True,null=True,choices=decision_rule,verbose_name="Statement Of Conformity")
    validity_of_calibration = models.CharField(max_length=200,blank=True,null=True,choices=validity_of_calibration_const,verbose_name="Validity of Calibration")
    # uuc = models.ManyToManyField(UUCMaster,verbose_name="UUC Detail",blank=True,related_name="srf_UUC")

    # special =  models.CharField(max_length=500,blank=True,verbose_name="Special Instructions", null=True)
    special_instructions =  models.CharField(max_length=500,blank=True,verbose_name="Special Instructions", null=True)
    # customer_sign = models.ImageField(upload_to='customerSign/',blank=True,null=True,verbose_name="Customer Signature")
    expected_date = models.DateField(default=timezone.now,blank=True,verbose_name="Expected Date of Delivery")
    starting_date = models.DateField(default=timezone.now,blank=True,verbose_name="Starting Date")
    end_date = models.DateField(default=timezone.now,blank=True,verbose_name="End Date")
    billNo = models.CharField(max_length=100,verbose_name="Bill No",blank=True,null=True)
    bill_date = models.DateField(default=timezone.now,blank=True,verbose_name="Bill Date")
    signature = models.ForeignKey("srf.Signature", on_delete=models.SET_NULL,verbose_name="Signature",related_name="sign",blank=True,null=True)
    preparedBy = models.ForeignKey("teams.Teams", on_delete=models.SET_NULL,verbose_name="Certificate Prepared by",related_name="preparedBy",blank=True,null=True)
    checkedBy = models.ForeignKey("teams.Teams", on_delete=models.SET_NULL,verbose_name="Checked by",related_name="checkedBy",blank=True,null=True)
    receivedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Received by",related_name="receivedBy",blank=True,null=True)
    reviewedBy = models.ForeignKey("teams.Teams", on_delete=models.SET_NULL,verbose_name="Reviewed by",related_name="reviewedBy",blank=True,null=True)
    created_by = models.ForeignKey(
        "user.User", related_name="created_by", on_delete=models.SET_NULL, null=True
    )
    created_on = models.DateTimeField(verbose_name="Created on", default=timezone.now)
    is_complete = models.BooleanField(default=False)
    assigned_to = models.ManyToManyField("user.User", verbose_name="Work assigned to",related_name="assigned_srf",blank=True)
    reviewed_By = models.CharField(max_length=200,blank=True,null=True,choices=reviewed_By,verbose_name="Reviewed By")
    def get_srf(self):
        abc = srfPrefix(self.id)
        print(abc)
        return (abc)

    def __str__(self):
        return f'{self.srfno}'
    #


    def is_observed(self):
        ned = True
        for item in self.instrument.all():
            if item.is_observed == False:
                ned = False
        return ned



class SRFItem(models.Model):
    job_no = models.CharField(max_length=200,verbose_name="Job No.", null=True)
    make_model = models.CharField(max_length=200,verbose_name="Make/Model.",blank=True, null=True)
    instrument = models.ForeignKey("uuc.UUCMaster",verbose_name="Instrument Under Calibration", related_name="srfInstrument", on_delete=models.CASCADE, null=True, blank=True)
    mfrno = models.CharField(max_length=200,verbose_name="Mfr. No.", null=True)
    range = models.CharField(max_length=200,verbose_name="Range", null=True)
    least_count = models.CharField(max_length=200,verbose_name="Least Count", null=True)
    partyID = models.CharField(max_length=200,verbose_name="Party ID", null=True)
    accuracy = models.CharField(max_length=200,verbose_name="Accuracy", null=True)
    charges = models.CharField(max_length=200,verbose_name="Charges",blank=True, null=True)
    accessories = models.CharField(max_length=200,verbose_name="Accessaries Detail",blank=True, null=True)
    is_observed = models.BooleanField(default=False)

    def __str__(self):
        return f'{self.job_no}'

class Signature(models.Model):
    name = models.CharField(max_length=200,verbose_name="Name")
    signature = models.FileField(max_length=500,null=True, verbose_name="Signature")


    def __str__(self):
        return f'{self.name}'
