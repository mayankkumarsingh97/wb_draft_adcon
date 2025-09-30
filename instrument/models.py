from django.db import models
import datetime
# Create your models here.
from phonenumber_field.modelfields import PhoneNumberField

from django.utils.translation import ugettext_lazy as _
from common.utils import *

import calendar
from django.utils.text import slugify
import datetime
from num2words import num2words
from contacts.models import *
from opportunity.models import *
from leads.models import *
from accounts.models import *
from user.models import *
import datetime
from django.utils import timezone
from user.models import User
# Create your models here.


class instrumentMaster(models.Model):
    choice_type = (
    ('Standard Instrument', 'Standard Instrument'),
    ('Master Instrument', 'Master Instrument'))

    type = models.CharField(choices=choice_type, default="Standard Instrument", max_length=200, null=True)

    choice_clarification=(
       ('RPM', 'RPM'),
       ('Dimension', 'Dimension'),
        ('Thermal', 'Thermal'),
       ('Time_Energy', 'Time_Energy'),
       ('Pressure', 'Pressure'),
       ('Electro_Technical', 'Electro_Technical'),
       ('Volumetric', 'Volumetric'),
        ('Weight', 'Weight'),
        ('Weighing_Balance', 'Weighing_Balance'),
        )

    uncertain_unit = (
        ('Pascal', 'Pascal'),
        ('bar', 'bar'),
        ('psi', 'psi'),
        ('mm', 'mm'),
        ('µm', 'µm'),
        ('µV', 'µV'),
        ('mV', 'mV'),
        ('V', 'V'),
        ('µA', 'µA'),
        ('mA', 'mA'),
        ('A', 'A'),
    )

    blueprint = models.ForeignKey("instrument.instrumentMaster", related_name='i_blueprint', null=True, blank=True, on_delete=models.SET_NULL)
    units = models.CharField(max_length=200,blank=True,choices=choice_clarification,default="Unit",null=True)
    clarification =models.CharField(max_length=200,blank=True,choices=choice_clarification,default="Mechanical Instrument",null=True)
    instrument_name= models.CharField(max_length=200,verbose_name="Name of Instrument", null=True)
    size = models.CharField(max_length=200,verbose_name="Range/Size" , null= True)
    lc_resolution = models.CharField(max_length=200,verbose_name="L.C/Resolution" , null= True)
    make = models.CharField(max_length=200,verbose_name="Make & Model", null=True)
    serial_no = models.CharField(max_length=200,verbose_name="Serial No.", null=True)
    id_mark = models.CharField(max_length=200,verbose_name="ID Mark", null=True)
    calibrated_by = models.CharField(max_length=200,verbose_name="Calibrated By", null=True, default="None")
    coefficient_i = models.ForeignKey("instrument.MaterialMaster", on_delete=models.SET_NULL,verbose_name="Material",related_name="material_master",blank=True,null=True)
    cert_no = models.CharField(max_length=200,verbose_name="cert_no",blank=True, null=True)
    calibration_date = models.DateField(default=timezone.now,blank=True,verbose_name="Date of Calibration")
    calibration_due_date = models.DateField(default=timezone.now,blank=True,verbose_name="Due Date of Calibration")
    uncertainty = models.CharField(max_length=200, verbose_name="Specified Uncertainty", blank=True, null=True)
    uncertainty_unit = models.CharField(max_length=200,blank=True,choices=uncertain_unit,default="µm",null=True)
    accuracy = models.CharField(max_length=200, verbose_name="Specified Accuracy", blank=True, null=True)
    drift_of_the_master = models.CharField(max_length=200, verbose_name="Drift of the Master", blank=True, null=True)
    correction_coefficient_vt = models.CharField(max_length=200, verbose_name="Biogancy Correction Coefficient Vt", blank=True, null=True)
    correction_coefficient_vr = models.CharField(max_length=200, verbose_name="Biogancy Correction Coefficient Vr", blank=True, null=True)
    eccentricity = models.CharField(max_length=200, verbose_name="eccentricity", blank=True, null=True)
    drift_of_master = models.CharField(max_length=200, verbose_name="Drift of Master", blank=True, null=True)

    checked_in_date = models.DateField(default=datetime.date.today(),blank=True)

    def __str__(self):
        return f'{self.instrument_name}'




class AccessoriesMaster(models.Model):
    choice_clarification=(('RPM', 'RPM'),
       ('Dimension', 'Dimension'),
        ('Thermal', 'Thermal'),
       ('Time_Energy', 'Time_Energy'),
       ('Pressure', 'Pressure'),
       ('Electro_Technical', 'Electro_Technical'),
       ('Volumetric', 'Volumetric'),
        ('Weight', 'Weight'),
        ('Weighing_Balance', 'Weighing_Balance'),
    )
    units = models.CharField(max_length=200,blank=True,choices=choice_clarification,default="Unit",null=True)
    parameter_clarification=(
       ('DC Voltage', 'DC Voltage'),
       ('AC-Voltage', 'AC-Voltage'),
       ('Resistance', 'Resistance'),
       ('DC Current', 'DC Current'),
       ('AC-Current', 'AC-Current'),
        ('Frequency', 'frequency'),
       ('Time', 'Time'),
       ('Power', 'Power'),
       ('Power_Factor', 'Power_Factor'),
       ('Capacitance', 'Capacitance'),
    )
    parameter =models.CharField(max_length=200,blank=True,choices=parameter_clarification,default="Mechanical Instrument",null=True)
    instrument_name= models.CharField(max_length=200,verbose_name="Name of Accessory", null=True)
    no_of_turns = models.CharField(max_length=200, verbose_name="No of Turns", blank=True, null=True)
    size = models.CharField(max_length=200,verbose_name="Range/Size" , null= True)
    lc_resolution = models.CharField(max_length=200,verbose_name="L.C/Resolution" , null= True)
    make = models.CharField(max_length=200,verbose_name="Make & Model", null=True)
    serial_no = models.CharField(max_length=200,verbose_name="Serial No.", null=True)
    id_mark = models.CharField(max_length=200,verbose_name="ID Mark", null=True)
    calibrated_by = models.CharField(max_length=200,verbose_name="Calibrated By", null=True)
    cert_no = models.CharField(max_length=200,verbose_name="cert_no",blank=True, null=True)
    calibration_date = models.DateField(default=timezone.now,blank=True,verbose_name="Date of Calibration")
    calibration_due_date = models.DateField(default=timezone.now,blank=True,verbose_name="Due Date of Calibration")
    uncertainty_access = models.CharField(verbose_name="Uncertainty of temperature recorder", blank=True, null=True, max_length=255)
    accuracy = models.CharField(max_length=200, verbose_name="Specified Accuracy", blank=True, null=True)

    def __str__(self):
        return f'{self.instrument_name}'




choice_clarification=(
   ('mm', 'mm'),
   ('C', 'C'),
   ('Ω', 'Ω'),
   ('mΩ', 'mΩ'),
   ('KΩ', 'KΩ'),
   ('MΩ','MΩ'),
   ('A', 'A'),
    ('microns', 'microns'),
    ('kgcm3', 'kgcm3'),
    ('V', 'V'),
    ('mV', 'mV'),
    ('Hz', 'Hz'),
    ('KHz', 'Khz')
)

class etMasterDetail(models.Model):
    type_clarification=(
       ('DC Voltage', 'DC Voltage'),
       ('AC-Voltage', 'AC-Voltage'),
       ('Resistance', 'Resistance'),
       ('DC Current', 'DC Current'),
       ('AC Current', 'AC Current'),
        ('Frequency', 'frequency'),
       ('Time', 'Time'),
       ('Power', 'Power'),
       ('Power_Factor', 'Power_Factor'),
       ('Capacitance', 'Capacitance'),
        # ('Weight', 'Weight'),
        # ('Weighing_Balance', 'Weighing_Balance'),

    )

    instrument = models.ForeignKey(instrumentMaster, related_name="et_master_detail", on_delete=models.SET_NULL,blank=True,null=True)

    category = models.CharField(max_length=200,verbose_name="Category",choices=type_clarification, null=True)
    type = models.CharField(max_length=200,verbose_name="Type", null=True, blank=True)
    info = models.CharField(max_length=200,verbose_name="Info",choices=choice_clarification, null=True, blank=True)
    frequency = models.CharField(max_length=200,verbose_name="Frequency", null=True, blank=True)
    # start = models.CharField(max_length=200,verbose_name="Starting Range", null=True)
    # end = models.CharField(max_length=200,verbose_name="Ending range", null=True)

    unit = models.CharField(max_length=200,verbose_name="Unit of range",choices=choice_clarification, null=True)
    uncertainty = models.CharField(max_length=200,verbose_name="Specified Uncertainty",blank=True, null=True)
    unit = models.CharField(max_length=200,verbose_name="Unit of Uncertainty",blank=True, choices=choice_clarification,null=True)
    accuracy = models.CharField(max_length=200,verbose_name="Specified Accuracy",blank=True, null=True)
    # unit_of_accuracy = models.CharField(max_length=200,verbose_name="Unit Of Accuracy",blank=True, choices=choice_clarification,null=True)
    def __str__(self):
        return f'{self.type}'


class etAccessoryDetail(models.Model):
    type_clarification=(
       ('DC Voltage', 'DC Voltage'),
       ('AC-Voltage', 'AC-Voltage'),
       ('Resistance', 'Resistance'),
       ('DC Current', 'DC Current'),
       ('AC Current', 'AC Current'),
        ('Frequency', 'frequency'),
       ('Time', 'Time'),
       ('Power', 'Power'),
       ('Power_Factor', 'Power_Factor'),
       ('Capacitance', 'Capacitance'),
        # ('Weight', 'Weight'),
        # ('Weighing_Balance', 'Weighing_Balance'),

    )

    instrument = models.ForeignKey(AccessoriesMaster, related_name="et_accessory_detail", on_delete=models.SET_NULL,blank=True,null=True)

    category = models.CharField(max_length=200,verbose_name="Category",choices=type_clarification, null=True)
    type = models.CharField(max_length=200,verbose_name="Type", null=True, blank=True)
    info = models.CharField(max_length=200,verbose_name="Info",choices=choice_clarification, null=True, blank=True)
    frequency = models.CharField(max_length=200,verbose_name="Frequency", null=True, blank=True)
    # start = models.CharField(max_length=200,verbose_name="Starting Range", null=True)
    # end = models.CharField(max_length=200,verbose_name="Ending range", null=True)

    unit = models.CharField(max_length=200,verbose_name="Unit of range",choices=choice_clarification, null=True)
    uncertainty = models.CharField(max_length=200,verbose_name="Specified Uncertainty",blank=True, null=True)
    unit = models.CharField(max_length=200,verbose_name="Unit of Uncertainty",blank=True, choices=choice_clarification,null=True)
    accuracy = models.CharField(max_length=200,verbose_name="Specified Accuracy",blank=True, null=True)
    # unit_of_accuracy = models.CharField(max_length=200,verbose_name="Unit Of Accuracy",blank=True, choices=choice_clarification,null=True)
    def __str__(self):
        return f'{self.type}'



class InstrumentalDetail(models.Model):
    job_no = models.CharField(max_length=200,verbose_name="Job No.", null=True)
    instrument = models.CharField(max_length=200,verbose_name="Instruments Name" , null= True)
    make_model = models.CharField(max_length=200,verbose_name="Make/Model" , null= True)
    mfrno = models.CharField(max_length=200,verbose_name="Mfr. No.", null=True)
    partyID = models.CharField(max_length=200,verbose_name="Party ID", null=True)
    ranged = models.CharField(max_length=200,verbose_name="Range", null=True)
    resolution = models.CharField(max_length=200,verbose_name="Resultion/Least Count", null=True)
    accuracy = models.CharField(max_length=200,verbose_name="Accuracy/Specification",blank=True, null=True)
    qty = models.CharField(max_length=200,verbose_name="Qty",blank=True, null=True)
    charges = models.CharField(max_length=200,verbose_name="Charges",blank=True, null=True)
    total = models.CharField(max_length=200,verbose_name="Total",blank=True, null=True)
    accessaries = models.CharField(max_length=200,verbose_name="Accessaries Detail",blank=True, null=True)

    def __str__(self):
        return f'{self.job_no}'

    @property
    def get_total(self):
        total=self.qty*self.charges
        return total






class etMasterFormula(models.Model):
    instrument = models.ForeignKey(instrumentMaster, related_name="et_master_formula", on_delete=models.SET_NULL,blank=True,null=True)
    is_active = models.BooleanField(default=True)



class etRangeCalculation(models.Model):
    instrument = models.ForeignKey(etMasterFormula, related_name="et_range", on_delete=models.SET_NULL,blank=True,null=True)
    unit = models.CharField(max_length=200,verbose_name="Unit of range",choices=choice_clarification, null=True)
    start = models.CharField(max_length=200,verbose_name="Starting Range", null=True)
    end = models.CharField(max_length=200,verbose_name="Ending range", null=True)
    ppm_output = models.CharField(max_length=200,verbose_name="PPM of Output", null=True)
    uV = models.CharField(max_length=200,verbose_name="˜in µV", null=True)

    def get_uncertainty(self):
        abc = self.ppm_output


# From here models added by, shiva
class maintenanceRecord(models.Model):
    details_of_work_done = models.CharField(max_length=200, null=True)
    date = models.DateField(default=timezone.now, blank=True, verbose_name="Maintenance Record On Date")
    valid_upto = models.DateField(default=timezone.now, blank=True)
    sign = models.ImageField(upload_to='customerSign/', blank=True, null=True, verbose_name="Signature")

    def __str__(self):
        return f'{self.details_of_work_done}'


class calibrationRecord(models.Model):
    Acceptance_Criteria = (
        ('Yes', 'Yes'),
        ('No', 'No'),

    )
    calibration_certificate_no = models.CharField(max_length=200, verbose_name="Calibration Certificate No.", null=True)
    date_of_calibration = models.DateField(default=timezone.now, blank=True, verbose_name="Maintenance Record On Date")
    calibration_valid_upto = models.DateField(default=timezone.now, blank=True)
    calibrated_by = models.ForeignKey("user.User", related_name="Equipment_calibrated_by", on_delete=models.SET_NULL,
                                    null=True, blank=True)
    acceptance_criteria_matched = models.CharField(max_length=200, choices=Acceptance_Criteria, null=True)
    date_in_place_at_service = models.DateField(default=timezone.now, blank=True)
    approved_by = models.ForeignKey("user.User", related_name="Calibration_approved_by", on_delete=models.SET_NULL,
                                      null=True, blank=True)


    def __str__(self):
        return f'{self.calibration_certificate_no}'

    # class Meta:
    #     ordering = ["-id"]




class equipmentLogbook(models.Model):
    Operational_Manual = (
        ('Available', 'Available'),
        ('Not Available', 'Not Available'),

    )
    instrument_name = models.ForeignKey(instrumentMaster, on_delete=models.SET_NULL, null=True, blank=True)
    # equipment_name = models.CharField(max_length=200, null=True)
    # date_of_purchase = models.DateField(default=timezone.now, blank=True, verbose_name="Date of Purchase")
    # mfrs_sr_no = models.CharField(max_length=200, null=True)
    date_of_placement_in_service = models.DateField(default=timezone.now, blank=True)
    # make = models.CharField(max_length=200, null=True)
    condition = models.CharField(max_length=200, null=True)
    operational_manual = models.CharField(max_length=200, choices=Operational_Manual, null=True)
    # identification_no = models.CharField(max_length=200, verbose_name="Identification No.", null=True)
    # size = models.CharField(max_length=200, verbose_name="Range/Size", null=True)
    location = models.CharField(max_length=200, null=True)
    name_of_service_agency = models.CharField(max_length=200, verbose_name="Name Of Service Agency", null=True)
    contact_person = models.CharField(max_length=200, null=True)
    contact_no = models.CharField(max_length=200, null=True, verbose_name="Contact No.")
    acceptance_criteria = models.TextField(blank=True, null=True)
    calibration_record = models.ManyToManyField(calibrationRecord, null=True, blank=True)
    maintenance_record = models.ManyToManyField(maintenanceRecord, null=True, blank=True)

    def __str__(self):
        return f'{self.instrument_name}'


# From here to start Internal Audit Plan, by shiva

def year_choices():
    return [(r, r) for r in range(1984, datetime.date.today().year+1)]


def current_year():
    return datetime.date.today().year

MONTH_CHOICES = [(str(i), calendar.month_name[i]) for i in range(1,13)]

YEAR_CHOICES = [(r, r) for r in range(1984, datetime.date.today().year+1)]


class InternalAuditPlanItem(models.Model):
    month = models.CharField(max_length=9, choices=MONTH_CHOICES, default='1')
    plan_date_of_audit = models.DateField(default=timezone.now, blank=True, verbose_name="Plan Date of Audit")
    actual_date_of_audit = models.DateField(default=timezone.now, blank=True, verbose_name="Actual Date Of Audit")

    def __str__(self):
        return f'{self.month}'


class InternalAuditPlan(models.Model):
    audit_no = models.CharField(max_length=200, null=True)
    year = models.IntegerField(_('year'), choices=YEAR_CHOICES, default=datetime.date.today().year)
    quality_manager = models.ForeignKey("user.User", related_name="quality_manager", on_delete=models.SET_NULL,
                                      null=True, blank=True)
    prepared_by = models.ForeignKey("user.User", related_name="prepared_by", on_delete=models.SET_NULL,
                                        null=True, blank=True)
    audit_item = models.ManyToManyField(InternalAuditPlanItem, related_name="audit_items", null=True, blank=True)

    def __str__(self):
        return f'{self.audit_no}'


class InternalAuditSignatureAndName(models.Model):
     auditeesign = models.ImageField(upload_to='customerSign/', blank=True, null=True, verbose_name="Auditee Signature")
     auditeesigndate = models.DateField(default=timezone.now, blank=True, verbose_name="Auditee Sign Date")
     date_of_completion = models.DateField(default=timezone.now, blank=True, verbose_name="Date Of Completion")
     auditee = models.ForeignKey("user.User", related_name='audite', null=True, blank=True, on_delete=models.SET_NULL)
     auditorsign = models.ImageField(upload_to='customerSign/', blank=True, null=True, verbose_name="Auditor Signature")
     auditorsigndate = models.DateField(default=timezone.now, blank=True, verbose_name="Auditor Sign Date")
     auditor = models.ForeignKey("user.User", verbose_name="Auditor", null=True, blank=True, on_delete=models.SET_NULL)

     def __str__(self):
        return f'{self.auditor}'


class InternalAuditNonConformity(models.Model):
    date_of_audit = models.DateField(default=timezone.now, blank=True, verbose_name="Date Of Audit")
    audit_no = models.ForeignKey(InternalAuditPlan, related_name="audit_items", verbose_name="Audit No.", on_delete=models.SET_NULL, null=True, blank=True)
    department = models.CharField(max_length=200, null=True, blank=True)
    area = models.CharField(max_length=200, null=True, blank=True)
    auditor = models.ForeignKey("user.User", related_name="auditor", on_delete=models.SET_NULL, null=True, blank=True)
    auditee = models.ForeignKey("user.User", related_name="auditee", null=True, blank=True, on_delete=models.SET_NULL)
    nonconformence_clause_no = models.CharField(max_length=200, null=True, blank=True)
    nonconformity_observed = models.ForeignKey(InternalAuditSignatureAndName, related_name='nonconformity_observed', on_delete=models.SET_NULL, null=True, blank=True)
    agreedcorrective_action = models.ForeignKey(InternalAuditSignatureAndName, related_name='agreedcorrective_action', on_delete=models.SET_NULL, null=True, blank=True)
    actualcorrectiveaction_taken = models.ForeignKey(InternalAuditSignatureAndName, related_name='actualcorrectiveaction_taken', on_delete=models.SET_NULL, null=True, blank=True)
    verificationofaction_taken = models.ForeignKey(InternalAuditSignatureAndName, related_name='verificationofaction_taken', on_delete=models.SET_NULL, null=True, blank=True)
    prepared_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f'{self.audit_no}'


class InternalAuditObservationRecordItems(models.Model):
    srno = models.CharField(max_length=100, null=True, blank=True)
    onservation = models.CharField(max_length=200, null=True, blank=True)
    remarks = models.CharField(max_length=200, null=True, blank=True)

    def __str__(self):
        return self.onservation


class InternalAuditObservationRecord(models.Model):
    audit_no = models.ForeignKey(InternalAuditPlan, related_name="internal_obs_audit_no", blank=True, null=True, on_delete=models.SET_NULL)
    area_of_audit = models.CharField(max_length=200, null=True)
    auditor_name = models.ForeignKey("user.User", related_name="auditor_name", blank=True, null=True, on_delete=models.SET_NULL)
    auditee = models.ForeignKey("user.User", blank=True, null=True, on_delete=models.SET_NULL)
    date_of_audit = models.DateField(default=timezone.now, blank=True)
    internal_auditobs_items = models.ManyToManyField(InternalAuditObservationRecordItems, null=True, blank=True)
    name_and_sign = models.ForeignKey(InternalAuditSignatureAndName, null=True, blank=True, on_delete=models.SET_NULL)
    prepared_by = models.ForeignKey("user.User", related_name="preparedby",on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f'{self.audit_no}'


class AuditSummaryItem(models.Model):
    nc_no = models.CharField(max_length=100, blank=True, null=True)
    clause_no = models.CharField(max_length=100, blank=True, null=True)
    nonconformence_details = models.CharField(max_length=100, blank=True, null=True)
    action_decided = models.CharField(max_length=100, blank=True, null=True)
    actualdateof_completion = models.DateField(default=timezone.now, blank=True, verbose_name="Actual date of completion of action")
    remarks = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f'{self.clause_no}'


class AuditSummaryReport(models.Model):
    audit_no = models.ForeignKey(InternalAuditNonConformity, blank=True, null=True, on_delete=models.SET_NULL)
    auditsummary_items = models.ManyToManyField(AuditSummaryItem, related_name='auditsummary_items', null=True, blank=True)
    prepared_by = models.ForeignKey("user.User", on_delete=models.SET_NULL, null=True, blank=True)
    quality_manager = models.ForeignKey("user.User", related_name="qualitymanager", on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f'{self.audit_no}'

class MaterialMaster(models.Model):
    material_Choice = (
        ('Tungstun Carbide', 'Tungstun Carbide'),
        ('Steel', 'Steel'),

    )
    material_type = models.CharField(max_length=200, choices=material_Choice, null=True)
    linear_coeff = models.CharField(max_length=200,verbose_name="Coefficient of thermal expansion", null=True)

    def __str__(self):
        return f'{self.material_type}'



# class calibrationInstrCertificate(models.Model):
#     parameter_clarification = (
#         ('DC Voltage', 'DC Voltage'),
#         ('AC-Voltage', 'AC-Voltage'),
#         ('Resistance', 'Resistance'),
#         ('DC Current', 'DC Current'),
#         ('AC-Current', 'AC-Current'),
#         ('Frequency', 'frequency'),
#         ('Time', 'Time'),
#         ('Power', 'Power'),
#         ('Power_Factor', 'Power_Factor'),
#         ('Capacitance', 'Capacitance'),
#     )
#
#     choice_clarification = (
#         ('mm', 'mm'),
#         ('C', 'C'),
#         ('Ω', 'Ω'),
#         ('mΩ', 'mΩ'),
#         ('KΩ', 'KΩ'),
#         ('MΩ', 'MΩ'),
#         ('A', 'A'),
#         ('mA', 'mA'),
#         ('microns', 'microns'),
#         ('kgcm3', 'kgcm3'),
#         ('V', 'V'),
#         ('mV', 'mV'),
#         ('Hz', 'Hz'),
#         ('KHz', 'Khz')
#
#     )
#
#     instrument_name = models.ForeignKey(instrumentMaster, related_name="instrument_certificate", on_delete=models.SET_NULL,blank=True,null=True)
#     parameter = models.CharField(max_length=200, blank=True, choices=parameter_clarification, null=True)
#     range = models.CharField(max_length=200, verbose_name="Range/Size", null=True)
#     range_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
#     frequency = models.CharField(max_length=200, verbose_name="Frequency", null=True, blank=True)
#     frequency_unit = models.CharField(max_length=200, verbose_name="Frequency", null=True, blank=True)
#
#     def __str__(self):
#         return str(self.instrument_name) + " " + self.range + " " + self.range_unit

# class instrumentsCertItem(models.Model):
#     choice_clarification = (
#         ('mm', 'mm'),
#         ('C', 'C'),
#         ('Ω', 'Ω'),
#         ('mΩ', 'mΩ'),
#         ('KΩ', 'KΩ'),
#         ('MΩ', 'MΩ'),
#         ('A', 'A'),
#         ('mA', 'mA'),
#         ('microns', 'microns'),
#         ('kgcm3', 'kgcm3'),
#         ('V', 'V'),
#         ('mV', 'mV'),
#         ('Hz', 'Hz'),
#         ('KHz', 'Khz')
#
#     )
#     value_std = models.CharField(verbose_name="Set Value On Standred", blank=True, null=True, max_length=30)
#     value_std_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
#     value_uuc = models.CharField(verbose_name="Measured Value on UUC", blank=True, null=True, max_length=30)
#     value_uuc_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
#     uncertain = models.CharField(verbose_name="Measured Value on UUC", blank=True, null=True, max_length=30)
#     instrumentCertificate = models.ForeignKey(calibrationInstrCertificate, verbose_name="Instruments Certificate", null=True, on_delete=models.CASCADE,
#                                related_name='instru_cert_item')
#
#     def __str__(self):
#         return str(self.instrumentCertificate) + " " +self.value_std