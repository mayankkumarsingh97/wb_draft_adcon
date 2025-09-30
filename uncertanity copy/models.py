from django.db import models

# Create your models here.


from uuc.models import UUCMaster


distribution_choice=(
   ('Normal', 'Normal'),
   ('Rectangular', 'Rectangular'),
)



name_choice=(
   ('ub1', 'ub1'),
   ('ub2', 'ub2'),
      ('ub3', 'ub3'),
      ('ub4', 'ub4'),
         ('ub5', 'ub5'),
         ('ub6', 'ub6'),
            ('ub7', 'ub7'),
            ('ub8', 'ub8'),
               ('ub9', 'ub9'),
               ('ub10', 'ub10'),
                  ('ub11', 'ub11'),
                  ('ub12', 'ub12'),
             ('ub13', 'ub13'),

)

units_mat = (
('mm', 'mm'),
('micron', 'micron'),

)

parameter_choice=(
   ('uncertainty', 'uncertainty'),
   ('accuracy', 'accuracy'),
   ('lc', 'lc'),
   ('accuracy_of_temp_recorder', 'accuracy_of_temp_recorder'),
   ('long_term_stability', 'long_term_stability'),

   ('change_in_room_temp', 'change_in_room_temp'),
   ('uncertainty_of_temp_recorder', 'uncertainty_of_temp_recorder'),
   ('uncertainty_of_temp_recorder', 'uncertainty_of_temp_recorder'),
   ('difference_in_temp', 'difference_in_temp'),
   ('change_in_linear_thermal_coefficient', 'change_in_linear_thermal_coefficient'),
)


class Uncertainty(models.Model):

    master_equipment = models.OneToOneField("uuc.UUCMaster",verbose_name="UUC Master", related_name='master_uncertainty', on_delete=models.CASCADE)
    uncertainty_no = models.CharField(max_length=100, null=True)
    # ub1 = models.ForeignKey(UncertaintyItem,verbose_name="UB1", on_delete=models.CASCADE, related_name='ub1')
    # ub2 = models.ForeignKey(UncertaintyItem,verbose_name="UB2", on_delete=models.CASCADE, related_name='ub2')
    # ub3 = models.ForeignKey(UncertaintyItem,verbose_name="UB3", on_delete=models.CASCADE, related_name='ub3')
    # ub4 = models.ForeignKey(UncertaintyItem,verbose_name="UB4", on_delete=models.CASCADE, related_name='ub4')
    # ub5 = models.ForeignKey(UncertaintyItem,verbose_name="UB5", on_delete=models.CASCADE, related_name='ub5')
    # ub6 = models.ForeignKey(UncertaintyItem,verbose_name="UB6", on_delete=models.CASCADE, related_name='ub6')
    # ub7 = models.ForeignKey(UncertaintyItem,verbose_name="UB7", on_delete=models.CASCADE, related_name='ub7')
    # ub8 = models.ForeignKey(UncertaintyItem,verbose_name="UB8", on_delete=models.CASCADE, related_name='ub8')
    # ub9 = models.ForeignKey(UncertaintyItem,verbose_name="UB9", on_delete=models.CASCADE, related_name='ub9')
    # ub10 = models.ForeignKey(UncertaintyItem,verbose_name="UB10", on_delete=models.CASCADE, related_name='ub10')
    # ub111 = models.ForeignKey(UncertaintyItem,verbose_name="UB11", on_delete=models.CASCADE, related_name='ub11')
    # ub12 = models.ForeignKey(UncertaintyItem,verbose_name="UB12", on_delete=models.CASCADE, related_name='ub12')
    # ub13 = models.ForeignKey(UncertaintyItem,verbose_name="UB13", on_delete=models.CASCADE, related_name='ub13')


    # def __str__(self):
        # return f'{self.section_no}'

class UncertaintyItem(models.Model):
    name = models.CharField(max_length=200,blank=True,choices=name_choice,default="mm",null=True)
    distribution = models.CharField(max_length=200,blank=True,choices=distribution_choice,default="mm",null=True)
    parameters = models.CharField(max_length=200,blank=True,choices=parameter_choice,default="uncertainty",null=True)
    degree_of_freedom = models.CharField(verbose_name="Degree of Freedom", blank=True, null=True, max_length=255)
    instrument = models.ForeignKey("instrument.instrumentMaster",verbose_name="Instrument Master", on_delete=models.CASCADE, null=True, blank=True)
    uuc = models.ForeignKey("uuc.UUCMaster",verbose_name="Unit Under Calibration", on_delete=models.CASCADE, null=True, blank=True)
    uncert = models.ForeignKey(Uncertainty,verbose_name="Model Uncertainty", null=True, on_delete=models.CASCADE, related_name='ub')
    def __str__(self):
        return f'{self.name}'


    def retrn_uncert(self):
        if self.distribution=='Normal':
            dist = 2
        else:
            dist = sqrt(3)
        dist = 0
        iter = self.uncert
        if iter=='uncertainty':
            pass
        elif iter=='accuracy':
            ite=self.instrument.accuracy
            ite=float(ite)
            unc = ite/dist
        elif ite=='resolution':
            ite = self.instrument


class uncertaintyOfAccessory(models.Model):
    name = models.CharField(max_length=200,blank=True,choices=name_choice,default="mm",null=True)
    distribution = models.CharField(max_length=200,blank=True,choices=distribution_choice,default="mm",null=True)
    parameters = models.CharField(max_length=200,blank=True,choices=parameter_choice,default="uncertainty",null=True)
    degree_of_freedom = models.CharField(verbose_name="Degree of Freedom", blank=True, null=True, max_length=255)
    instrument = models.ForeignKey("instrument.AccessoriesMaster",verbose_name="Accessories Master", on_delete=models.CASCADE, null=True, blank=True)
    uuc = models.ForeignKey("uuc.UUCMaster",verbose_name="Unit Under Calibration", on_delete=models.CASCADE, null=True, blank=True)
    uncert = models.ForeignKey(Uncertainty,verbose_name="Model Uncertainty", null=True, on_delete=models.CASCADE, related_name='uc')
    # def __str__(self):
    #     return f'{self.section_no}'


    def retrn_uncert(self):
        if self.distribution=='Normal':
            dist = 2
        else:
            dist = sqrt(3)
        dist = 0
        iter = self.uncert
        if iter=='uncertainty':
            pass
        elif iter=='accuracy':
            ite=self.instrument.accuracy
            ite=float(ite)
            unc = ite/dist
        elif ite=='resolution':
            ite = self.instrument
