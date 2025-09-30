import pytz
from datetime import datetime
from datetime import datetime, timedelta

from django.utils.translation import ugettext_lazy as _
from django.conf import settings
import numpy as np
from uuc.models import *
from uncertanity.models import *
import math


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


def etItemUncertainty(duc_id, lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2,
                      obs3, obs4, obs5):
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
            print(abc)
            for itemd in abc:
                print(itemd.category)
                print("CAL POINT", items.distribution)
                print("CAL ", cal_point_unit)
                if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
                    abd = itemd.accuracy
                    print(abd)
                    ub4 = float(abd)
                    print(ub4)
                    if items.distribution == 'Normal':
                        myV = 2
                    elif items.distribution == 'Rectangular':
                        myV = math.sqrt(3)
                    ub4 = ub4 / myV

                    # ub1 = format(ub1, 6)
                    # ub3 = format(ub3, '.6f')
    print(ub4)
    print("THIS")
    for items in duc_unc.master_uncertainty.ub.all():

        if items.parameters == 'uncertainty':
            unc_need = 0
            print("items-------")
            abc = items.instrument.et_master_detail.all()

            for itemd in abc:
                if itemd.type == '1000':
                    print("Vasu Is a1 ", itemd.type, cal_point)
                    print("Vasu Is a2 ", itemd.info, cal_point_unit)
                    print("Vasu Is a5 ", itemd.category, lc_duc_unit_parameter)

                if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
                    abd = itemd.uncertainty
                    print("abc", abd)
                    ub1 = float(abd) / 2
                    print("abcd", ub1)
                    # ub1 = format(ub1, 6)
                    # ub1 = format(ub1, '.6f')
                    ub1 = round(float(ub1), 6)
                    # print(format(0.00001357, '.8f'))
                    print("abcde", ub1)
        elif items.parameters == 'lc':
            if items.distribution == 'Normal':
                myV = 2
            elif items.distribution == 'Rectangular':
                myV = math.sqrt(3)

            print(lc_duc)
            print("P")
            lc = float(lc_duc) / 2
            ub2 = lc / myV
            # ub2 = format(ub2,'.6f')



        elif items.parameters == 'accuracy':
            unc_need = 0
            abc = items.instrument.et_master_detail.all()
            for itemd in abc:
                if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
                    abd = itemd.accuracy
                    print(abd)
                    ub3 = float(abd)
                    print(ub3)
                    if items.distribution == 'Normal':
                        myV = 2
                    elif items.distribution == 'Rectangular':
                        myV = math.sqrt(3)
                    print(myV)
                    ub3 = ub3 / myV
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

    sumINeed = pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)

    # print(sumINeed)
    uc = math.sqrt(sumINeed)
    print("uc")
    print(uc)

    veff = pow(uc, 4)
    if ua != 0:
        veff = veff * 4 / pow(ua, 4)
    else:
        veff = 'NA'
    print("Veff")
    print(veff)

    UmV = uc * 2
    print("umv")
    print(UmV)
    Up = UmV * 100 / float(cal_point)

    print("uP")
    print(Up)

    return {'U': UmV, 'Up': Up, 'ua': ua, 'ub1': ub1, 'ub2': ub2, 'ub3': ub3, 'uc': uc, 'veff': veff}


# def etItemUncertainty(duc_id,lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2, obs3, obs4, obs5):
#     duc = UUCMaster.objects.get(id=duc_id)
#     if lc_duc:
#         pass
#     else:
#         lc_duc=''
#     obs1 = float(obs1)
#     obs2 = float(obs2)
#     obs3 = float(obs3)
#     obs4 = float(obs4)
#     obs5 = float(obs5)
#     obs1 = round(obs1, 2)
#     listobserve=[obs1, obs2, obs3, obs4, obs5]
#     ua = stdev(listobserve, ddof=1)
#     ua=ua/math.sqrt(5)
#
#
#     # cal_point_unit='A'
#
#     ub1 = 0
#     ub2=0
#     ub3=0
#     uc = 0
#     veff = 0
#     UmV = 0
#     Up = 0
#     ub4=0
#     duc_unc = UUCMaster.objects.get(id=duc_id)
#
#     for items in duc_unc.master_uncertainty.uc.all():
#         if items.parameters=='accuracy':
#             unc_need = 0
#             abc = items.instrument.et_accessory_detail.all()
#             print(abc)
#             for itemd in abc:
#                 print(itemd.category)
#                 print("CAL POINT", items.distribution)
#                 print("CAL ", cal_point_unit)
#                 if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
#                     abd = itemd.accuracy
#                     print(abd)
#                     ub4 = float(abd)
#                     print(ub4)
#                     if items.distribution=='Normal':
#                         myV = 2
#                     elif items.distribution=='Rectangular':
#                         myV= math.sqrt(3)
#                     ub4 = ub4/myV
#
#                     # ub1 = format(ub1, 6)
#                     # ub3 = format(ub3, '.6f')
#     print(ub4)
#     print("THIS")
#     for items in duc_unc.master_uncertainty.ub.all():
#
#
#         if items.parameters=='uncertainty':
#             unc_need = 0
#             print("items-------")
#             abc = items.instrument.et_master_detail.all()
#
#             for itemd in abc:
#                 if itemd.type=='1000':
#                     print("Vasu Is a1 ", itemd.type, cal_point)
#                     print("Vasu Is a2 ", itemd.info,cal_point_unit)
#                     print("Vasu Is a5 ", itemd.category, lc_duc_unit_parameter)
#
#                 if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
#
#                     abd = itemd.uncertainty
#                     print("abc", abd)
#                     ub1 = float(abd)/2
#                     print("abcd", ub1)
#                     # ub1 = format(ub1, 6)
#                     # ub1 = format(ub1, '.6f')
#                     ub1 = round(float(ub1), 6)
#                     # print(format(0.00001357, '.8f'))
#                     print("abcde", ub1)
#         elif items.parameters=='lc':
#             if items.distribution=='Normal':
#                 myV = 2
#             elif items.distribution=='Rectangular':
#                 myV= math.sqrt(3)
#
#             print(lc_duc)
#             print("P")
#             lc = (lc_duc)/2
#             ub2=lc/myV
#             # ub2 = format(ub2,'.6f')
#
#
#
#         elif items.parameters=='accuracy':
#             unc_need = 0
#             abc = items.instrument.et_master_detail.all()
#             for itemd in abc:
#                 if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
#                     abd = itemd.accuracy
#                     print(abd)
#                     ub3 = float(abd)
#                     print(ub3)
#                     if items.distribution=='Normal':
#                         myV = 2
#                     elif items.distribution=='Rectangular':
#                         myV= math.sqrt(3)
#                     print(myV)
#                     ub3 = ub3/myV
#                     print("|||||||||||||||")
#                     print(ub3)
#                     # ub1 = format(ub1, 6)
#                     # ub3 = format(ub3, '.6f')
#
#
#
#
#     print("-----")
#     # ub1 = float(ub1)
#     # ub1 = round(float(ub1), 6)
#
#     print("ua")
#     print(ua)
#     print("ub1")
#     print(ub1)
#     print("ub2")
#     print(ub2)
#     print("ub3")
#
#     print("ub4", ub4)
#
#
#
#
#     sumINeed= pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)
#
#     # print(sumINeed)
#     uc = math.sqrt(sumINeed)
#     print("uc")
#     print(uc)
#
#     veff = pow(uc,4)
#     if ua!=0:
#         veff = veff*4/pow(ua,4)
#     else:
#         veff='NA'
#     print("Veff")
#     print(veff)
#
#
#     UmV = uc*2
#     print("umv")
#     print(UmV)
#     Up = UmV*100/float(cal_point)
#
#
#     print("uP")
#     print(Up)
#
#     totalDict = {'U':UmV, 'Up':Up, 'ua': ua, 'ub1': ub1, 'ub2': ub2, 'ub3':ub3, 'uc': uc, 'veff': veff }
#     return totalDict
#
#         # elif items.parameters=='accuracy':
#         #     print("accuracy")
#         # elif items.parameters=='accuracy':
#         #     print("accuracy")
#         # elif items.parameters=='accuracy':
#         #     print("accuracy")
#         # elif items.parameters=='accuracy':
#         #     print("accuracy")
#         # elif items.parameters=='accuracy':
#         #     print("accuracy")

def dimItemUncertainty(duc_id,lc_duc, lc_duc_unit_parameter, cal_point, cal_point_unit, obs_point_unit, obs1, obs2, obs3, obs4, obs5, rangeP,temp,least_count):
    duc = UUCMaster.objects.get(id=duc_id)
    if lc_duc:
        pass
    else:
        lc_duc=''
    obs1 = float(obs1)
    obs2 = float(obs2)
    obs3 = float(obs3)
    obs4 = float(obs4)
    obs5 = float(obs5)
    obs1 = round(obs1, 2)
    listobserve=[obs1, obs2, obs3, obs4, obs5]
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
    temp2 = abs((temp1)-float(temp))




    totalDict = {}

    for items in duc_unc.master_uncertainty.uc.all():


        if items.parameters=='accuracy':
            unc_need = 0
            abc = items.instrument.et_accessory_detail.all()
            for itemd in abc:
                if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
                    abd = itemd.accuracy

                    ub4 = float(abd)

                    if items.distribution=='Normal':
                        myV = 2
                    elif items.distribution=='Rectangular':
                        myV= math.sqrt(3)
                    ub4 = ub4/myV
                    totalDict[items.name] = ub4

    for items in duc_unc.master_uncertainty.ub.all():

        print('Vasu', items.parameters)
        if items.parameters=='uncertainty':
            uuc_need=0
            abc = items.instrument.et_master_detail.all()
            for itemd in abc:
                if itemd.type == cal_point and itemd.info == cal_point_unit and itemd.category == lc_duc_unit_parameter:
                   abd = itemd.uncertainty
                   itemd = items.instrument
            # if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
            # abd = items.uncert

                   ub1 = float(abd)/2
                   ub1 = round(float(ub1), 6)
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
        elif items.parameters=='accuracy':
            unc_need = 0
            abd = itemd.accuracy
            ub3 = float(abd)
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            ub3 = ub3/myV
            totalDict[items.name] = ub3



        elif items.parameters=='change_in_room_temp':
            a1 = float(items.uuc.item_material.coefficient_of_temp)
            a2 = float(items.instrument.coefficient)
            a3 = abs(a2-a1)
            a4 = a2+a1
            abd = itemd.accuracy
            ub3 = float(abd)
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            ub3 = ub3/myV
            ub3 = float(rangeP)*a3*temp2/myV
            totalDict[items.name] = ub3


        elif items.parameters=='uncertainty_of_temp_recorder':
            print('OK')
            a1 = float(items.uuc.item_material.coefficient_of_temp)
            a2 = float(items.instrument.coefficient)
            a3 = abs(a2-a1)
            a4 = a2+a1
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            a4=a4/2
            ub3 = rangeP*a4*temp2/myV
            print(ub3)
            totalDict[items.name] = ub3


        elif items.parameters=='difference_in_temp':
            print('OK')
            a1 = float(items.uuc.item_material.coefficient_of_temp)
            a2 = float(items.instrument.coefficient)
            a3 = abs(a2-a1)
            a4 = a2+a1
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            a4=a4/2
            ub3 = rangeP*a4*temp2/myV
            print(ub3)
            totalDict[items.name] = ub3




        elif items.parameters=='change_in_linear_thermal_coefficient':
            print('OK')
            a1 = float(items.uuc.item_material.coefficient_of_temp)
            a2 = float(items.instrument.coefficient)
            a3 = abs(a2-a1)
            a4 = a2+a1
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            a4=a4/20
            ub3 = rangeP*a4*temp2/myV
            print(ub3)
            totalDict[items.name] = ub3


        elif items.parameters=='accuracy_of_temp_recorder':
            print('OK')
            a1 = float(items.uuc.item_material.coefficient_of_temp)
            a2 = float(items.instrument.coefficient)
            a3 = abs(a2-a1)
            a4 = a2+a1
            if items.distribution=='Normal':
                myV = 2
            elif items.distribution=='Rectangular':
                myV= math.sqrt(3)
            a4=a4/2
            a5=items.instrument.accuracy
            ub3 = rangeP*a4*float(a5)*temp2/myV
            print(ub3)
            totalDict[items.name] = ub3

        elif items.parameters=='accuracy_of_temp_recorder':
            abc = items.instrument.et_master_detail.all()
            for itemd in abc:
                if itemd.type==cal_point and itemd.info==cal_point_unit and itemd.category==lc_duc_unit_parameter:
                    abd = itemd.accuracy
                    ub3 = float(abd)
                    if items.distribution=='Normal':
                        myV = 2
                    elif items.distribution=='Rectangular':
                        myV= math.sqrt(3)
                    ub3 = ub3/myV
                    a4=a4/2
                    a5=items.instrument.accuracy
                    abc2=abs(t2-temp)
                    ub3 = rangeP*a4*a5*temp2/mvV
                    totalDict[items.name] = ub3

    testDict = totalDict

    myList = totalDict.keys()
    for item in myList:
        if 'ub' not in item:
            testDict.pop(item)
    sumINeed=0
    for item,value in testDict.items():
        sumINeed += pow(float(value), 2)
    # sumINeed= pow(ua, 2) + pow(ub1, 2) + pow(ub2, 2) + pow(ub3, 2) + pow(ub4, 2)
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


    # totalDict = {'U':UmV, 'Up':Up, 'ua': ua,  'uc': uc, 'veff': veff }
    return totalDict





def pr_ItemUncertainty(duc_id, obs1, obs2, obs3, obs4, obs5, obs6, cal_point):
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
                lqn = abd/2
                ub2 = lqn/myV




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
    totalDict['U'] = UmV

    totalDict['Up'] = Up
    totalDict['uc'] = uc
    totalDict['veff'] = veff

    totalDict = {'U':UmV, 'ub1':ub1, 'ub2':ub2, 'Up':Up, 'ua': ua,  'uc': uc, 'veff': veff }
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
    for items in duc_unc.master_uncertainty.ub.all():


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
