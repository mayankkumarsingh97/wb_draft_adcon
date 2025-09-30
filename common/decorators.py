from django.http import HttpResponse
from django.shortcuts import redirect
from django.db.models import Q


# def unauthenticated_user(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         if request.user.is_authenticated:
#             return redirect('dashboard:dashboard')
#         else:
#             return view_func(request, *args, **kwargs)
#
#     return wrapper_func
#
#
# def allowed_users(allowed_roles=[]):
#     def decorators(view_func):
#         def wrapper_func(request, *args, **kwargs):
#             group = None
#
#             user_group = request.user.groups.all()
#             if user_group.exists():
#                 group = request.user.groups.all()[0].name
#             if 'Admin' in allowed_roles:
#                 return view_func(request, *args, **kwargs)
#             if 'Executive' in allowed_roles:
#                 return view_func(request, *args, **kwargs)
#             if 'Manager' in allowed_roles:
#                 return view_func(request, *args, **kwargs)
#             if 'Sr. Executive' in allowed_roles:
#                 return view_func(request, *args, **kwargs)
#             else:
#                 # return HttpResponse('you are not authorizer')
#                 return redirect('dashboard:dashboard')
#
#         return wrapper_func
#
#     return decorators
#
#
# def executive_only(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         group = None
#
#         if request.user.groups.exists():
#             group = request.user.groups.all()[0].name
#             print('group', group)
#         elif group == 'Executive' or group == 'Admin':
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
#
#
# def manager_only(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         group = None
#
#         if request.user.groups.exists():
#             group = request.user.groups.all()[0].name
#             print('group', group)
#         if group == 'Executive' or group == 'Sr. Executive':
#             return redirect('dashboard:dashboard')
#         elif group == 'Manager' or group == 'Admin':
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
#
# def crm_access_only(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         group = None
#         group_user = request.user.groups.all()
#
#         if group_user.exists():
#             group = request.user.groups.all()[0].name
#             print('group', group)
#         if group == 'Executive' or group == 'Sr. Executive' or group == 'Manager' or group == 'Admin':
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
#
#
# def srf_access_only(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         group = None
#         group_user = request.user.groups.all()
#
#         if group_user.exists():
#             group = request.user.groups.all()[0].name
#             print('group', group)
#         if group =='SRF'or group == 'Admin':
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
#
# #*************************************
# #*******User Access Level***************
# #********Based on office/level/division ******
# #*************************************
#
# def level_based_access_for_executive(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
#         print("all level value", level)
#         print("level permission", level[0].permission)
#         group_user = request.user.access_level.all()
#         if level[0].permission == 'Executive' or level[0].permission == 'Admin':
#             print("working")
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
#
# def level_based_access_for_manager(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
#         print("all level value", level)
#         print("level permission", level[0].permission)
#         group_user = request.user.access_level.all()
#         if level[0].permission == 'Manager' or level[0].permission == 'Admin':
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
#
#
# def level_based_access_for_all(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
#         print("all level value", level)
#         print("level permission", level[0].permission)
#         group_user = request.user.access_level.all()
#         if level.exists():
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
#
#
# def allowed_users_permission_for_level(allowed_roles=[]):
#     def decorators(view_func):
#         def wrapper_func(request, *args, **kwargs):
#             group = None
#             level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
#             print("level values: ",level[0].permission)
#             if level.exists():
#                 for item in allowed_roles:
#                     if item in level[0].permission:
#                         return view_func(request, *args, **kwargs)
#                     else:
#                         return redirect('dashboard:dashboard')
#         return wrapper_func
#
#     return decorators
#
#
# def allowed_users_permission_for_division(allowed_roles=[]):
#     def decorators(view_func):
#         def wrapper_func(request, *args, **kwargs):
#             print("params", allowed_roles)
#             level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
#             print("all level", level)
#             print("level values: ",level[0].permission)
#             if level.exists():
#                 for item in allowed_roles:
#                     if item in level[0].permission:
#                         return view_func(request, *args, **kwargs)
#                     else:
#                         return redirect('dashboard:dashboard')
#         return wrapper_func
#
#     return decorators
#
# #***********
# #***********
# # this function will be check all type permission which users have
#
# def level_based_access(view_func):
#     def wrapper_func(request, *args, **kwargs):
#         level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
#         level_len = len(level)
#         val = []
#         for i in level[:level_len]:
#             val.append(i.permission)
#
#         print("all level value", level)
#         print("all val", val)
#         group_user = request.user.access_level.all()
#         if 'Manager' in val or 'Admin' in val or 'Executive' in val:
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
# def division_based_access(view_fun):
#     def wrapper_func(request, *args, **kwargs):
#         level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
#         print("all level value", level)
#         print("level permission", level[1].permission)
#         group_user = request.user.access_level.all()
#         if level[1].permission == 'Marketing' or level[1].permission == 'Technical':
#             return view_func(request, *args, **kwargs)
#         else:
#             # return HttpResponse('You are not authorized person')
#             return redirect('dashboard:dashboard')
#
#     return wrapper_func
#
# ###################################
# ###################################
# ###################################
# ###################################
# #This will be applied on url:-
def division_based_access_for_technical(view_fun):
    def wrapper_func(request, *args, **kwargs):
        # level = request.user.access_level.filter(Q(level='OfficeAt') | Q(level='Level') | Q(level='Division'))
        # location = request.user.location.filter(Q(office_location='Delhi') | Q(office_location='Noida'))
        # division = request.user.division.filter(Q(division_name='Marketing') | Q(division_name='Technical'))
        # level = request.user.level.filter(Q(level_name='Executive') | Q(level_name='Manager') | Q(level_name='Admin'))
        # print("location", location)
        # print("division", division)
        # print("level", level)
        division = request.user.division.all()[0].division_name
        print("Test division",division)
        if division =='Technical' or request.user.is_admin == True:
            return view_fun(request, *args, **kwargs)
        else:
            # return HttpResponse('You are not authorized person')
            return redirect('dashboard:dashboard')

    return wrapper_func

#This will be applied on url:-
def division_based_access_for_marketing(view_fun):
    def wrapper_func(request, *args, **kwargs):
        division = request.user.division.all()[0].division_name
        print("Test division",division)
        if division =='Marketing' or request.user.is_admin == True:
            return view_fun(request, *args, **kwargs)
        else:
            # return HttpResponse('You are not authorized person')
            return redirect('dashboard:dashboard')

    return wrapper_func

#level will be applied on template actions, only for executive,admin
def level_based_access_for_executive(view_fun):
    def wrapper_func(request, *args, **kwargs):
        level = request.user.level.all()[0].level_name
        if level == 'Executive' or level == 'Admin':
            return view_fun(request, *args, **kwargs)
        else:
            # return HttpResponse('You are not authorized person')
            return redirect('dashboard:dashboard')

    return wrapper_func

#level will be applied on template actions, manager and admin
def level_based_access_for_manager(view_fun):
    def wrapper_func(request, *args, **kwargs):
        level = request.user.level.all()[0].level_name
        if level == 'Manager' or level == 'Admin':
            return view_fun(request, *args, **kwargs)
        else:
            # return HttpResponse('You are not authorized person')
            return redirect('dashboard:dashboard')

    return wrapper_func

#level will be applied on template actions, admin
def level_based_access_for_admin(view_fun):
    def wrapper_func(request, *args, **kwargs):
        level = request.user.level.all()[0].level_name
        if level == 'Admin':
            return view_fun(request, *args, **kwargs)
        else:
            # return HttpResponse('You are not authorized person')
            return redirect('dashboard:dashboard')
    return wrapper_func