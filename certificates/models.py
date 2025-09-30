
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
from observation.models import *
from instrument.models import *
# Create your models here.


class Certificate(models.Model):


    choice_clarification = (
        ('mm', 'mm'),
        ('C', 'C'),
        ('Ω', 'Ω'),
        ('mΩ', 'mΩ'),
        ('KΩ', 'KΩ'),
        ('MΩ', 'MΩ'),
        ('A', 'A'),
        ('µA', 'µA'),
        ('mA', 'mA'),
        ('microns', 'microns'),
        ('kgcm3', 'kgcm3'),
        ('V', 'V'),
        ('mV', 'mV'),
        ('Hz', 'Hz'),
        ('KHz', 'Khz')

    )

    instrument_cert =models.ForeignKey(instrumentMaster,related_name="instrument_certificate",null=True, on_delete=models.SET_NULL,blank=True)
    # parameter = models.CharField(max_length=200, blank=True, choices=parameter_clarification, null=True)
    file_pdf = models.FileField(upload_to="Certificate", verbose_name="file_pdf", null=True, blank=True)
    created_on = models.DateTimeField(verbose_name="Certificate Created on", blank=True, null=True)

    def __str__(self):
        return str(self.instrument_cert)

class CertItem(models.Model):
    parameter_clarification = (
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
    choice_clarification = (
        ('mm', 'mm'),
        ('µF', 'µF'),
        ('nF', 'nF'),
        ('pF', 'pF'),
        ('F', 'F'),
        ('C', 'C'),
        ('Ω', 'Ω'),
        ('mΩ', 'mΩ'),
        ('KΩ', 'KΩ'),
        ('MΩ', 'MΩ'),
        ('A', 'A'),
        ('µA', 'µA'),
        ('mA', 'mA'),
        ('microns', 'microns'),
        ('kgcm3', 'kgcm3'),
        ('V', 'V'),
        ('mV', 'mV'),
        ('Hz', 'Hz'),
        ('KHz', 'Khz')
    )
    parameter = models.CharField(max_length=200, blank=True, choices=parameter_clarification, null=True)
    range = models.CharField(max_length=200, verbose_name="Range/Size", null=True)
    range_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
    value_std = models.CharField(verbose_name="Set Value On Standred", blank=True, null=True, max_length=30)
    value_std_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
    value_uuc = models.CharField(verbose_name="Measured Value on UUC", blank=True, null=True, max_length=30)
    value_uuc_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
    uncertain = models.CharField(verbose_name="Uncertainity", blank=True, null=True, max_length=30)

    instrumentCertificate = models.ForeignKey(Certificate, verbose_name="Instruments Certificate", null=True, on_delete=models.CASCADE,
                               related_name='instru_cert_item')
    frequency = models.CharField(max_length=200, verbose_name="Frequency", null=True, blank=True)
    frequency_unit = models.CharField(max_length=200, verbose_name="Frequency Unit", null=True, blank=True)

    def __str__(self):
        return str(self.instrumentCertificate) + " " +self.value_std








choice_clarification = (
        ('mm', 'mm'),
        ('C', 'C'),
        ('Ω', 'Ω'),
        ('mΩ', 'mΩ'),
        ('KΩ', 'KΩ'),
        ('MΩ', 'MΩ'),
        ('A', 'A'),
        ('mA', 'mA'),
        ('µA', 'µA'),
        ('µV', 'µV'),
        ('kgcm3', 'kgcm3'),
        ('V', 'V'),
        ('mV', 'mV'),
        ('Hz', 'Hz'),
        ('KHz', 'Khz'),
        ('µm', 'µm')
)

class dialGuageTester(models.Model):
    instrumentCertificate = models.ForeignKey(Certificate, verbose_name="Instruments Certificate", null=True,
                                              on_delete=models.CASCADE,
                                              related_name='dgt_instru_cert_item')
    nominal_reading = models.CharField(max_length=200, verbose_name="Nominal Reading", null=True, blank=True)
    nominal_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, default='µm' ,null=True)
    forward_error = models.CharField(max_length=200, verbose_name="Forward Error", null=True, blank=True)
    forward_error_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, default='µm', null=True)
    backward_error = models.CharField(max_length=200, verbose_name="Backward Error", null=True, blank=True)
    backward_error_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, default='µm', null=True)

    def __str__(self):
        return str(self.instrumentCertificate)





class WeigingBalanceCertificate(models.Model):
    wb_choice_clarification = (
        ('g', 'g'),
        ('mg', 'mg'),
        ('kg', 'kg')

    )
    wbmass_choice_clarification = (
        ('g', 'g'),
    )

    instrumentCertificate = models.ForeignKey(Certificate, verbose_name="Instruments Certificate", null=True,
                                              on_delete=models.CASCADE,
                                              related_name='wb_instru_cert_item')
    denomination = models.CharField(max_length=200, verbose_name="Denomination", null=True, blank=True)
    denomination_unit = models.CharField(max_length=200, blank=True, choices=wb_choice_clarification, default='g' ,null=True)
    mass_value = models.CharField(max_length=200, verbose_name="Mass Value", null=True, blank=True)
    mass_value_unit = models.CharField(max_length=200, blank=True, choices=wbmass_choice_clarification, default='g', null=True)
    uncertainity = models.CharField(max_length=200, verbose_name="Uncertainity", null=True, blank=True)
    uncertainity_unit = models.CharField(max_length=200, blank=True, choices=wb_choice_clarification, default='g', null=True)

    def __str__(self):
        return str(self.instrumentCertificate)


class WeightCertificate(models.Model):
    w_choice_clarification = (
        ('g', 'g'),
        ('mg', 'mg'),
        ('kg', 'kg')

    )
    wmass_choice_clarification = (
        ('g', 'g'),
    )

    instrumentCertificate = models.ForeignKey(Certificate, verbose_name="Instruments Certificate", null=True,
                                              on_delete=models.CASCADE,
                                              related_name='w_instru_cert_item')
    denomination = models.CharField(max_length=200, verbose_name="Denomination", null=True, blank=True)
    denomination_unit = models.CharField(max_length=200, blank=True, choices=w_choice_clarification, default='g' ,null=True)
    mass_value = models.CharField(max_length=200, verbose_name="Mass Value", null=True, blank=True)
    mass_value_unit = models.CharField(max_length=200, blank=True, choices=wmass_choice_clarification, default='g', null=True)
    uncertainity = models.CharField(max_length=200, verbose_name="Uncertainity", null=True, blank=True)
    uncertainity_unit = models.CharField(max_length=200, blank=True, choices=w_choice_clarification, default='g', null=True)

    def __str__(self):
        return str(self.instrumentCertificate)



class PressureCertificate(models.Model):
    pr_choice_clarification = (
        ('Pascal', 'Pascal'),
        ('bar', 'bar'),
        ('psi', 'psi')

    )


    instrumentCertificate = models.ForeignKey(Certificate, verbose_name="Instruments Certificate", null=True,
                                              on_delete=models.CASCADE,
                                              related_name='pr_instru_cert_item')
    uuc = models.CharField(max_length=200, verbose_name="Unit Under Calibration", null=True, blank=True)
    uuc_unit = models.CharField(max_length=200, blank=True, choices=pr_choice_clarification, default='bar', null=True)

    meanvalue = models.CharField(max_length=200, verbose_name="Mean Value", null=True, blank=True)
    meanvalue_unit = models.CharField(max_length=200, blank=True, choices=pr_choice_clarification, default='bar', null=True)

    error = models.CharField(max_length=200, verbose_name="Error", null=True, blank=True)
    zero_deviation = models.CharField(max_length=200, verbose_name="Zero Deviation", null=True, blank=True)

    repeatability = models.CharField(max_length=200, verbose_name="Repeatability", null=True, blank=True)
    reproduceability = models.CharField(max_length=200, verbose_name="Reproduceability", null=True, blank=True)
    hysteresis = models.CharField(max_length=200, verbose_name="Hysteresis", null=True, blank=True)
    uncertainity = models.CharField(max_length=200, verbose_name="Expanded Uncertainity", null=True, blank=True)

    def __str__(self):
        return str(self.instrumentCertificate)






class AccessoriesMasterCertificate(models.Model):

    choice_clarification = (
        ('mm', 'mm'),
        ('C', 'C'),
        ('Ω', 'Ω'),
        ('mΩ', 'mΩ'),
        ('KΩ', 'KΩ'),
        ('MΩ', 'MΩ'),
        ('A', 'A'),
        ('µA', 'µA'),
        ('mA', 'mA'),
        ('microns', 'microns'),
        ('kgcm3', 'kgcm3'),
        ('V', 'V'),
        ('mV', 'mV'),
        ('Hz', 'Hz'),
        ('KHz', 'Khz')

    )

    instrument_cert =models.ForeignKey("instrument.AccessoriesMaster", related_name="accessories_certificate", verbose_name="Accessories Master", null=True, on_delete=models.SET_NULL,blank=True)
    file_pdf = models.FileField(upload_to="Certificate", verbose_name="file_pdf", null=True, blank=True)
    created_on = models.DateTimeField(verbose_name="Certificate Created on", blank=True, null=True)

    def __str__(self):
        return str(self.instrument_cert)


class etAccessoriesMasterItem(models.Model):
    parameter_clarification = (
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
    choice_clarification = (
        ('mm', 'mm'),
        ('µF', 'µF'),
        ('nF', 'nF'),
        ('pF', 'pF'),
        ('F', 'F'),
        ('C', 'C'),
        ('Ω', 'Ω'),
        ('mΩ', 'mΩ'),
        ('KΩ', 'KΩ'),
        ('MΩ', 'MΩ'),
        ('A', 'A'),
        ('µA', 'µA'),
        ('mA', 'mA'),
        ('microns', 'microns'),
        ('kgcm3', 'kgcm3'),
        ('V', 'V'),
        ('mV', 'mV'),
        ('Hz', 'Hz'),
        ('KHz', 'Khz')
    )
    parameter = models.CharField(max_length=200, blank=True, choices=parameter_clarification, null=True)
    value_uuc = models.CharField(verbose_name="Measured Value on UUC", blank=True, null=True, max_length=30)
    value_uuc_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
    value_std = models.CharField(verbose_name="Set Value On Standred", blank=True, null=True, max_length=30)
    value_std_unit = models.CharField(max_length=200, blank=True, choices=choice_clarification, null=True)
    error = models.CharField(verbose_name="error", blank=True, null=True, max_length=30)

    accessoriesCertificate = models.ForeignKey(AccessoriesMasterCertificate, verbose_name="Accessories Instruments Certificate", null=True, on_delete=models.CASCADE,
                               related_name='accessories_cert_item')
    frequency = models.CharField(max_length=200, verbose_name="Frequency", null=True, blank=True)
    frequency_unit = models.CharField(max_length=200, verbose_name="Frequency Unit", null=True, blank=True)

    def __str__(self):
        return str(self.accessoriesCertificate) + " " +self.value_uuc