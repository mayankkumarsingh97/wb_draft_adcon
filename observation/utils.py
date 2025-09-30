import pytz
from datetime import datetime
from datetime import datetime, timedelta

from django.utils.translation import ugettext_lazy as _
from django.conf import settings
import numpy as np
from uuc.models import *
from uncertanity.models import *
from certificates.models import *
import math
from django.db.models import Max
from django.db.models import Q


def variance(data, ddof=0):
     n = len(data)
     mean = sum(data) / n
     return sum((x - mean) ** 2 for x in data) / (n - ddof)

def stdev(data, ddof=0):
     return math.sqrt(variance(data, ddof))


def variance(data, ddof=0):
    n = len(data)
    mean = sum(data) / n
    return sum((x - mean) ** 2 for x in data) / (n - ddof)


def stdev(data, ddof=0):
    return math.sqrt(variance(data, ddof))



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
                  "KΩ": {"Ω":1000, "KΩ":1, "MΩ":0.001},
                  "MΩ": {"Ω":1000000, "kΩ":1000, "MΩ":1},

                  "pF" : {"pF":1, "nF":0.001, "µF":0.000001, "mF":0.001},
                  "nF": {"pF":1000, "nF":1, "µF":0.001, "mF":0.000001},
                  "µF": {"pF":1000000, "nF":1000, "µF":1, "mF":0.001},
                  "mF": {"pF":1000000000, "nF":1000000, "µF":1000, "mF":1},

                  }

def etItemUncertainty(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2,
                      obs3, obs4, obs5, instru_range, instru_range_unit, allinstru_list, instrument_accessories):



    accessories_uncertainity_accuracy=[]


    if instrument_accessories:

        attached_accessories = AccessoriesMaster.objects.get(id=int(instrument_accessories))
        cal_point = float(cal_point)

        if attached_accessories.id_mark == "758632":
            no_of_turns = attached_accessories.no_of_turns
            cal_point = float(cal_point)/float(no_of_turns)
            instru_range = float(instru_range)/float(no_of_turns)

            if lc_duc_unit_parameter == "DC Current":
                accessories_master_item = AccessoryMasterSpecification.objects.filter(parameters=lc_duc_unit_parameter, instrument =attached_accessories)
                quertstd = []

                for specN in accessories_master_item:

                    unit_conv = unit_conversion[specN.range_unit][cal_point_unit]

                    new_range_from = float(specN.from_range) * unit_conv
                    new_range_to = float(specN.to_range) * unit_conv


                    if float(cal_point) >= new_range_from and float(cal_point) <= new_range_to:
                        if quertstd:
                            u_conv = unit_conversion[quertstd[0].range_unit][cal_point_unit]
                            updated_val = float(quertstd[0].to_range) * u_conv
                            if updated_val >= new_range_to:
                                quertstd.clear()
                                quertstd.append(specN)
                            else:
                                pass
                        else:
                            quertstd.append(specN)

                valueNN = float(cal_point)

                accuracyQ = quertstd[0]
                coil_accuracyN = quertstd[0].retunvalue(valueNN, cal_point_unit)
                coil_accuracyN = coil_accuracyN * float(no_of_turns)

                if coil_accuracyN:
                    accessories_uncertainity_accuracy.append(coil_accuracyN)

                #Uncertainity


                v1 = attached_accessories.accessories_certificate.first()
                v2 = v1.accessories_cert_item.all()

                quertstd = []
                quertstd1 = []

                cal_point = float(cal_point)*float(no_of_turns)



                for j in v2:


                    if float(cal_point) <= float(j.value_uuc):

                        if quertstd1:

                            if float(quertstd1[0].value_uuc) <= float(j.value_uuc):
                                if quertstd1:
                                    print()
                                    if float(quertstd1[0].value_uuc) >= float(j.value_uuc):
                                        quertstd1.clear()
                                        quertstd1.append(j)
                                    else:
                                        pass
                                else:
                                    pass

                        else:
                            quertstd1.append(j)

                    else:
                        pass


            elif lc_duc_unit_parameter == "AC-Current":
                accessories_master_item = AccessoryMasterSpecification.objects.filter(parameters=lc_duc_unit_parameter, instrument =attached_accessories)

                quertstd = []

                for specN in accessories_master_item:

                    unit_conv = unit_conversion[specN.range_unit][cal_point_unit]
                    new_range_from = float(specN.from_range) * unit_conv
                    new_range_to = float(specN.to_range) * unit_conv


                    if float(cal_point) >= new_range_from and float(cal_point) <= new_range_to:
                        if quertstd:
                            u_conv = unit_conversion[quertstd[0].range_unit][cal_point_unit]
                            updated_val = float(quertstd[0].to_range) * u_conv
                            if updated_val >= new_range_to:
                                quertstd.clear()
                                quertstd.append(specN)
                            else:
                                pass
                        else:
                            quertstd.append(specN)

                valueNN = float(cal_point)
                accuracyQ = quertstd[0]
                coil_accuracyN = quertstd[0].retunvalue(valueNN, cal_point_unit)
                coil_accuracyN = coil_accuracyN

                if coil_accuracyN:
                    accessories_uncertainity_accuracy.append(coil_accuracyN)

                #Uncertainity


                v1 = attached_accessories.accessories_certificate.first()
                v2 = v1.accessories_cert_item.all()

                quertstd = []
                quertstd1 = []

                cal_point = float(cal_point)*float(no_of_turns)



                for j in v2:


                    if float(cal_point) <= float(j.value_uuc):

                        if quertstd1:

                            if float(quertstd1[0].value_uuc) <= float(j.value_uuc):
                                if quertstd1:
                                    print()
                                    if float(quertstd1[0].value_uuc) >= float(j.value_uuc):
                                        quertstd1.clear()
                                        quertstd1.append(j)
                                    else:
                                        pass
                                else:
                                    pass

                        else:
                            quertstd1.append(j)

                    else:
                        pass

            else:
                pass

            itemnN = quertstd1[0]

            uncertainityN = itemnN.error
            if uncertainityN:
                accessories_uncertainity_accuracy.append(uncertainityN)


    else:
        pass


    myinstru =[]

    try:
        for i in allinstru_list:
            ids = i['instrument']
            abc = instrumentMaster.objects.get(id=ids)
            myinstru.append(abc)
    except:
        for j in allinstru_list:
            myinstru.append(j)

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
    # obs1 = round(obs1)
    listobserve = [obs1, obs2, obs3, obs4, obs5]
    ua = stdev(listobserve, ddof=1)
    uba = ua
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

    totalDict = {}
    ua = round(ua, 6)
    totalDict['ua'] = ua
    totalDict['std'] = uba

    for items in duc_unc.master_uncertainty.first().uc.all():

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
                    print(ub4)
                    if items.distribution == 'Normal':
                        myV = 2
                    elif items.distribution == 'Rectangular':
                        myV = math.sqrt(3)
                    ub4 = ub4 / myV
                    totalDict['ub4'] = ub4


    for items in duc_unc.master_uncertainty.first().ub.all():

        if items.parameters == 'uncertainty':

            instruQ = []

            for j in myinstru:
                for k in items.instrument.i_blueprint.all():
                    if j == k:
                        instruQ.append(j)


            master_used = instruQ[0]

            isInstrument = False

            if items.instrument:
                isInstrument = True
            else:
                isInstrument = False

            quertstd1 = []

            if isInstrument:
                v1 = master_used.instrument_certificate.first()
                v2 = v1.instru_cert_item.all()


                if accessories_uncertainity_accuracy:
                    if instrument_accessories:
                        attached_accessories = AccessoriesMaster.objects.get(id=int(instrument_accessories))
                        cal_point = float(cal_point)
                        if attached_accessories.id_mark == "758632":
                            no_of_turns = attached_accessories.no_of_turns
                            cal_point = float(cal_point)/float(no_of_turns)



                quertstd = []
                for i in v2:
                    if float(i.range) >= float(instru_range) and i.range_unit ==instru_range_unit and i.parameter ==lc_duc_unit_parameter:

                        if quertstd:
                            updated_val = float(quertstd[0].range)
                            if updated_val >= float(i.range):
                                # quertstd.clear()
                                quertstd.append(i)

                            else:
                                pass
                        else:
                            quertstd.append(i)


                for j in quertstd:

                    if float(cal_point) <= float(j.value_std):

                        if quertstd1:

                            if float(quertstd1[0].value_std) <= float(j.value_std):
                                if quertstd1:
                                    print()
                                    if float(quertstd1[0].value_std)>=float(j.value_std):
                                        quertstd1.clear()
                                        quertstd1.append(j)
                                    else:
                                        pass
                                else:
                                    pass

                        else:
                            quertstd1.append(j)

                    else:
                        pass

            else:
                pass






            for certitm in quertstd:
                if float(certitm.value_std) == float(cal_point) and certitm.value_std_unit == cal_point_unit:
                    correction_factor = float(certitm.value_uuc) - float(certitm.value_std)

            correction_factor_list = []

            correction_min_list = []
            correction_max_list = []

            for certitm in quertstd:
                if float(certitm.value_std) < float(cal_point) and certitm.value_std_unit == cal_point_unit:

                    correction_min_list.append(certitm)



                elif float(certitm.value_std) > float(cal_point) and certitm.value_std_unit == cal_point_unit:

                    correction_max_list.append(certitm)

            master_uncertainQ = quertstd1[0]


            master_uncert_percent = quertstd1[0].uncertain
            std_value = quertstd1[0].value_std
            std_value_unit = quertstd1[0].value_std_unit
            converted_std_value_unit = unit_conversion[std_value_unit][cal_point_unit]
            converted_std_value = float(std_value)*converted_std_value_unit
            valN = float(master_uncert_percent)*converted_std_value
            master_uncertainity = valN/100


            try :
                uncertainity_list = accessories_uncertainity_accuracy[1]
            except:
                uncertainity_list = 0


            combined_uncertainity = float(master_uncertainity) + float(uncertainity_list)





            ub1 = float(combined_uncertainity) / 2

            ub1 = round(float(ub1), 6)

            totalDict[items.name] = ub1



        elif items.parameters == 'lc':
            if items.distribution == 'Normal':
                myV = 2
            elif items.distribution == 'Rectangular':
                myV = math.sqrt(3)

            lc = float(lc_duc) / 2
            ub2 = lc / myV
            # ub2 = format(ub2,'.6f')
            ub2 = round(ub2, 6)
            totalDict[items.name] = ub2



        elif items.parameters == 'accuracy':

            for j in myinstru:
                for k in items.instrument.i_blueprint.all():
                    if j == k:
                        instruQ.append(j)


            master_used = instruQ[0]

            std_equipment = etAccessorySpecification.objects.filter(parameters=lc_duc_unit_parameter , instrument=master_used)

            quertstd = []

            for specN in std_equipment:

                unit_conv = unit_conversion[specN.range_unit][cal_point_unit]

                new_range_from = float(specN.from_range) * unit_conv
                new_range_to = float(specN.to_range) * unit_conv

                # print(new_range_from, "@@@@@@@@@@@@@@@@@@@@@@@@@@")
                # print(new_range_to, "@@@@@@@222222222@@@@@@@@@@@@@@@@@@@")
                # print(cal_point, "4444@@@@@@@3332222@@@@@@@@@@@@@@@@@@@")

                if float(cal_point) >= new_range_from and float(cal_point) <= new_range_to:
                    if quertstd:
                        u_conv = unit_conversion[quertstd[0].range_unit][cal_point_unit]
                        updated_val = float(quertstd[0].to_range) * u_conv
                        if updated_val >= new_range_to:
                            quertstd.clear()
                            quertstd.append(specN)
                        else:
                            pass
                    else:
                        quertstd.append(specN)

            valueNN = float(cal_point)
            accuracyQ = quertstd[0]

            print(accuracyQ, "ggggggggggggggggggggggggggggggggggggdddddddd")


            accuracyN = quertstd[0].retunvalue(valueNN, cal_point_unit)
            accuracydict = accuracyN


            try:
                coil_accuracy_list = accessories_uncertainity_accuracy[1]
            except:
                coil_accuracy_list = 0

            if lc_duc_unit_parameter == "DC Current":

                ub3 = float(accuracyN)+float(coil_accuracy_list)
                if items.distribution == 'Normal':
                    myV = 2
                    ub3 = ub3 / myV
                    ub3 = round(ub3, 6)
                    totalDict[items.name] = ub3

                elif items.distribution == 'Rectangular':
                    myV = math.sqrt(3)
                    ub3 = ub3 / myV
                    ub3 = round(ub3, 6)
                    totalDict[items.name] = ub3


            if lc_duc_unit_parameter == "AC - Current":

                ub3 = float(accuracyN)+float(coil_accuracy_list)
                if items.distribution == 'Normal':
                    myV = 2
                    ub3 = ub3 / myV
                    ub3 = round(ub3, 6)
                    totalDict[items.name] = ub3

                elif items.distribution == 'Rectangular':
                    myV = math.sqrt(3)
                    ub3 = ub3 / myV
                    ub3 = round(ub3, 6)
                    totalDict[items.name] = ub3



    # print("_________________")
    # print(ua)
    # print(ub1)
    # print(ub2)
    # print(ub3)
    # print(ub4)
    # print("_________________")



    sumINeed = pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)

    # print(sumINeed, "&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&*****************")
    uc = math.sqrt(sumINeed)
    uc = round(uc, 6)
    totalDict['uc'] = uc


    veff = pow(uc, 4)
    if ua != 0:
        veff = veff * 4 / pow(ua, 4)
        veff = round(veff, 6)
    else:
        veff = 'Infinity'


    totalDict['veff'] = veff


    UmV = uc * 2
    UmV = round(UmV, 6)
    totalDict['U'] = UmV

    Up = UmV * 100 / float(cal_point)
    Ue = uc * 2
    Ue = round(Ue, 6)
    totalDict['Ue'] = Ue
    Up = round(Up, 6)
    totalDict['Up'] = Up
    totalDict['accuracydict'] = accuracydict
    totalDict['accuracyQ'] = accuracyQ.id
    totalDict['master_uncertainQ'] = master_uncertainQ.id

    totalDict['master_uncertainity'] = master_uncertainity


    return totalDict



dimensions_unit_conversion = {
    "mm": {"mm":1,"µm":1000},
    "µm": {"mm":0.001,"µm":1}
}

def dimItemUncertainty(duc_id,lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2, obs3, obs4, obs5, rangeP,tempP,least_count, temp, nomUnit, obsUnit):
    duc = UUCMaster.objects.get(id=duc_id)

    multiplyer = dimensions_unit_conversion[nomUnit][obsUnit]
    print(multiplyer, ">>>>>")

    temp2 = temp

    if lc_duc:
        pass
    else:
        lc_duc=''
    obs1 = float(obs1) * multiplyer
    obs2 = float(obs2) * multiplyer
    obs3 = float(obs3) * multiplyer
    obs4 = float(obs4) * multiplyer
    obs5 = float(obs5) * multiplyer

    obsSum = obs1+obs2+obs3+obs4+obs5/5
    cal_point = float(cal_point)

    std_uuc_dff = abs(obsSum-cal_point)

    print(std_uuc_dff, "////////////////////......")

    listobserve=[obs1, obs2, obs3, obs4, obs5]
    uaa = stdev(listobserve, ddof=1)
    std = uaa
    uaaa=uaa/math.sqrt(5)


    ub1 = 0
    # temp1 = float(temp1)
    ub2=0
    ub3=0
    uc = 0
    veff = 0
    UmV = 0
    Up = 0
    ub4=0
    duc_unc = UUCMaster.objects.get(id=duc_id)

    unc_need = 0

    totalDict = {}

    for items in duc_unc.master_uncertainty.first().uc.all():

        if items.parameters=='uncertainty':

            a1 = float(items.uuc.coefficient_of_temp.linear_coeff)
            a2 = float(items.instrument_master.coefficient_i.linear_coeff)
            a3 = abs(a1+a2)
            divh = a3/2
            rangeP = items.uuc.size
            if items.distribution=='Normal':
                uncert_temp = float(items.instrument.uncertainty_access)

                ub4 = float(rangeP)*divh*uncert_temp
                ub4 = ub4/2000

            elif items.distribution=='Rectangular':
                uncert_temp = float(items.instrument.uncertainty_access)
                myV= math.sqrt(3)

                numt = rangeP*divh
                new_val = numt*uncert_temp
                ub4 = new_val/2000

            uncert_temp = uncert_temp

            totalDict[items.name] = ub4

        elif items.parameters=='accuracy':

            a1 = float(items.uuc.coefficient_of_temp.linear_coeff)
            a2 = float(items.instrument_master.coefficient_i.linear_coeff)
            a3 = abs(a1+a2)

            divh = a3/2
            # a4 = a2+a1
            rangeP = float(items.uuc.size)


            myVal = divh*rangeP


            if items.distribution=='Normal':
                uncert_temp = float(items.instrument.uncertainty_access)

                ub8 = float(rangeP)*divh*uncert_temp
                ub8 = ub4/2000

            elif items.distribution=='Rectangular':

                accuracy_temp = float(items.instrument.accuracy)
                newVal= myVal*accuracy_temp
                myV= math.sqrt(3)
                ub8 = newVal/myV/1000
                ub8 = ub8/1000

                accuracy_temp_recoreder = accuracy_temp


            totalDict[items.name] = ub8

    for items in duc_unc.master_uncertainty.first().ub.all():
        if items.parameters=='uncertainty':

            dimMasterCerti = dialGuageTester.objects.all()


            uncertainty = items.instrument.uncertainty
            itemd_unit = items.instrument.uncertainty_unit
            uncert_multi = dimensions_unit_conversion[itemd_unit][obsUnit]
            itemd = float(uncertainty) * uncert_multi

            ub1 = itemd/2
            totalDict[items.name] = ub1

        elif items.parameters=='lc':
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            if items.uuc is not None:
                lc = float(least_count)/2
            else:
                lc = float(items.instrument.lc_resolution)
            ub2=lc/myV

            totalDict[items.name] = ub2



        elif items.parameters=='change_in_room_temp':

            a1 = float(items.uuc.coefficient_of_temp.linear_coeff)
            a2 = float(items.instrument.coefficient_i.linear_coeff)
            a3 = abs(a2-a1)
            a4 = a2+a1
            abd = items.uuc.size

            ub3 = float(abd)
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            ub3 = ub3/myV
            ub3 = float(abd)*a3/myV
            totalDict[items.name] = ub3

        elif items.parameters=='difference_in_temp':
            a1 = float(items.uuc.coefficient_of_temp.linear_coeff)
            a2 = float(items.instrument.coefficient_i.linear_coeff)

            a3 = abs(a1+a2)
            divh = a3/2
            rangeP = float(items.uuc.size)
            val= divh*rangeP

            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)

            temp=1
            new_val =val*temp/myV
            ub5 = new_val/1000
            totalDict[items.name] = ub5

        elif items.parameters=='change_in_linear_thermal_coefficient':

            a1 = float(items.uuc.coefficient_of_temp.linear_coeff)
            a2 = float(items.instrument.coefficient_i.linear_coeff)
            a3 = abs(a2+a1)
            devh =a3/2
            temp=1


            rangeP = float(items.uuc.size)
            valh = divh*rangeP*0.1*temp

            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)

                newVal = valh/1000
                ub6 = newVal/myV
                totalDict[items.name] = ub6


        elif items.parameters=='accuracy':

            accuracy_master = items.instrument.accuracy

            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
                newVal = float(accuracy_master)
                ub7 = newVal/myV
                totalDict[items.name] = ub7



    testDict = totalDict

    myList = totalDict.keys()
    for item in myList:
        if 'ub' not in item:
            testDict.pop(item)

    sumINeed=0

    ua_to_add = pow(float(uaaa), 2)

    for item,value in testDict.items():
        sumINeed += pow(float(value), 2)


    uc = math.sqrt(sumINeed + ua_to_add)
    veff = pow(uc,4)
    if uaaa!=0:
        veff = veff*4/pow(uaaa,4)
    else:
        veff='NA'
    UmV = uc*2
    Up = UmV*100/float(cal_point)

    totalDict['U']=UmV
    totalDict['Up']=Up
    totalDict['ua'] = uaaa
    totalDict['uc']=uc
    totalDict['veff']=veff
    totalDict['std'] = std
    totalDict['uncertainty'] = uncertainty
    totalDict['std_uuc_dff'] = std_uuc_dff
    totalDict['accuracy_master'] = accuracy_master
    totalDict['uncert_temp'] = uncert_temp


    totalDict['avg_after_conver'] = obsSum
    totalDict['accuracy_temp_recoreder'] = accuracy_temp_recoreder



    return totalDict

weighing_unit_conversion = {
    "g": {"mg":1, "g":1000, "kg":1000},
    "mg": {"mg":1, "g":1000, "kg":1000},
    "kg": {"mg":0.001, "g":1, "kg":1000}
}


def WeighingItemUncertainty(duc_id,lc_duc, cal_point, obs1, obs2, obs3, obs4, obs5, nomUnit, obsUnit, temp, eccentricity_max_min, HR1, HR2, HR3, HR4, HR5, HR6, HR7, HR8, HR9, HR10, FR1, FR2, FR3, FR4, FR5, FR6, FR7, FR8, FR9,FR10):
    duc = UUCMaster.objects.get(id=duc_id)

    multiplyer = weighing_unit_conversion[nomUnit][obsUnit]
    eccentricity_max_min=float(eccentricity_max_min)
    temp2 = temp

    if lc_duc:
        pass
    else:
        lc_duc=''

    obs1 = float(obs1) * multiplyer
    obs2 = float(obs2) * multiplyer
    obs3 = float(obs3) * multiplyer
    obs4 = float(obs4) * multiplyer
    obs5 = float(obs5) * multiplyer

    listobserve=[obs1, obs2, obs3, obs4, obs5]
    uaa = stdev(listobserve, ddof=1)


    if HR6 != '':
        listHR = [float(HR1), float(HR2), float(HR3), float(HR4), float(HR5), float(HR6), float(HR7), float(HR8), float(HR9), float(HR10)]
        listFR = [float(FR1), float(FR2), float(FR3), float(FR4), float(FR5), float(FR6), float(FR7), float(FR8), float(FR9), float(FR10)]

    else:
        listHR = [float(HR1), float(HR2), float(HR3), float(HR4), float(HR5)]
        listFR = [float(FR1), float(FR2), float(FR3), float(FR4), float(FR5)]

    stdHR = stdev(listHR, ddof=1)
    stdFR = stdev(listFR, ddof=1)

    std_list = [uaa, stdHR, stdFR]
    maximum_std_dev = max(std_list)



    ua=uaa/math.sqrt(9)

    ub1 = 0
    # temp1 = float(temp1)
    ub2=0
    ub3=0
    uc = 0
    veff = 0
    UmV = 0
    Up = 0
    ub4=0

    duc_unc = UUCMaster.objects.get(id=duc_id)

    totalDict = {}

    for items in duc_unc.master_uncertainty.first().ub.all():



        if items.parameters=='uncertainty':
            uuc_need=0


            if items.instrument:
                isInstrument = True
            else:
                isInstrument = False

            quertstd = []

            if isInstrument:
                v1 = items.instrument.instrument_certificate.first()
                v2 = v1.wb_instru_cert_item.all()


                for i in v2:
                    mass_value = float(i.mass_value)
                    mass_value_unit = i.mass_value_unit
                    multi = weighing_unit_conversion[mass_value_unit]['g']
                    mass_value_after = mass_value * multi
                    nominal_val = float(cal_point)
                    nominal_val_unit = nomUnit
                    nom_multi = weighing_unit_conversion[nominal_val_unit]['g']
                    nominal_val_after = nominal_val*nom_multi

                    if mass_value_after >= nominal_val_after:


                        if quertstd:

                            if float(quertstd[0].mass_value) >= float(i.mass_value):
                                quertstd.clear()
                                quertstd.append(i)
                            else:
                                pass

                        else:
                            quertstd.append(i)



            if items.distribution == 'Normal':
                uncertainty = quertstd[0].uncertainity
                print(uncertainty, "uncertainty uncertainty")
                uncertainty_unit = quertstd[0].uncertainity_unit

                uncert_multi = weighing_unit_conversion[uncertainty_unit][obsUnit]
                itemd = float(uncertainty) * uncert_multi
                myV = 2
                ub1 = float(itemd)/myV
                totalDict[items.name] = ub1


        elif items.parameters=='lc':

            if items.distribution=='Normal':
                myV = 2

            elif items.distribution=='Rectangular':
                itemd = items.uuc.size
                nVal = float(itemd)/2
                myV= math.sqrt(3)
                ub2 = nVal/myV
            totalDict[items.name] = ub2



        elif items.parameters=='drift_of_the_master':

            if items.distribution == 'Normal':
                myV = 2
            elif items.distribution == 'Rectangular':
                itemd = items.instrument.drift_of_the_master
                nVal = float(itemd)*0.1
                myV = math.sqrt(3)
                ub3 =nVal / myV
            totalDict[items.name] = ub3


        elif items.parameters=='ecentricity':
            a1 = eccentricity_max_min

            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            my = myV*2
            ub4 = a1/myV

            totalDict[items.name] = ub4

        elif items.parameters=='linerity':
            a1 = float(items.uuc.linerity)

            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
                ub5 = a1/myV

            totalDict[items.name] = ub5



    testDict = totalDict

    myList = totalDict.keys()

    for item in myList:
        if 'ub' not in item:
            testDict.pop(item)
    sumINeed=0

    for item,value in testDict.items():
        sumINeed += pow(float(value), 2)

    uc = math.sqrt(sumINeed)
    veff = pow(uc,4)
    if ua!=0:
        veff = veff*4/pow(ua,4)
    else:
        veff='NA'
    UmV = uc*2
    Up = UmV*100/float(cal_point)
    totalDict['U']=UmV
    totalDict['Up']=Up
    totalDict['uc']=uc
    totalDict['veff']=veff


    return totalDict


weight_unit_conversion = {
    "g": {"mg":1000, "g":1, "kg":0.001},
    "mg": {"mg":1, "g":1000, "kg":1000000},
    "kg": {"mg":0.000001, "g":0.001, "kg":1}
}

def WeightItemUncertainty(duc_id,cal_point,lc_duc, x1, x2, x3, x4, x5, nomUnit, obsUnit):
    print(".....sksksksks.....skksks...skskksks...sksk")
    duc = UUCMaster.objects.get(id=duc_id)

    print(".....sksksksks.....skksks...skskksks...sksk")
    cal_point = float(cal_point)

    multiplyer = weight_unit_conversion[nomUnit][obsUnit]



    cal_point = float(cal_point)

    if lc_duc:
        pass
    else:
        lc_duc=''

    x1 = float(x1) * multiplyer
    x2 = float(x2) * multiplyer
    x3 = float(x3) * multiplyer
    x4 = float(x4) * multiplyer
    x5 = float(x5) * multiplyer

    listobserve=[x1, x2, x3, x4, x5]
    obs_sum = x1 + x2 + x3 + x4 + x5
    new_avg = obs_sum / 5
    erro_std_uuc = float(cal_point) - new_avg

    ua = stdev(listobserve, ddof=1)
    ua=ua/math.sqrt(10)

    ub1 = 0
    # temp1 = float(temp1)
    ub2=0
    ub3=0
    uc = 0
    veff = 0
    UmV = 0
    Up = 0
    ub4=0
    duc_unc = UUCMaster.objects.get(id=duc_id)
    unc_need = 0



    totalDict = {}




    for items in duc_unc.master_uncertainty.uc.all():

        if items.parameters=='uncertainty':


            if items.distribution=='Normal':
                lc_of_weighing = float(items.instrument.uncertainty_access)


            elif items.distribution=='lc':
                lc_of_weighing = float(items.instrument.lc_resolution)
                myV = math.sqrt(6)
                ub3 = float(lc_of_weighing)/myV

            totalDict[items.name] = ub3

        if items.parameters=='uncertainty':

            if items.distribution=='Normal':
                buogancy = float(items.instrument.buogancy_correction)


            elif items.distribution=='Rectangular':
                buogancy = float(items.instrument.buogancy_correction)
                myV = math.sqrt(buogancy)
                ub3 = myV*0.577

            totalDict[items.name] = ub4


    for items in duc_unc.master_uncertainty.first().ub.all():



        print('Vasu', items.parameters)
        if items.parameters=='uncertainty':

            if items.instrument:
                isInstrument = True
            else:
                isInstrument = False

            quertstd = []

            if isInstrument:
                v1 = items.instrument.instrument_certificate.first()
                v2 = v1.w_instru_cert_item.all()

            uuc_need=0
            itemd = items.instrument.uncertainty
            ub1 = float(itemd)/2
            totalDict[items.name] = ub1

            for i in v2:
                mass_value = float(i.mass_value)
                mass_value_unit = i.mass_value_unit
                multi = weighing_unit_conversion[mass_value_unit]['g']
                mass_value_after = mass_value * multi
                nominal_val = float(cal_point)

                nominal_val_unit = nomUnit
                nom_multi = weighing_unit_conversion[nominal_val_unit]['g']
                nominal_val_after = nominal_val * nom_multi

                print(nominal_val_after, "nominal_val_after nominal_val_after")

                if mass_value_after >= nominal_val_after:

                    if quertstd:

                        if float(quertstd[0].mass_value) >= float(i.mass_value):
                            quertstd.clear()
                            quertstd.append(i)
                        else:
                            pass

                    else:
                        quertstd.append(i)

            print(quertstd[0].uncertainity, "???????????????????{{{{{{{")



        elif items.parameters=='drift_of_the_master':
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            rt = myV*2
            itemd = items.instrument.drift_of_master

            ub2 = float(itemd)/rt

            totalDict[items.name] = ub2

        elif items.parameters=='lc':
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
                myC= math.sqrt(6)
            rt = myV*2
            itemd = items.instrument.lc_resolution
            ub3 = float(itemd)/myC

            totalDict[items.name] = ub3

        elif items.parameters=='buogancy_correction':
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
                myC= math.sqrt(6)

            rt = myV*2

            itemvt = items.instrument.correction_coefficient_vt

            itemvr = items.instrument.correction_coefficient_vr

            itemr = items.instrument.size

            cr = float(itemr)/1000
            bkk= float(cr)/float(itemvt)
            bkkk= float(cr)/float(itemvr)
            f = float(bkk)-float(bkkk)
            ff = float(f)*float(f)

            bccc = float(0.12)*float(0.12)
            bcc = float(ff)*float(bccc)

            sq = math.sqrt(bcc)
            ub4 = float(sq)*float(0.577)

            totalDict[items.name] = ub4

    testDict = totalDict

    myList = totalDict.keys()
    for item in myList:
        if 'ub' not in item:
            testDict.pop(item)


    ua_sqN = pow(ua, 2)
    sumINeed=0
    for item,value in testDict.items():
        sumINeed += pow(float(value), 2)


    uc = math.sqrt(sumINeed+ua_sqN)


    veff = pow(uc,4)

    if ua!=0:
        veff = veff*4/pow(ua,4)
    else:
        veff='NA'
    UmV = uc*2
    Up = UmV*100/0.001
    totalDict['U']=UmV
    totalDict['Up']=Up
    totalDict['uc']=uc
    totalDict['veff']=veff
    totalDict['erro_std_uuc'] = erro_std_uuc
    totalDict['ua'] = ua


    return totalDict






pressure_unit_conversion = {"Pascal":{"Pascal":1, "bar":0.00001, "psi":0.0001450377},
                            "bar" :{"Pascal":100000, "bar":1, "psi":14.503773773},
                            "psi" :{"Pascal":6894.7572932, "bar":0.0689475729, "psi":1}
                            }




def pr_ItemUncertainty(duc_id, obs1, obs2, obs3, obs4, obs5, obs6, cal_point, least_count, nomUnit, obsUnit, diff, allinstru_list):
    myinstru = []

    for i in allinstru_list:
        ids = i['instrument']
        abc = instrumentMaster.objects.get(id=ids)
        myinstru.append(abc)

    multiplyer = pressure_unit_conversion[nomUnit][obsUnit]

    if obs4 == None:

        nom_val = float(cal_point) * multiplyer
        f1 = float(obs1) * multiplyer
        f2 = float(obs2) * multiplyer
        f3 = float(obs3) * multiplyer

        dof = 3


        list = [f1, f2, f3]

        maxf = max(list)
        minf = min(list)

        hystersis = maxf-minf
        zeroOffset = maxf-minf

        avgpr = ((f1+f3)/2+f2)/2

        list_obsn = [float(f1), float(f2), float(f3)]
        obs_sum = f1 + f2 + f3
        new_avg = obs_sum / 3
        avg_after_conver = nom_val-avgpr



    elif obs5 == None:

        nom_val = float(cal_point) * multiplyer
        f1 = float(obs1) * multiplyer
        f2 = float(obs2) * multiplyer
        f3 = float(obs3) * multiplyer
        f4 = float(obs4) * multiplyer

        dof = 4

        list = [f1, f2, f3, f4]

        maxf = max(list)
        minf = min(list)

        hystersis = maxf - minf
        zeroOffset = maxf - minf

        avgpr = ((f1 + f3) / 2 + (f2+f4)/2 ) / 2

        list_obsn = [float(f1), float(f2), float(f3), float(f4)]
        obs_sum = f1 + f2 + f3 + f4
        new_avg = obs_sum / 4
        avg_after_conver = nom_val - avgpr

    else:

        nom_val = float(cal_point) * multiplyer
        f1 = float(obs1) * multiplyer
        f2 = float(obs2) * multiplyer
        f3 = float(obs3) * multiplyer
        f4 = float(obs4) * multiplyer
        f5 = float(obs5) * multiplyer
        f6 = float(obs6) * multiplyer

        dof =5

        list = [f1, f2, f3, f4, f5, f6]

        maxf = max(list)
        minf = min(list)

        hystersis = maxf - minf
        zeroOffset = maxf - minf

        avgpr = ((f1 + f3+f5) / 3 + (f2 + f4+f6) / 3) / 2
        list_obsn = [float(f1), float(f2), float(f3), float(f4), float(f5), float(f6)]
        obs_sum = f1 + f2 + f3 + f4 + f5 + f6
        new_avg = obs_sum / 6
        avg_after_conver = nom_val - avgpr

    erro_std_uuc = float(cal_point)-new_avg
    new_std =stdev(list_obsn, ddof=1)



    std_dev = new_std

    ua = std_dev / math.sqrt(6)

    print(ua)
    ub1 = 0
    ub2 = 0
    ub3 = 0
    uc = 0
    veff = 0
    UmV = 0
    Up = 0
    ub4 = 0

    totalDict = {}



    totalDict['ua'] = ua

    duc_unc = UUCMaster.objects.get(id=duc_id)

    for items in duc_unc.master_uncertainty.first().ub.all():

        if items.parameters == 'uncertainty':

            instruQ = []
            for j in myinstru:
                for k in items.instrument.i_blueprint.all():
                    if j == k:
                        instruQ.append(j)

            master_used = instruQ[0]

            #recheck again for optimization

            cert = Certificate.objects.get(instrument_cert = master_used)
            pressure_certificate = cert.pr_instru_cert_item.first()
            expended_uncertainity = pressure_certificate.aggregate(Max('uncertainity'))


            itemd = items.instrument
            # abd = itemd.uncertainty
            abd = expended_uncertainity['uncertainity__max']



            ub1 = float(abd) / 2
            ub1 = round(float(ub1), 6)
            totalDict[items.name] = ub1


        elif items.parameters == 'lc':
            itemd = items.instrument
            abd = float(least_count)

            if items.distribution == 'Normal':

                myV = 2
            elif items.distribution == 'Rectangular':
                least_count_new_values = abd/2
                valneed_inbudget = least_count_new_values
                myV = math.sqrt(3)

                ub2 = least_count_new_values/myV
                totalDict[items.name] = ub2


        elif items.parameters == 'zero_offset':

            if items.distribution == 'Normal':
                myV = 2

            elif items.distribution == 'Rectangular':
                zeroOffset = float(diff)
                myV = math.sqrt(3)

                ub3 = zeroOffset/myV
                totalDict[items.name] = ub3


        elif items.parameters == 'hysterisis':
            hystersis = hystersis

            if items.distribution == 'Normal':

                myV = 2
            elif items.distribution == 'Rectangular':

                myV = math.sqrt(3)

                ub4 = hystersis/myV
                totalDict[items.name] = ub4


    testDict = totalDict
    myList = totalDict.keys()


    sumINeed = 0
    for item, value in testDict.items():

        sumINeed += pow(float(value), 2)
    uc = math.sqrt(sumINeed)

    veff = pow(uc, 4)

    if ua != 0:
        veff = veff * 5 / pow(ua, 4)
    else:
        veff = 'Infinity'

    UmV = uc * 2

    try:
        Up = UmV * dof / float(cal_point)
        totalDict['Up'] = Up
    except:
        totalDict['Up'] = None


    totalDict['U'] = UmV

    totalDict['uc'] = uc
    totalDict['veff'] = veff
    totalDict['valneed_inbudget'] = valneed_inbudget
    totalDict['std_dev'] = std_dev
    totalDict['erro_std_uuc'] = erro_std_uuc



    totalDict['avg_after_conver'] = avg_after_conver
    totalDict['avgpr'] = avgpr
    totalDict['master_uncertainity'] = abd
    totalDict['zeroOffset'] = zeroOffset


    totalDict['hystersis'] = hystersis




    print(totalDict)

    # totalDict = {'hystersis':hystersis,'avgpr':avgpr,'avg_after_conver':avg_after_conver, 'erro_std_uuc':erro_std_uuc,'std_dev':std_dev,'U':UmV, 'ub1':ub1, 'ub2':ub2, 'Up':Up, 'ua': ua,  'uc': uc, 'veff': veff }
    return totalDict




def MassItemUncertainty(duc_id,lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2, obs3, linearity,least_count):
    duc = UUCMaster.objects.get(id=duc_id)
    if lc_duc:
        pass
    else:
        lc_duc=''
    obs1 = float(obs1)
    obs2 = float(obs2)
    obs3 = float(obs3)

    linearity = float(linearity)
    obs1 = round(obs1, 2)
    listobserve=[obs1, obs2, obs3,linearity]
    ua = stdev(listobserve, ddof=1)
    ua=ua/math.sqrt(10)

    # rangeP = float(rangeP)
    # cal_point_unit='A'

    ub1 = 0
    ub2=0
    ub3=0
    uc = 0
    veff = 0
    UmV = 0
    Up = 0
    ub4=0
    duc_unc = UUCMaster.objects.get(id=duc_id)
    unc_need = 0
    temp1=20
    # temp2 = abs((temp1)-float(temp))




    totalDict = {}
    for items in duc_unc.master_uncertainty.first().ub.all():


        if items.parameters=='drift':
            itemd = items.instrument
            myV= math.sqrt(3)

            abd=itemd.drift

            m= float(abd)/2
            ub1=m/myV
            totalDict[items.name]=ub1
            print(ub1,"satish")





        elif items.parameters=='uncertainty':
            itemd = items.instrument



            abd=itemd.uncertainty

            ub2=float(abd)/2
            totalDict[items.name]=ub2
            print(ub2,"rahul")

        elif items.parameters=='lc':
            itemd = items.instrument
            abd=itemd.lc_resolution

            myV= math.sqrt(6)

            ub3=float(abd)/myV
            totalDict[items.name]=ub3


        elif items.parameters=='linearity':
            itemd = items.instrument
            abd=itemd.linearity



            ub4=float(abd)*0.577
            print(ub4, "goku")
            totalDict[items.name]=ub4


        elif items.parameters=='eccentricity':
            itemd = items.instrument
            abd=itemd.eccentricity



            ub5=float(abd)/2
            myV= math.sqrt(3)
            ub5 = ub5/myV
            print(ub5, "nehit")
            totalDict[items.name]=ub5






            # unc_need = 0
            # # print("items-------")
            # abc = items.instrument.Mass_master_detail.all()
            #
            # for itemd in abc:
            #     if itemd.type=='1000':
            #         # print("Vasu Is a1 ", itemd.type, cal_point)
            #         # print("Vasu Is a2 ", itemd.info,cal_point_unit)
            #         # print("Vasu Is a5 ", itemd.category, lc_duc_unit_parameter)
            #
            #      if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
            #
            #         abd = itemd.uncertainty
            #         print("abc", abdasfasffafafgaag)
            #         ub1 = float(abd)/2
            #         print("abcd", ub1)
            #         # ub1 = format(ub1, 6)
            #         # ub1 = format(ub1, '.6f')
            #         ub1 = round(float(ub1), 6)
            #         # print(format(0.00001357, '.8f'))
            #         print("abcde", ub1)
        elif items.parameters=='lc':
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)

            print(lc_duc)
            print("P")
            lc = float(lc_duc)/2
            ub2=lc/myV
            # ub2 = format(ub2,'.6f')



        elif items.parameters=='accuracy':
            unc_need = 0
            abc = items.instrument.et_master_detail.all()
            for itemd in abc:
                if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
                    abd = itemd.accuracy
                    print(abd)
                    ub3 = float(abd)
                    print(ub3)
                    if items.distribution=='Normal':
                        myV = 2
                    elif items.distribution=='Rectangular':
                        myV= math.sqrt(3)
                    print(myV)
                    ub3 = ub3/myV
                    print("|||||||||||||||")
                    print(ub3)
                    # ub1 = format(ub1, 6)
                    # ub3 = format(ub3, '.6f')




    print("-----")
    # ub1 = float(ub1)
    # ub1 = round(float(ub1), 6)

    print("ua")
    print(ua)
    print("ub1")
    print(ub1)
    print("ub2")
    print(ub2)
    print("ub3")

    print("ub4", ub4)




    sumINeed= pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)

    # print(sumINeed)
    uc = math.sqrt(sumINeed)
    print("uc")
    print(uc)

    veff = pow(uc,4)
    if ua!=0:
        veff = veff*4/pow(ua,4)
    else:
        veff='NA'
    print("Veff")
    print(veff)


    UmV = uc*2
    print("umv")
    print(UmV)
    Up = UmV*100/float(cal_point)


    print("uP")
    print(Up)

    return {'U':UmV, 'Up':Up, 'ua': ua, 'ub1': ub1, 'ub2': ub2, 'ub3':ub3, 'uc': uc, 'veff': veff }
