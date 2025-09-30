from django.db import models
from user.models import User
from uuc.models import *
from srf.models import *
from certificates.models import *

from accounts.models import *
from observation.models import *

import math
from .utils import etItemUncertainty

from accounts.models import *
from observation.models import *
from .utils import stdev
from uncertanity.models import etAccessorySpecification

from uuc.models import *
import math
import statistics
from .utils import WeighingItemUncertainty, WeightItemUncertainty, etItemUncertainty

from django.db.models.signals import post_save
from django.dispatch import receiver


choice_clarification=(
   ('mm', 'mm'),
   ('C', 'C'),
    ('microns', 'microns'),
    ('kg/cm3', 'kgcm3')


)




# Create your models here.
class Observation(models.Model):
    cal_observation_number = models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    parent_srf = models.ForeignKey("srf.SRFItem", related_name="obs_service", on_delete=models.SET_NULL,blank=True,null=True)
    # pages_no = models.CharField(verbose_name="Number of Pages", blank=True, null=True, max_length=255)
    uucForCalibration = models.ForeignKey("uuc.UUCMaster", related_name="uucObservation", on_delete=models.SET_NULL,blank=True,null=True)
    # job = models.ForeignKey("home.Jobs", related_name="job", on_delete=models.SET_NULL,blank=True,null=True)
    # jobitems = models.ForeignKey("home.JobItems", related_name="jobitems", blank=True, null=True, on_delete=models.SET_NULL)
    # equipment = models.ForeignKey("home.instrumentMaster", related_name="Equipment_Master", blank=True, null=True, on_delete=models.SET_NULL)
    # obs_table = models.ManyToManyField(observationtable, blank=True, null=True, related_name="observation_table")
    location = models.CharField(verbose_name="Location", blank=True, null=True, max_length=255)
    calibration_performed_at = models.CharField(verbose_name="Calibration Performed At", blank=True, null=True, max_length=255)
    calibrated_on = models.DateField(verbose_name="Calibrated On", blank=True, null=True,default=datetime.date.today)
    # accuracy = models.CharField(verbose_name="Acccuracy/ Class", blank=True, null=True, max_length=255)
    due_date = models.DateField(verbose_name="Suggested Due date", blank=True, null=True,default=datetime.date.today)
    units = models.CharField(max_length=200,blank=True,choices=choice_clarification,default="Unit",null=True)

    # ref_standard = models.CharField(verbose_name="Ref Sandard", blank=True, null=True, max_length=255)
    # environmental_condition = models.CharField(verbose_name="Environmental Condition", blank=True, null=True, max_length=255)
    calibrated_by = models.ForeignKey("user.User", related_name="observation_calibrated_by", on_delete=models.SET_NULL, blank=True, null=True)
    checked_by = models.ForeignKey("user.User", related_name="observation_checked_by", on_delete=models.SET_NULL, blank=True, null=True)
    # observation_details= models.FileField(max_length=800,upload_to="media/",null=True)
    # observation_bugdet= models.FileField(max_length=800,upload_to="media/",null=True)
    # certificate= models.FileField(max_length=800,upload_to="media/",null=True)
    is_saves = models.BooleanField(default=False, verbose_name="Observation Save", blank=True)
    submit = models.BooleanField(default=False, verbose_name="Observation Submit", blank=True)
    rejected= models.BooleanField(default=False, verbose_name="Observation Rejected", blank=True)
    approved= models.BooleanField(default=False, verbose_name="Observation Approved", blank=True)
    rejected_by= models.ForeignKey("user.User", related_name="observation_rejected_by", on_delete=models.SET_NULL, blank=True, null=True)
    mode = models.CharField(verbose_name="Mode", blank=True, null=True, max_length=255)
    # calibration_procedure_no = models.CharField(verbose_name="Calibration Procedure No", blank=True, null=True, max_length=255)

    def __str__(self):
        return str(self.cal_observation_number)



class Draft(models.Model):
  ulr = models.CharField(max_length=200,verbose_name="ulr",blank=True,null=True)
  account =models.ForeignKey("accounts.Account",verbose_name="account",related_name="Draft_account", on_delete=models.SET_NULL,blank=True,null=True)
  c_no=models.CharField(max_length=200,verbose_name="c_no",blank=True,null=True)
  issue_date=models.DateField(verbose_name="issue_date",default=datetime.date.today,blank=True,null=True)
  observation=models.ForeignKey("observation.Observation",verbose_name="observation",related_name="Draft_observation" ,on_delete=models.SET_NULL,blank=True,null=True)
  is_certified=models.CharField(max_length=200,verbose_name="is_certified",null=True,blank=True)
  created_by = models.ForeignKey("user.User", related_name="Draft_created_by", on_delete=models.SET_NULL, null=True,blank=True)
  created_on = models.DateTimeField(verbose_name="Created on", default=datetime.date.today,blank=True,null=True)






class siteOrderSheet(models.Model):
    job_no = models.CharField(verbose_name="Job number", blank=True, null=True, max_length=255)
    job_order_date = models.DateField(auto_now_add=True,blank=True, null=True)
    executive_name = models.ForeignKey("user.User", on_delete=models.SET_NULL,related_name="site_executive",blank=True, null=True)
    customer_name = models.CharField(verbose_name="Customer Name", blank=True, null=True, max_length=255)
    customer_address = models.CharField(verbose_name="Customer Address", blank=True, null=True, max_length=600)
    contact = models.ForeignKey("contacts.contact", blank=True, null=True, related_name="site_contact", on_delete=models.SET_NULL)
    contact_no = models.CharField(verbose_name="Contact Number", blank=True, null=True, max_length=255)
    date_of_visit = models.DateField(auto_now_add=True,blank=True, null=True)
    attach_detail = models.CharField(verbose_name="Attach Detail", blank=True, null=True, max_length=255)
    approx_qty = models.CharField(verbose_name="Approx Qty. of Job", blank=True, null=True, max_length=255)
    assigned_to = models.ForeignKey("user.User", on_delete=models.SET_NULL,related_name="site_assigned",blank=True, null=True)
    supporting = models.ForeignKey("user.User", on_delete=models.SET_NULL,related_name="site_supporting",blank=True, null=True)
    instructions = models.TextField(blank=True,null=True,verbose_name="Instructions for Engineer")
    is_approved = models.BooleanField(default=False,verbose_name="Is Active",blank=True)
    created_by = models.ForeignKey("user.User", related_name="site_created_by", on_delete=models.SET_NULL, blank=True, null=True)
    created_on = models.DateTimeField(verbose_name="Quotation Created on", blank=True, null=True, default=datetime.date.today)

    def __str__(self):
        return self.job_no

class observationValue(models.Model):
    Sno = models.CharField(verbose_name="S. No.", blank=True, null=True, max_length=25)
    nominal = models.CharField(verbose_name="Nominal Value", blank=True, null=True, max_length=255)
    observed = models.CharField(verbose_name="Observed Value", blank=True, null=True, max_length=255)
    def __str__(self):
        return self.nominal

class siteColObservation(models.Model):
    cal_no = models.CharField(verbose_name="Calibration Number", blank=True, null=True, max_length=255)
    item_name = models.CharField(verbose_name="Item Name", blank=True, null=True, max_length=255)
    Ranged = models.CharField(verbose_name="Range Name", blank=True, null=True, max_length=255)
    LC = models.CharField(verbose_name="L.C.", blank=True, null=True, max_length=255)
    type = models.CharField(verbose_name="Type", blank=True, null=True, max_length=255)
    Make = models.CharField(verbose_name="Make", blank=True, null=True, max_length=255)
    Sno = models.CharField(verbose_name="S. No.", blank=True, null=True, max_length=255)
    Location = models.CharField(verbose_name="Location", blank=True, null=True, max_length=255)
    pid = models.CharField(verbose_name="P.I/D", blank=True, null=True, max_length=255)
    unit = models.CharField(verbose_name="Unit", blank=True, null=True, max_length=255)
    Engineer = models.ForeignKey("user.User", on_delete=models.SET_NULL,related_name="calib_eng",blank=True, null=True,verbose_name="Calibration Engineer")
    customer_sign = models.ImageField(upload_to='customerSign/',blank=True,null=True,verbose_name="Customer Signature")
    observatiovalue = models.ManyToManyField(observationValue,blank=True,verbose_name="Site Observation value",related_name="calib_observation")

    def __str__(self):
        return self.cal_no

class siteobservation(models.Model):
    company_name =  models.CharField(verbose_name="Company Name", blank=True, null=True, max_length=255)
    address = models.CharField(verbose_name="Customer Address", blank=True, null=True, max_length=600)
    date_of_calibration = models.DateField(auto_now_add=True,blank=True, null=True,verbose_name="Date of Callibration")
    contact_no = models.CharField(verbose_name="Contact Number", blank=True, null=True, max_length=30)
    observation = models.ManyToManyField(siteColObservation,blank=True,verbose_name="Site Colabration Observation",related_name="site_observation")
    created_by = models.ForeignKey("user.User", related_name="site_observation_created_by", on_delete=models.SET_NULL, blank=True, null=True)
    created_on = models.DateTimeField(verbose_name="Created on", blank=True, null=True, default=datetime.date.today)
    def __str__(self):
        return self.company_name




class pressureItem(models.Model):
    nominal_value = models.CharField(verbose_name="Nominal Value", blank=True, null=True, max_length=600)
    nomUnit = models.CharField(verbose_name="Nominal Value Unit", blank=True, null=True, max_length=600)
    instrument = models.ForeignKey("uuc.UUCMaster", verbose_name="Instrument Under Calibration",
                                   related_name="srfInstrument_pressure", on_delete=models.CASCADE, null=True, blank=True)
    startingTemp = models.CharField(verbose_name="Starting Temprature", blank=True, null=True, max_length=600)
    endingTemp = models.CharField(verbose_name="Ending Temprature", blank=True, null=True, max_length=600)
    observation1 = models.CharField(verbose_name="Observation Value 1", blank=True, null=True, max_length=600)
    observation2 = models.CharField(verbose_name="Observation Value 2", blank=True, null=True, max_length=600)
    observation3 = models.CharField(verbose_name="Observation Value 3", blank=True, null=True, max_length=600)
    observation4 = models.CharField(verbose_name="Observation Value 4", blank=True, null=True, max_length=600)
    observation5 = models.CharField(verbose_name="Observation Value 5", blank=True, null=True, max_length=600)
    observation6 = models.CharField(verbose_name="Observation Value 6", blank=True, null=True, max_length=600)
    obsUnit = models.CharField(verbose_name="Observation Value Unit", blank=True, null=True, max_length=600)
    after_conversion = models.CharField(verbose_name="Average After Conversion", blank=True, null=True, max_length=600)
    duc_id = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return str(self.observation1)

    def average(self):
        itemNeed = (float(self.observation1) + float(self.observation2) + float(self.observation3) + float(self.observation4) + float(self.observation5) + float(self.observation6))
        itemNeed = itemNeed/6
        ritemNeed = round(itemNeed, 2)
        return ritemNeed

    def pr_ItemUncertainty(self):

        duc_id = self.instrument.id
        obs1 = self.observation1
        obs2 = self.observation2
        obs3 = self.observation3
        obs4 = self.observation4
        obs5 = self.observation5
        obs6 = self.observation6
        print("---------------------------", duc_id)
        cal_point = self.nominal_value

        duc = UUCMaster.objects.get(id=duc_id)

        print(duc_id)
        list_obs = [float(obs1), float(obs2), float(obs3), float(obs4), float(obs5), float(obs6)]

        ua = stdev(list_obs, ddof=1)
        ua = ua / math.sqrt(6)
        ub1 = 0
        ub2 = 0
        ub3 = 0
        uc = 0
        veff = 0
        UmV = 0
        Up = 0
        ub4 = 0

        totalDict = {}

        duc_unc = UUCMaster.objects.get(id=duc_id)

        for items in duc_unc.master_uncertainty.ub.all():
            print('Vasu', items.parameters)

            if items.parameters == 'uncertainty':
                itemd = items.instrument

                print(itemd, "asfjbdfdf")
                # if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
                abd = itemd.uncertainty
                ub1 = float(abd) / 2
                ub1 = round(float(ub1), 6)
                totalDict[items.name] = ub1


            elif items.parameters == 'lc':
                itemd = items.instrument
                abd = float(itemd.lc_resolution)

                if items.distribution == 'Normal':
                    myV = 2
                elif items.distribution == 'Rectangular':
                    myV = math.sqrt(3)
                    lqn = abd / 2
                    ub2 = lqn / myV

        testDict = totalDict

        myList = totalDict.keys()
        for item in myList:
            if 'ub' not in item:
                testDict.pop(item)

        sumINeed = 0
        for item, value in testDict.items():
            sumINeed += pow(float(value), 2)
            # sumINeed= pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)
        uc = math.sqrt(sumINeed)
        veff = pow(uc, 4)
        if ua != 0:
            veff = veff * 4 / pow(ua, 4)
        else:
            veff = 'NA'
        UmV = uc * 2
        Up = UmV * 100 / float(cal_point)

        ue = uc*2
        totalDict['U'] = UmV

        totalDict['Up'] = Up
        totalDict['uc'] = uc
        totalDict['veff'] = veff
        totalDict['ue'] = ue

        totalDict = {'U': UmV, 'ub1': ub1, 'ub2': ub2, 'Up': Up, 'ua': ua, 'uc': uc, 'veff': veff, 'ue':ue}
        print(totalDict)
        return {'U': UmV, 'ub1': ub1, 'ub2': ub2, 'Up': Up, 'ua': ua, 'uc': uc, 'veff': veff, 'ue':ue}





unit_conversion= {"µV":{"µV":1, "mV":0.001, "V":0.000001},
                  "mV":{"µV":1000, "mV":1, "V":0.001},
                  "V":{"µV":1000000, "mV":1000, "V":1},

                  "µA":{"µA":1, "mA":0.001, "A":0.000001},
                  "mA":{"µA":1000, "mA":1, "A":0.001},
                  "A":{"µA":1000000, "mA":1000, "A":1},

                  "Hz":{"Hz":1, "kHz":0.001},
                  "kHz":{"Hz":1000, "kHz":1},

                  "Ω" : {"Ω":1, "kΩ":0.001, "MΩ":0.000001},
                  "kΩ": {"Ω":1000, "kΩ":1, "MΩ":0.001},
                  "MΩ": {"Ω":1000000, "kΩ":1000, "MΩ":1},

                  "pF" : {"pF":1, "nF":0.001, "µF":0.000001, "mF":0.001},
                  "nF": {"pF":1000, "nF":1, "µF":0.001, "mF":0.000001},
                  "µF": {"pF":1000000, "nF":1000, "µF":1, "mF":0.001},
                  "mF": {"pF":1000000000, "nF":1000000, "µF":1000, "mF":1},

                  }


class etItem(models.Model):
    instrument = models.ForeignKey("uuc.UUCMaster",verbose_name="Instrument Under Calibration", related_name="srfInstrument12", on_delete=models.CASCADE, null=True, blank=True)
    dimension_category = models.CharField(max_length = 200,blank=True, null=True,choices = dimensioncategory,default = 'External')
    type = models.CharField(verbose_name="Type", blank=True, null=True, max_length=600)
    parameter_range = models.CharField(max_length = 200,blank=True, null=True,default = 'Parameter/Range')
    instru_range = models.CharField(verbose_name="Instruments Range", max_length = 200,blank=True, null=True)
    instru_range_unit = models.CharField(verbose_name="Instruments Range Unit", max_length=200, blank=True, null=True)
    nominal_value = models.CharField(verbose_name="Nominal Value", blank=True, null=True, max_length=600)
    value_on = models.CharField(max_length = 200,choices = value,default = 'UUC')
    observation_1 = models.CharField(verbose_name="Observation Value 1", blank=True, null=True, max_length=600)
    observation_2 = models.CharField(verbose_name="Observation Value 2", blank=True, null=True, max_length=600)
    observation_3 = models.CharField(verbose_name="Observation Value 3", blank=True, null=True, max_length=600)
    observation_4 = models.CharField(verbose_name="Observation Value 4", blank=True, null=True, max_length=600)
    observation_5 = models.CharField(verbose_name="Observation Value 5", blank=True, null=True, max_length=600)
    observation_6 = models.CharField(verbose_name="Observation Value 6", blank=True, null=True, max_length=600)
    after_conversion = models.CharField(verbose_name="Average After Conversion", blank=True, null=True, max_length=600)
    error = models.CharField(verbose_name="Error", blank=True, null=True, max_length=600)
    least_count = models.CharField(null=True, blank=True, max_length=6)
    calculation_unit =  models.CharField(null=True, blank=True, max_length=20)
    duc_id = models.IntegerField(null=True, blank=True)

    def average(self):
        itemNeed = (float(self.observation_1) + float(self.observation_2) + float(self.observation_3) + float(self.observation_4) + float(self.observation_5))
        itemNeed = round(itemNeed, 2)
        itemNeed = itemNeed/5
        itemNeed = round(itemNeed, 6)
        return itemNeed

    def error(self):
        itemNeed = (float(self.observation_1) + float(self.observation_2) + float(self.observation_3) + float(self.observation_4) + float(self.observation_5))
        avgObs = itemNeed / 5
        nominal_value = float(self.nominal_value)
        valN = nominal_value-avgObs
        return valN


    def get_standard_dev(self):
        duc_id = self.duc_id
        obs1 = float(self.observation_1)
        obs2 = float(self.observation_2)
        obs3 = float(self.observation_3)
        obs4 = float(self.observation_4)
        obs5 = float(self.observation_5)
        # obs6 = float(self.observation_6)
        cal_point = self.nominal_value

        lc_duc = self.least_count
        lc_duc_unit_parameter = self.type
        cal_point_unit = self.instru_range_unit
        obs_point_unit = self.instru_range_unit
        instru_range = self.instru_range
        instru_range_unit = self.instru_range_unit



        least_count = self.least_count
        # print('-------------', duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2,
        #                       obs3, obs4, obs5, instru_range, instru_range_unit)
        # abc = etItemUncertainty(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2,
        #                       obs3, obs4, obs5, instru_range, instru_range_unit)
        # pr_ItemUncertainty(duc_id, obs1, obs2, obs3, obs4, obs5, obs6, cal_point, least_count, nomUnit, obsUnit)
        listobserve = [obs1, obs2, obs3, obs4, obs5]
        ua = stdev(listobserve, ddof=1)
        # iNeed = abc['std_dev']
        ua = round(ua, 6)
        return ua




    def etItemUncertainty(self):

        duc_id = self.duc_id
        lc_duc = self.least_count
        lc_duc_unit_parameter = self.type
        cal_point = self.nominal_value
        cal_point_unit = self.calculation_unit
        # obs_point_unit =
        obs1 = self.observation_1
        obs2 = self.observation_2
        obs3 = self.observation_3
        obs4= self.observation_4
        obs5= self.observation_5
        instru_range = self.instru_range
        instru_range_unit = self.instru_range_unit
        obs_point_unit = None

        abc = etItemUncertainty(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2,
                              obs3, obs4, obs5, instru_range, instru_range_unit)

        return abc


        # roundD = lc_duc[::-1].find('.')
        # print('----------------------------------', roundD)
        # instru_range = self.instru_range
        #
        # instru_range_unit = self.instru_range_unit
        #
        # duc = UUCMaster.objects.get(id=duc_id)
        #
        #
        #
        # if lc_duc:
        #     pass
        # else:
        #     lc_duc = ''
        # obs1 = float(obs1)
        # obs2 = float(obs2)
        # obs3 = float(obs3)
        # obs4 = float(obs4)
        # obs5 = float(obs5)
        # obs1 = round(obs1, 2)
        # listobserve = [obs1, obs2, obs3, obs4, obs5]
        # ua = stdev(listobserve, ddof=1)
        # ua = ua / math.sqrt(5)
        #
        # # cal_point_unit='A'
        #
        # ub1 = 0
        # ub2 = 0
        # ub3 = 0
        # uc = 0
        # veff = 0
        # UmV = 0
        # Up = 0
        # ub4 = 0
        # duc_unc = UUCMaster.objects.get(id=duc_id)
        #
        # totalDict = {}
        # totalDict['ua'] = ua
        #
        # for items in duc_unc.master_uncertainty.uc.all():
        #
        #     if items.parameters == 'accuracy':
        #         unc_need = 0
        #         abc = items.instrument.et_accessory_detail.all()
        #         print(abc)
        #         for itemd in abc:
        #             # print(itemd.category)
        #             # print("CAL POINT", items.distribution)
        #             # print("CAL ", cal_point_unit)
        #             if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
        #                 abd = itemd.accuracy
        #                 print(abd)
        #                 ub4 = float(abd)
        #                 print(ub4)
        #                 if items.distribution == 'Normal':
        #                     myV = 2
        #                 elif items.distribution == 'Rectangular':
        #                     myV = math.sqrt(3)
        #                 ub4 = ub4 / myV
        #                 totalDict['ub4'] = ub4
        #
        # for items in duc_unc.master_uncertainty.ub.all():
        #
        #     if items.parameters == 'uncertainty':
        #
        #         # For Uncertainity of Master
        #
        #         isInstrument = False
        #
        #         if items.instrument:
        #             isInstrument = True
        #         else:
        #             isInstrument = False
        #
        #         quertstd1 = []
        #
        #         if isInstrument:
        #             v1 = items.instrument.instrument_certificate.first()
        #             v2 = v1.instru_cert_item.all()
        #
        #             quertstd = []
        #             for i in v2:
        #                 # print(i.range)
        #                 # print(instru_range)
        #                 # print(i.range_unit)
        #                 # print(instru_range_unit)
        #                 # print(i.parameter)
        #                 # print(lc_duc_unit_parameter)
        #
        #                 if float(i.range) >= float(instru_range) and i.range_unit == instru_range_unit and i.parameter == lc_duc_unit_parameter:
        #
        #                     if quertstd:
        #                         updated_val = float(quertstd[0].range)
        #                         if updated_val >= float(i.range):
        #                             # quertstd.clear()
        #                             quertstd.append(i)
        #
        #                         else:
        #                             pass
        #                     else:
        #                         quertstd.append(i)
        #
        #             for j in quertstd:
        #
        #                 if float(cal_point) <= float(j.value_std):
        #
        #                     if quertstd1:
        #
        #                         if float(quertstd1[0].value_std) <= float(j.value_std):
        #                             if quertstd1:
        #                                 print()
        #                                 if float(quertstd1[0].value_std) >= float(j.value_std):
        #                                     quertstd1.clear()
        #                                     quertstd1.append(j)
        #                                 else:
        #                                     pass
        #                             else:
        #                                 pass
        #
        #                     else:
        #                         quertstd1.append(j)
        #
        #                 else:
        #                     pass
        #
        #
        #         else:
        #             pass
        #
        #         master_uncert_percent = quertstd1[0].uncertain
        #
        #         master_uncert = float(master_uncert_percent) * float(cal_point) / 100
        #
        #         ub1 = float(master_uncert) / 2
        #
        #         ub1 = round(float(ub1), 6)
        #
        #         totalDict[items.name] = ub1
        #
        #
        #
        #     elif items.parameters == 'lc':
        #         if items.distribution == 'Normal':
        #             myV = 2
        #         elif items.distribution == 'Rectangular':
        #             myV = math.sqrt(3)
        #
        #         # print(lc_duc)
        #         # print("P")
        #         lc = float(lc_duc) / 2
        #         ub2 = lc / myV
        #         # ub2 = format(ub2,'.6f')
        #         # ub2 = round(ub2, roundD)
        #
        #         totalDict[items.name] = ub2
        #
        #
        #
        #     elif items.parameters == 'accuracy':
        #
        #         std_equipment = etAccessorySpecification.objects.filter(parameters=lc_duc_unit_parameter)
        #
        #         quertstd = []
        #
        #         for specN in std_equipment:
        #
        #             unit_conv = unit_conversion[specN.range_unit][cal_point_unit]
        #
        #             new_range_from = float(specN.from_range) * unit_conv
        #             new_range_to = float(specN.to_range) * unit_conv
        #
        #             if float(cal_point) >= new_range_from and float(cal_point) <= new_range_to:
        #                 if quertstd:
        #                     u_conv = unit_conversion[quertstd[0].range_unit][cal_point_unit]
        #                     updated_val = float(quertstd[0].to_range) * u_conv
        #                     if updated_val >= new_range_to:
        #                         quertstd.clear()
        #                         quertstd.append(specN)
        #                     else:
        #                         pass
        #                 else:
        #                     quertstd.append(specN)
        #
        #         valueNN = float(cal_point)
        #
        #         accuracyN = quertstd[0].retunvalue(valueNN, cal_point_unit)
        #
        #         ub3 = float(accuracyN)
        #         if items.distribution == 'Normal':
        #             myV = 2
        #             totalDict[items.name] = ub3
        #
        #         elif items.distribution == 'Rectangular':
        #             myV = math.sqrt(3)
        #             ub3 = ub3 / myV
        #             totalDict[items.name] = ub3
        #
        # # print("_________________")
        # # print(ua)
        # # print(ub1)
        # # print(ub2)
        # # print(ub3)
        # # print(ub4)
        # # print("_________________")
        #
        # sumINeed = pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)
        #
        # # print(sumINeed, "&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&*****************")
        # uc = math.sqrt(sumINeed)
        # totalDict['uc'] = uc
        #
        # veff = pow(uc, 4)
        # if ua != 0:
        #     veff = veff * 4 / pow(ua, 4)
        # else:
        #     veff = 'Infinity'
        #
        # totalDict['veff'] = veff
        #
        # UmV = uc * 2
        #
        # totalDict['U'] = UmV
        #
        # Up = UmV * 100 / float(cal_point)
        # dist = int(math.log10(abs(Up)))
        #
        # roundF = roundD
        # if roundD <= abs(dist):
        #     roundF = roundD + abs(dist)
        #
        #
        #
        # Up = round(Up, roundF)
        #
        # totalDict['Up'] = Up
        #
        # # return {'U': UmV, 'Up': Up, 'ua': ua, 'ub1': ub1, 'ub2': ub2, 'ub3': ub3, 'uc': uc, 'veff': veff}
        #
        # # print(totalDict, "%%%%%%%%%%%%%%%")
        #
        #
        # return {'U': UmV, 'Up': Up, 'ua': ua, 'ub1': ub1, 'ub2': ub2, 'ub3': ub3, 'uc': uc, 'veff': veff}
        #


    def __str__(self):
        abc = self.nominal_value + '   ' + self.instru_range_unit
        return str(abc)



class etobservation(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="et_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    temp1 = models.CharField(verbose_name="Temprature Start", blank=True, null=True, max_length=600)
    temp2 = models.CharField(verbose_name="Temprature Middle", blank=True, null=True, max_length=600)
    temp3 = models.CharField(verbose_name="Temprature End", blank=True, null=True, max_length=600)
    temp4 = models.CharField(verbose_name="Temprature Avg", blank=True, null=True, max_length=600)
    rh1 = models.CharField(verbose_name="Rh", blank=True, null=True, max_length=600)
    rh2 = models.CharField(verbose_name="Rh", blank=True, null=True, max_length=600)
    rh3 = models.CharField(verbose_name="Rh", blank=True, null=True, max_length=600)
    etItem = models.ManyToManyField(etItem, related_name="et_items", blank=True)
    uncertainity = models.CharField(verbose_name="Uncertainity in %", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="etcalibrated",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)
    def __str__(self):
        return str(self.observation_number)
    def uncertsinty2(self):
        return "Yes"

    def max_vale(self):
        itemN = self.etItem.all().values('type').distinct()
        print('---------------------------------------', itemN)
        pritems = self.etItem.all()
        abd = {}

        for items in itemN:
            abc = {}
            for item in pritems:

                if item.type == items['type']:

                    abc[item.id] = item.get_standard_dev()

            max_pr_un = max(abc, key=abc.get)
            abd[items['type']]= etItem.objects.get(id=max_pr_un)

        print(abd)
        return abd

    # def Rhaverage(self):
    #     itemNeed = (float(self.rh1) + float(self.rh2)+ float(self.rh3))
    #     itemNeed = round(itemNeed, 2)
    #     return itemNeed/3


class dimobservation(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="dim_observations", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    temp1 = models.CharField(verbose_name="Temprature Start", blank=True, null=True, max_length=600)
    temp2 = models.CharField(verbose_name="Temprature Middle", blank=True, null=True, max_length=600)
    temp3 = models.CharField(verbose_name="Temprature End", blank=True, null=True, max_length=600)
    # temp4 = models.CharField(verbose_name="Temprature Avg", blank=True, null=True, max_length=600)
    # rh1 = models.CharField(verbose_name="Rh", blank=True, null=True, max_length=600)
    # rh2 = models.CharField(verbose_name="Rh", blank=True, null=True, max_length=600)
    # rh3 = models.CharField(verbose_name="Rh", blank=True, null=True, max_length=600)
    dimItem = models.ManyToManyField("observation.dimItem", related_name="dim_item", blank=True)
    uncertainity = models.CharField(verbose_name="Uncertainity in %", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="dimcalibrated",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)
    def __str__(self):
        return str(self.observation_number)
    def uncertsinty2(self):
        return "Yes"


class dimItem(models.Model):
    instrument = models.ForeignKey("uuc.UUCMaster",verbose_name="Instrument Under Calibration", related_name="srfInstrumentdim", on_delete=models.CASCADE, null=True, blank=True)
    dimension_category = models.CharField(max_length = 200,blank=True, null=True,choices = dimensioncategory,default = 'External')
    type = models.CharField(verbose_name="Type", blank=True, null=True, max_length=600)
    parameter_range = models.CharField(max_length = 200,blank=True, null=True,default = 'Parameter/Range')
    nominal_value = models.CharField(verbose_name="Nominal Value", blank=True, null=True, max_length=600)
    nomUnit = models.CharField(verbose_name="Nominal Value Unit", blank=True, null=True, max_length=600)
    value_on = models.CharField(max_length = 200,choices = value,default = 'UUC')
    observation_1 = models.CharField(verbose_name="Observation Value 1", blank=True, null=True, max_length=600)
    observation_2 = models.CharField(verbose_name="Observation Value 2", blank=True, null=True, max_length=600)
    observation_3 = models.CharField(verbose_name="Observation Value 3", blank=True, null=True, max_length=600)
    observation_4 = models.CharField(verbose_name="Observation Value 4", blank=True, null=True, max_length=600)
    observation_5 = models.CharField(verbose_name="Observation Value 5", blank=True, null=True, max_length=600)
    obsUnit = models.CharField(verbose_name="Observation Value Unit", blank=True, null=True, max_length=600)
    # observation_6 = models.CharField(verbose_name="Observation Value 6", blank=True, null=True, max_length=600)
    after_conversion = models.CharField(verbose_name="Average After Conversion", blank=True, null=True, max_length=600)
    error = models.CharField(verbose_name="Error", blank=True, null=True, max_length=600)
    least_count = models.CharField(null=True, blank=True, max_length=3)
    calculation_unit =  models.CharField(null=True, blank=True, max_length=20)
    duc_id = models.IntegerField(null=True, blank=True)

    def average(self):
        itemNeed = (float(self.observation_1) + float(self.observation_2) + float(self.observation_3) + float(self.observation_4) + float(self.observation_5))
        itemNeed = round(itemNeed, 2)
        return itemNeed/5

    # def uncertainty(self):
    #     duc_id = self.duc_id
    #     lc_duc = self.least_count
    #
    #     obs1 = self.observation_1
    #     obs2 = self.observation_2
    #     obs3 = self.observation_3
    #     obs4 = self.observation_4
    #     obs5 = self.observation_5



    def dimItemUncertainty(self):

        duc_id = self.duc_id
        lc_duc = self.least_count
        lc_duc_unit_parameter = self.type
        cal_point = self.nominal_value
        cal_point_unit = self.calculation_unit
        # obs_point_unit =
        obs1 = self.observation_1
        obs2 = self.observation_2
        obs3 = self.observation_3
        obs4= self.observation_4
        obs5= self.observation_5

        duc = UUCMaster.objects.get(id=duc_id)
        if lc_duc:
            pass
        else:
            lc_duc = ''
        obs1 = float(obs1)
        obs2 = float(obs2)
        obs3 = float(obs3)
        obs4 = float(obs4)
        obs5 = float(obs5)
        obs1 = round(obs1, 2)
        listobserve = [obs1, obs2, obs3, obs4, obs5]
        ua = stdev(listobserve, ddof=1)
        ua = ua / math.sqrt(5)

        # cal_point_unit='A'

        ub1 = 0
        ub2 = 0
        ub3 = 0
        uc = 0
        veff = 0
        UmV = 0
        Up = 0
        ub4 = 0
        duc_unc = UUCMaster.objects.get(id=duc_id)

        for items in duc_unc.master_uncertainty.uc.all():
            if items.parameters == 'accuracy':
                unc_need = 0
                abc = items.instrument.et_accessory_detail.all()
                # print(abc)
                for itemd in abc:
                    # print(itemd.category)
                    # print("CAL POINT", items.distribution)
                    # print("CAL ", cal_point_unit)
                    if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
                        abd = itemd.accuracy
                        # print(abd)
                        ub4 = float(abd)
                        # print(ub4)
                        if items.distribution == 'Normal':
                            myV = 2
                        elif items.distribution == 'Rectangular':
                            myV = math.sqrt(3)
                        ub4 = ub4 / myV

                        # ub1 = format(ub1, 6)
                        # ub3 = format(ub3, '.6f')
        # print(ub4)
        # print("THIS")
        for items in duc_unc.master_uncertainty.ub.all():

            if items.parameters == 'uncertainty':
                unc_need = 0
                # print("items-------")
                abc = items.instrument.et_master_detail.all()

                for itemd in abc:
                    # if itemd.type == '1000':
                    #     print("Vasu Is a1 ", itemd.type, cal_point)
                    #     # print("Vasu Is a2 ", itemd.info, cal_point_unit)
                    #     # print("Vasu Is a5 ", itemd.category, lc_duc_unit_parameter)

                    if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
                        abd = itemd.uncertainty
                        # print("abc", abd)
                        ub1 = float(abd) / 2
                        # print("abcd", ub1)
                        # ub1 = format(ub1, 6)
                        # ub1 = format(ub1, '.6f')
                        ub1 = round(float(ub1), 6)
                        # print(format(0.00001357, '.8f'))
                        # print("abcde", ub1)
            elif items.parameters == 'lc':
                if items.distribution == 'Normal':
                    myV = 2
                elif items.distribution == 'Rectangular':
                    myV = math.sqrt(3)

                # print(lc_duc)
                # print("P")
                lc = float(lc_duc) / 2
                ub2 = lc / myV
                # ub2 = format(ub2,'.6f')



            elif items.parameters == 'accuracy':
                unc_need = 0
                abc = items.instrument.et_master_detail.all()
                for itemd in abc:
                    if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
                        abd = itemd.accuracy
                        # print(abd)
                        ub3 = float(abd)
                        # print(ub3)
                        if items.distribution == 'Normal':
                            myV = 2
                        elif items.distribution == 'Rectangular':
                            myV = math.sqrt(3)
                        # print(myV)
                        ub3 = ub3 / myV
                        # print("|||||||||||||||")
                        # print(ub3)
                        # ub1 = format(ub1, 6)
                        # ub3 = format(ub3, '.6f')

        # print("-----")
        # ub1 = float(ub1)
        # ub1 = round(float(ub1), 6)

        # print("ua")
        # print(ua)
        # print("ub1")
        # print(ub1)
        # print("ub2")
        # print(ub2)
        # print("ub3")

        # print("ub4", ub4)

        sumINeed = pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)

        # print(sumINeed)
        uc = math.sqrt(sumINeed)
        # print("uc")
        # print(uc)

        veff = pow(uc, 4)
        if ua != 0:
            veff = veff * 4 / pow(ua, 4)
        else:
            veff = 'NA'
        # print("Veff")
        # print(veff)

        UmV = uc * 2
        # print("umv")
        # print(UmV)
        Up = UmV * 100 / float(cal_point)

        # print("uP")
        # print(Up)
        UmV = round(UmV, 5)
        totalDict['U']=UmV
        totalDict['Up']=Up
        totalDict['uc']=uc
        totalDict['veff']=veff

        return totalDict
        # return {'U': UmV, 'Up': Up, 'ua': ua, 'ub1': ub1, 'ub2': ub2, 'ub3': ub3, 'uc': uc, 'veff': veff}

        # elif items.parameters=='accuracy':
        #     print("accuracy")
        # elif items.parameters=='accuracy':
        #     print("accuracy")
        # elif items.parameters=='accuracy':
        #     print("accuracy")
        # elif items.parameters=='accuracy':
        #     print("accuracy")
        # elif items.parameters=='accuracy':
        #     print("accuracy")





    def __str__(self):
        return str(self.nominal_value)


class Pressure(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="pressure_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    least_count = models.CharField(verbose_name="Least Count", blank=True, null=True, max_length=255)
    starting_temp = models.CharField(verbose_name="Starting Temprature", blank=True, null=True, max_length=600)
    ending_temp = models.CharField(verbose_name="Ending Temprature", blank=True, null=True, max_length=600)
    pressure_item = models.ManyToManyField(pressureItem, related_name="pressure_items", blank=True)
    uncertainity = models.CharField(verbose_name="Uncertainity in %", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="prcalibrated",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)
    def __str__(self):
        return str(self.observation_number)

class Volumetric(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="volumetric_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    starting_temp = models.CharField(verbose_name="Starting Temprature", blank=True, null=True, max_length=600)
    ending_temp = models.CharField(verbose_name="Ending Temprature", blank=True, null=True, max_length=600)
    water_temp = models.CharField(verbose_name="Water Temprature", blank=True, null=True, max_length=600)
    humidity = models.CharField(verbose_name="Humidity", blank=True, null=True, max_length=600)
    volumetric_item = models.ManyToManyField(etItem, related_name="volumetric_items", blank=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="vocalibratedby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)

    def __str__(self):
        return self.observation_number





class WeighingBalanceItem(models.Model):
    instrument = models.ForeignKey("uuc.UUCMaster",verbose_name="Instrument Under Calibration", related_name="srfInstrumentweighing", on_delete=models.CASCADE, null=True, blank=True)
    nominal_value = models.CharField(verbose_name="Nominal Value", blank=True, null=True, max_length=600)
    nomUnit = models.CharField(verbose_name="Nominal Value Unit", blank=True, null=True, max_length=60)
    value_on = models.CharField(max_length = 200,choices = value,default = 'UUC')
    observation_1 = models.CharField(verbose_name="Observation Value 1", blank=True, null=True, max_length=600)
    observation_2 = models.CharField(verbose_name="Observation Value 2", blank=True, null=True, max_length=600)
    observation_3 = models.CharField(verbose_name="Observation Value 3", blank=True, null=True, max_length=600)
    observation_4 = models.CharField(verbose_name="Observation Value 4", blank=True, null=True, max_length=600)
    observation_5 = models.CharField(verbose_name="Observation Value 5", blank=True, null=True, max_length=600)
    obsUnit = models.CharField(verbose_name="Nominal Value Unit", blank=True, null=True, max_length=60)

    HR1 = models.CharField(verbose_name="HR1", blank=True, null=True, max_length=600)
    HR2 = models.CharField(verbose_name="HR2", blank=True, null=True, max_length=600)
    HR3 = models.CharField(verbose_name="HR3", blank=True, null=True, max_length=600)
    HR4 = models.CharField(verbose_name="HR4", blank=True, null=True, max_length=600)
    HR5 = models.CharField(verbose_name="HR5", blank=True, null=True, max_length=600)
    HR6 = models.CharField(verbose_name="HR6", blank=True, null=True, max_length=600)
    HR7 = models.CharField(verbose_name="HR7", blank=True, null=True, max_length=600)
    HR8 = models.CharField(verbose_name="HR8", blank=True, null=True, max_length=600)
    HR9 = models.CharField(verbose_name="HR9", blank=True, null=True, max_length=600)
    HR10 = models.CharField(verbose_name="HR10", blank=True, null=True, max_length=600)

    FR1 = models.CharField(verbose_name="FR1", blank=True, null=True, max_length=600)
    FR2 = models.CharField(verbose_name="FR2", blank=True, null=True, max_length=600)
    FR3 = models.CharField(verbose_name="FR3", blank=True, null=True, max_length=600)
    FR4 = models.CharField(verbose_name="FR4", blank=True, null=True, max_length=600)
    FR5 = models.CharField(verbose_name="FR5", blank=True, null=True, max_length=600)
    FR6 = models.CharField(verbose_name="FR6", blank=True, null=True, max_length=600)
    FR7 = models.CharField(verbose_name="FR7", blank=True, null=True, max_length=600)
    FR8 = models.CharField(verbose_name="FR8", blank=True, null=True, max_length=600)
    FR9 = models.CharField(verbose_name="FR9", blank=True, null=True, max_length=600)
    FR10 = models.CharField(verbose_name="FR10", blank=True, null=True, max_length=600)

    EA = models.CharField(verbose_name="EA", blank=True, null=True, max_length=600)
    EB = models.CharField(verbose_name="EB", blank=True, null=True, max_length=600)
    EC = models.CharField(verbose_name="EC", blank=True, null=True, max_length=600)
    ED = models.CharField(verbose_name="ED", blank=True, null=True, max_length=600)
    EO = models.CharField(verbose_name="EO", blank=True, null=True, max_length=600)


    # observation_6 = models.CharField(verbose_name="Observation Value 6", blank=True, null=True, max_length=600)
    after_conversion = models.CharField(verbose_name="Average After Conversion", blank=True, null=True, max_length=600)
    error = models.CharField(verbose_name="Error", blank=True, null=True, max_length=600)
    least_count = models.CharField(null=True, blank=True, max_length=3)
    duc_id = models.IntegerField(null=True, blank=True)

    # def __str__(self):
        # return self.observation_1

    def average(self):
        accVal = float(self.observation_1) +float(self.observation_2) + float(self.observation_3)+float(self.observation_4) +float(self.observation_5)
        needVal = accVal/5
        return needVal

    def uuc_std(self):
        nomVal = float(self.nominal_value)

        accVal = float(self.observation_1) + float(self.observation_2) + float(self.observation_3) + float(
            self.observation_4) + float(self.observation_5)

        avgVal = accVal / 5

        valNeed = abs(nomVal-avgVal)
        return valNeed



    def weighinguncertain(self):
        duc_id =self.duc_id
        lc_duc = self.least_count
        cal_point = self.nominal_value

        obs1 = self.observation_1
        obs2 = self.observation_2
        obs3 = self.observation_3
        obs4 = self.observation_4
        obs5 = self.observation_5

        nomUnit = self.nomUnit
        obsUnit = self.obsUnit

        temp=1

        HR1 = self.HR1
        HR2 = self.HR2
        HR3 = self.HR3
        HR4 = self.HR4
        HR5 = self.HR5
        HR6 = self.HR6
        HR7 = self.HR7
        HR8 = self.HR8
        HR9 = self.HR9
        HR10 = self.HR10
        FR1 = self.FR1
        FR2 = self.FR2
        FR3 = self.FR3
        FR4 = self.FR4
        FR5 = self.FR5
        FR6 = self.FR6
        FR7 = self.FR7
        FR8 = self.FR8
        FR9 = self.FR9
        FR10 = self.FR10

        EA = float(self.EA)
        EB = float(self.EB)
        EC = float(self.EC)
        ED = float(self.ED)
        EO = float(self.EO)
        list = [EA,EB,EC,ED,EO]

        maxx = max(list)
        minn = min(list)
        eccentricity_max_min = str(maxx-minn)

        abc = WeighingItemUncertainty(duc_id,lc_duc, cal_point, obs1, obs2, obs3, obs4, obs5, nomUnit, obsUnit, temp, eccentricity_max_min, HR1, HR2, HR3, HR4, HR5, HR6, HR7, HR8, HR9, HR10, FR1, FR2, FR3, FR4, FR5, FR6, FR7, FR8, FR9,FR10)
        return abc








class WeighingBalance(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="weighingbalance_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    starting_temp = models.CharField(verbose_name="Starting Temprature", blank=True, null=True, max_length=600)
    ending_temp = models.CharField(verbose_name="Ending Temprature", blank=True, null=True, max_length=600)
    humidity = models.CharField(verbose_name="Humidity", blank=True, null=True, max_length=600)
    zero_error = models.CharField(verbose_name="Zero Error", blank=True, null=True, max_length=600)
    weighing_item = models.ManyToManyField(WeighingBalanceItem, related_name="weighing_item", blank=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    zero_error = models.CharField(verbose_name="Zero Error", blank=True, null=True, max_length=600)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="weighingcalibratedby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)

    # def __str__(self):
    #     return self.starting_temp


























class Dimension(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="dimension_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    starting_temp = models.CharField(verbose_name="Starting Temprature", blank=True, null=True, max_length=600)
    middle_temp = models.CharField(verbose_name="Middle Temprature", blank=True, null=True, max_length=600)
    ending_temp = models.CharField(verbose_name="Ending Temprature", blank=True, null=True, max_length=600)
    dimension_item = models.ManyToManyField(etItem, related_name="dimension_items", blank=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="dicalibratedby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)

    def __str__(self):
        return self.observation_number


class MassItem(models.Model):
    instrument = models.ForeignKey("uuc.UUCMaster",verbose_name="Instrument Under Calibration", related_name="srfInstrument13", on_delete=models.CASCADE, null=True, blank=True)
    dimension_category = models.CharField(max_length = 200,blank=True, null=True,choices = dimensioncategory,default = 'External')
    type = models.CharField(verbose_name="Type", blank=True, null=True, max_length=600)
    Std_Value_A_1 = models.CharField(verbose_name="Std Value A 1", blank=True, null=True, max_length=600)
    uuc_value_b_1 = models.CharField(verbose_name="UUC Value B 1", blank=True, null=True, max_length=600)
    Std_Value_A1 = models.CharField(verbose_name="Std Value A’ 1", blank=True, null=True, max_length=600)
    Std_Value_A_2 = models.CharField(verbose_name="Std Value A 2", blank=True, null=True, max_length=600)
    uuc_value_b_2 = models.CharField(verbose_name="UUC Value B 2", blank=True, null=True, max_length=600)
    Std_Value_A2 = models.CharField(verbose_name="Std Value A’ 2", blank=True, null=True, max_length=600)
    Std_Value_A_3 = models.CharField(verbose_name="Std Value A 3", blank=True, null=True, max_length=600)
    uuc_value_b_3 = models.CharField(verbose_name="UUC Value B 3", blank=True, null=True, max_length=600)
    Std_Value_A3 = models.CharField(verbose_name="Std Value A’ 3", blank=True, null=True, max_length=600)
    Std_Value_A_4 = models.CharField(verbose_name="Std Value A 4", blank=True, null=True, max_length=600)
    uuc_value_b_4 = models.CharField(verbose_name="UUC Value B 4", blank=True, null=True, max_length=600)
    Std_Value_A4 = models.CharField(verbose_name="Std Value A’ 4", blank=True, null=True, max_length=600)
    Std_Value_A_5 = models.CharField(verbose_name="Std Value A 5", blank=True, null=True, max_length=600)
    uuc_value_b_5 = models.CharField(verbose_name="UUC Value B 5", blank=True, null=True, max_length=600)
    Std_Value_A5 = models.CharField(verbose_name="Std Value A’ 5", blank=True, null=True, max_length=600)
    obs1 = models.CharField(verbose_name="Observation Value 1", blank=True, null=True, max_length=600)
    obs2 = models.CharField(verbose_name="Observation Value 2", blank=True, null=True, max_length=600)
    obs3 = models.CharField(verbose_name="Observation Value 3", blank=True, null=True, max_length=600)
    obs4 = models.CharField(verbose_name="Observation Value 4", blank=True, null=True, max_length=600)
    obs5 = models.CharField(verbose_name="Observation Value 5", blank=True, null=True, max_length=600)
    obsUnit = models.CharField(verbose_name="Observation Value Unit", blank=True, null=True, max_length=600)
    linearity = models.CharField(verbose_name="Linearity", blank=True, null=True, max_length=600)
    drift = models.CharField(verbose_name="Drift", blank=True, null=True, max_length=600)
    eccentricity = models.CharField(verbose_name="Eccentricity", blank=True, null=True, max_length=600)
    reportZ = models.CharField(verbose_name="reportZ", blank=True, null=True, max_length=600)
    mass_value = models.CharField(verbose_name="Mass Value", blank=True, null=True, max_length=600)
    nominal_value = models.CharField(verbose_name="Nominal Value", blank=True, null=True, max_length=600)
    nomUnit = models.CharField(verbose_name="Nominal Value Unit", blank=True, null=True, max_length=600)
    after_conversion = models.CharField(verbose_name="Average After Conversion", blank=True, null=True, max_length=600)
    error = models.CharField(verbose_name="Error", blank=True, null=True, max_length=600)
    least_count = models.CharField(null=True, blank=True, max_length=3)
    calculation_unit =  models.CharField(null=True, blank=True, max_length=20)
    duc_id = models.IntegerField(null=True, blank=True)

    def massItemUncertainity(self):
        duc_id = self.duc_id
        print(duc_id, ">>>>>>>>>>>>")
        lc_duc = self.mass_value
        x1 = self.obs1
        x2 = self.obs2
        x3 = self.obs3
        x4 = self.obs4
        x5 = self.obs5
        cal_point = self.nominal_value
        nomUnit = self.nomUnit
        obsUnit = self.obsUnit

        abc = WeightItemUncertainty(duc_id,cal_point,lc_duc, x1, x2, x3, x4, x5, nomUnit, obsUnit)
        return abc

    def mathcalN(self):
        totalDict = {}
        ba1 = abs(float(self.uuc_value_b_1)-float(self.Std_Value_A_1))
        ba2 = abs(float(self.uuc_value_b_2)-float(self.Std_Value_A_2))
        ba3 = abs(float(self.uuc_value_b_3)-float(self.Std_Value_A_3))
        ba4 = abs(float(self.uuc_value_b_4)-float(self.Std_Value_A_4))
        ba5 = abs(float(self.uuc_value_b_5)-float(self.Std_Value_A_5))
        totalDict['ba1'] = ba1
        totalDict['ba2'] = ba2
        totalDict['ba3'] = ba3
        totalDict['ba4'] = ba4
        totalDict['ba5'] = ba5

        ba21 = abs(float(self.uuc_value_b_1)-float(self.Std_Value_A1))
        ba22 = abs(float(self.uuc_value_b_2)-float(self.Std_Value_A2))
        ba23 = abs(float(self.uuc_value_b_3)-float(self.Std_Value_A3))
        ba24 = abs(float(self.uuc_value_b_4)-float(self.Std_Value_A4))
        ba25 = abs(float(self.uuc_value_b_5)-float(self.Std_Value_A5))
        totalDict['ba21'] = ba21
        totalDict['ba22'] = ba22
        totalDict['ba23'] = ba23
        totalDict['ba24'] = ba24
        totalDict['ba25'] = ba25
        D1 = (ba1+ba21)/2
        D2 = (ba2+ba22)/2
        D3 = (ba3+ba23)/2
        D4 = (ba4+ba24)/2
        D5 = (ba5+ba25)/2
        totalDict['D1'] = D1
        totalDict['D2'] = D2
        totalDict['D3'] = D3
        totalDict['D4'] = D4
        totalDict['D5'] = D5
        totalDict['DF1'] = D1+float(self.mass_value)
        totalDict['DF2'] = D2+float(self.mass_value)
        totalDict['DF3'] = D3+float(self.mass_value)
        totalDict['DF4'] = D4+float(self.mass_value)
        totalDict['DF5'] = D5+float(self.mass_value)
        return totalDict


    def averageobs(self):
        av = (float(self.obs1) + float(self.obs2) + float(self.obs3) + float(self.obs4) + float(self.obs5))/5
        return av







    def __str__(self):
        return str(self.nominal_value)

class Weight(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="weight_obs", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    starting_temp = models.CharField(verbose_name="Starting Temprature", blank=True, null=True, max_length=600)
    ending_temp = models.CharField(verbose_name="Ending Temprature", blank=True, null=True, max_length=600)
    humidity = models.CharField(verbose_name="Humidity", blank=True, null=True, max_length=600)
    weight_item = models.ManyToManyField(MassItem, related_name="weight_item", blank=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="wetcalibratedby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)

    def __str__(self):
        return self.observation_number



class weightobservation(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="weight_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    starting_temp = models.CharField(verbose_name="Starting Temprature", blank=True, null=True, max_length=600)
    ending_temp = models.CharField(verbose_name="Ending Temprature", blank=True, null=True, max_length=600)
    humidity = models.CharField(verbose_name="Humidity", blank=True, null=True, max_length=600)
    mass_item = models.ManyToManyField(MassItem, related_name="mass_items", blank=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    lc_duc = models.CharField(verbose_name="lc_duc", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="weightcalibratedby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)



class RPMItem(models.Model):
    value_in = models.CharField(max_length = 200,choices = ranges, default = 'UUC')
    value = models.CharField(max_length = 200,choices = IndicatedValue,default = 'UUC')
    observation_1 = models.CharField(verbose_name="Observation Value 1", blank=True, null=True, max_length=600)
    observation_2 = models.CharField(verbose_name="Observation Value 2", blank=True, null=True, max_length=600)
    observation_3 = models.CharField(verbose_name="Observation Value 3", blank=True, null=True, max_length=600)
    observation_4 = models.CharField(verbose_name="Observation Value 4", blank=True, null=True, max_length=600)
    observation_5 = models.CharField(verbose_name="Observation Value 5", blank=True, null=True, max_length=600)


    def average(self):
        itemNeed = (float(observation_1) + float(observation_2) + float(observation_3) + float(observation_4) + float(observation_5))
        return itemNeed/5


    def __str__(self):
        return self.value_in

class RPM(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="rpm_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    temp = models.CharField(verbose_name="Temprature", blank=True, null=True, max_length=600)
    rh = models.CharField(verbose_name="RH", blank=True, null=True, max_length=600)
    rpm_item = models.ManyToManyField(RPMItem, related_name="rpm_items", blank=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="rpmcalibratedby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)

    def __str__(self):
        return self.observation_number

class TimeEnergy(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="time_energy_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    temp = models.CharField(verbose_name="Temprature", blank=True, null=True, max_length=600)
    rh = models.CharField(verbose_name="RH", blank=True, null=True, max_length=600)
    TimeEnergy_item = models.ManyToManyField(RPMItem, related_name="TimeEnergy_items", blank=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="timecalibratedby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)

    def __str__(self):
        return self.observation_number


class thermalloggingDetails(models.Model):
      set_temp_value = models.CharField(verbose_name="Set Temprature Value", blank=True, null=True, max_length=255)
      logging_date = models.DateTimeField(verbose_name="Logging Date", blank=True, null=True, default=datetime.date.today)
      stating_time = models.CharField(verbose_name="N1", blank=True, null=True, max_length=600)
      end_time = models.CharField(verbose_name="N1", blank=True, null=True, max_length=600)
      uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
      remarks = models.TextField(max_length=600, null=True)
      calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="thercalibratedby",blank=True,null=True)
      is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)

      def __str__(self):
          return self.set_temp_value





class ThermalMPItem(models.Model):
    chamber_size_L1 = models.CharField(verbose_name="Size of chamber for inside L1", blank=True, null=True, max_length=600)
    chamber_size_L2 = models.CharField(verbose_name="Size of chamber for inside L2", blank=True, null=True, max_length=600)
    chamber_size_L3 = models.CharField(verbose_name="Size of chamber for inside L3", blank=True, null=True, max_length=600)
    location = models.CharField(max_length = 200,choices = Location,default = 'SensorCode')
    n1 = models.CharField(verbose_name="N1", blank=True, null=True, max_length=600)
    n2 = models.CharField(verbose_name="N2", blank=True, null=True, max_length=600)
    n3 = models.CharField(verbose_name="N3", blank=True, null=True, max_length=600)
    n4 = models.CharField(verbose_name="N4", blank=True, null=True, max_length=600)
    n5 = models.CharField(verbose_name="N5", blank=True, null=True, max_length=600)
    n6 = models.CharField(verbose_name="N6", blank=True, null=True, max_length=600)
    n7 = models.CharField(verbose_name="N7", blank=True, null=True, max_length=600)
    n8 = models.CharField(verbose_name="N8", blank=True, null=True, max_length=600)
    n9 = models.CharField(verbose_name="N9", blank=True, null=True, max_length=600)
    n10 = models.CharField(verbose_name="N10", blank=True, null=True, max_length=600)
    n11 = models.CharField(verbose_name="N11", blank=True, null=True, max_length=600)
    n12 = models.CharField(verbose_name="N12", blank=True, null=True, max_length=600)
    n13 = models.CharField(verbose_name="N13", blank=True, null=True, max_length=600)
    n14 = models.CharField(verbose_name="N14", blank=True, null=True, max_length=600)
    n15 = models.CharField(verbose_name="N15", blank=True, null=True, max_length=600)
    n16 = models.CharField(verbose_name="N16", blank=True, null=True, max_length=600)



    def __str__(self):
        return self.value_in


class ThermalMP(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="thermalMP_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    temp = models.CharField(verbose_name="Temprature", blank=True, null=True, max_length=600)
    rh = models.CharField(verbose_name="RH", blank=True, null=True, max_length=600)
    thermal_item = models.ManyToManyField(ThermalMPItem, related_name="thermalMP_items", blank=True)
    logging_details = models.ManyToManyField(thermalloggingDetails, related_name="thermal_logging_items", blank=True)
    remarks = models.TextField(max_length=600, null=True)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="thermalmpcalibrationdby",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)


    def __str__(self):
        return self.observation_number


class ThermalItem(models.Model):
    indicated_value = models.CharField(max_length = 200,choices = Indicated,default = 'UUC')
    observation_1 = models.CharField(verbose_name="Observation Value 1", blank=True, null=True, max_length=600)
    observation_2 = models.CharField(verbose_name="Observation Value 2", blank=True, null=True, max_length=600)
    observation_3 = models.CharField(verbose_name="Observation Value 3", blank=True, null=True, max_length=600)
    observation_4 = models.CharField(verbose_name="Observation Value 4", blank=True, null=True, max_length=600)
    observation_5 = models.CharField(verbose_name="Observation Value 5", blank=True, null=True, max_length=600)
    sensor_length = models.CharField(verbose_name="Sensor Length", blank=True, null=True, max_length=600)
    sensor_diameter = models.CharField(verbose_name="Sensor Diameter", blank=True, null=True, max_length=600)
    immersion_depth = models.CharField(verbose_name="Immersion Depth", blank=True, null=True, max_length=600)

    def average():
        itemNeed = (float(observation_1) + float(observation_2) + float(observation_3) + float(observation_4) + float(observation_5))
        return itemNeed/5

    def __str__(self):
        return self.indicated_value

class Thermal(models.Model):
    observation = models.ForeignKey("observation.Observation", related_name="thermal_observation", on_delete=models.SET_NULL,blank=True,null=True)
    observation_number =  models.CharField(verbose_name="Observation Number", blank=True, null=True, max_length=255)
    temp = models.CharField(verbose_name="Temprature", blank=True, null=True, max_length=600)
    humidity = models.CharField(verbose_name="Humidity", blank=True, null=True, max_length=600)
    thermal_item = models.ManyToManyField(ThermalItem, related_name="thermal_items", blank=True)
    remarks = models.TextField(max_length=600, null=True)
    uncertain = models.CharField(verbose_name="Uncertain", blank=True, null=True, max_length=600)
    calibratedBy = models.ForeignKey("user.User", on_delete=models.SET_NULL,verbose_name="Calibrated By",related_name="calibration",blank=True,null=True)
    is_approved = models.BooleanField(default=False,verbose_name="Is Approved",blank=True)



    def __str__(self):
        return self.observation_number




class CoItem(models.Model):

    itemName = models.ForeignKey(UUCMaster, verbose_name="UUC Name", blank=True, null=True,on_delete=models.CASCADE)

    unit_price = models.CharField(verbose_name="Price", default=0, blank=True, null=True, max_length=255)
