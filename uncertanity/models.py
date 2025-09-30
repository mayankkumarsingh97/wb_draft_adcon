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
   ('drift_of_the_master', 'drift_of_the_master'),
   ('ecentricity', 'ecentricity'),
   ('buogancy_correction', 'buogancy_correction'),
   ('linearity', 'linearity'),
   ('change_in_room_temp', 'change_in_room_temp'),
   ('uncertainty_of_temp_recorder', 'uncertainty_of_temp_recorder'),
   ('uncertainty_of_temp_recorder', 'uncertainty_of_temp_recorder'),
   ('difference_in_temp', 'difference_in_temp'),
   ('change_in_linear_thermal_coefficient', 'change_in_linear_thermal_coefficient'),
   ('zero_offset', 'zero_offset'),
   ('hysterisis', 'hysterisis')
)


class Uncertainty(models.Model):

    master_equipment = models.ForeignKey("uuc.UUCMaster",verbose_name="UUC Master", related_name='master_uncertainty', on_delete=models.CASCADE)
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
    parameters = models.CharField(max_length=200,blank=True,choices=parameter_choice,null=True)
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
    parameters = models.CharField(max_length=200,blank=True,choices=parameter_choice,null=True)
    degree_of_freedom = models.CharField(verbose_name="Degree of Freedom", blank=True, null=True, max_length=255)
    instrument = models.ForeignKey("instrument.AccessoriesMaster",verbose_name="Accessories Master", on_delete=models.CASCADE, null=True, blank=True)
    instrument_master = models.ForeignKey("instrument.instrumentMaster", verbose_name="Instrument Master",
                                          on_delete=models.CASCADE, null=True, blank=True)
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



range_unit_choices =(
   ('mV', 'mV'),
('V', 'V'),
('µV', 'µV'),
('mA', 'mA'),
('A', 'A'),
('µA', 'µA'),
('Ω', 'Ω'),
('kΩ', 'kΩ'),
('MΩ', 'MΩ'),

('pF', 'pF'),
('nF', 'nF'),
('µF', 'µF'),
('mF', 'mF'),
)

a_choices= (
    ('%', '%'),
    ('pmm', 'pmm')
)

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


unit_conversion= {"µV":{"µV":1, "mV":0.001, "V":0.000001},
                  "mV":{"µV":1000, "mV":1, "V":0.001},
                  "V":{"µV":1000000, "mV":1000, "V":1},

                  "µA":{"µA":1, "mA":0.001, "A":0.000001},
                  "mA":{"µA":1000, "mA":1, "A":0.001},
                  "A":{"µA":1000000, "mA":1000, "A":1},

                  "Ω":{"Ω":1, "kΩ":1000, "MΩ":1000000},
                  "kΩ":{"Ω":0.001, "kΩ":1, "MΩ":1000},
                  "MΩ":{"Ω":0.000001, "kΩ":0.001, "MΩ":1},

                  "pF":{"pF":1, "nF":0.001, "µF":0.000001, "mF":0.000000001},
                  "nF":{"pF":1000, "nF":1, "µF":0.001, "mF":0.000001},
                  "µF":{"pF":1000000, "nF":1000, "µF":1, "mF":0.001},
                  "mF":{"pF":1000000000, "nF":1000000, "µF":1000, "mF":1}
                  }

class etAccessorySpecification(models.Model):

    instrument = models.ForeignKey("instrument.instrumentMaster", verbose_name="Instrument Master", on_delete=models.CASCADE, related_name="etaccessorys"  ,null=True, blank=True)
    parameters = models.CharField(max_length=200, blank=True, choices=parameter_clarification, default="uncertainty", null=True)
    from_range = models.CharField(max_length=200, blank=True, null=True)
    to_range = models.CharField(max_length=200, blank=True, null=True)
    range_unit = models.CharField(max_length=200, blank=True, choices=range_unit_choices, default="mV", null=True)
    a_uncertainity = models.CharField(max_length=200, blank=True, null=True)
    a_uncertainity_unit = models.CharField(max_length=200, blank=True, choices=a_choices, default="%", null=True)
    b_uncertainity = models.CharField(max_length=200, blank=True, null=True)
    b_uncertainity_unit = models.CharField(max_length=200, blank=True, choices=range_unit_choices, default="%", null=True)
    least_count = models.CharField(max_length=200, blank=True, null=True)
    least_count_unit = models.CharField(max_length=200, blank=True, null=True)


    def __str__(self):
        return str(self.instrument) + " From " + str(self.from_range)+ " To " + str(self.to_range) + " " + self.range_unit

    def retunvalue(self, value, cal_point_unit):


        a_uncertainity = float(self.a_uncertainity)
        b_uncertainity = float(self.b_uncertainity)


        print(a_uncertainity, b_uncertainity, ">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>.")

        if self.a_uncertainity_unit =="%":
            x = (value * a_uncertainity) / 100
            y = b_uncertainity * unit_conversion[self.b_uncertainity_unit][cal_point_unit]
            z=x+y
        elif self.a_uncertainity_unit =="pmm":
            x = (value * a_uncertainity) / 1000000
            y = b_uncertainity * unit_conversion[self.b_uncertainity_unit][cal_point_unit]
            z=x+y
        print(z, " i am accuracy @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@#####################")
        return z


class AccessoryMasterSpecification(models.Model):

    instrument = models.ForeignKey("instrument.AccessoriesMaster", verbose_name="Accessories Master", on_delete=models.CASCADE, related_name="accessorys_master", null=True, blank=True)
    parameters = models.CharField(max_length=200, blank=True, choices=parameter_clarification, default="uncertainty", null=True)
    from_range = models.CharField(max_length=200, blank=True, null=True)
    to_range = models.CharField(max_length=200, blank=True, null=True)
    range_unit = models.CharField(max_length=200, blank=True, choices=range_unit_choices, default="mV", null=True)
    a_uncertainity = models.CharField(max_length=200, blank=True, null=True)
    a_uncertainity_unit = models.CharField(max_length=200, blank=True, choices=a_choices, default="%", null=True)
    b_uncertainity = models.CharField(max_length=200, blank=True, null=True)
    b_uncertainity_unit = models.CharField(max_length=200, blank=True, choices=range_unit_choices, default="%", null=True)
    least_count = models.CharField(max_length=200, blank=True, null=True)
    least_count_unit = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return str(self.instrument) + " From " + str(self.from_range)+ " To " + str(self.to_range) + " " + self.range_unit

    def retunvalue(self, value, cal_point_unit):

        a_uncertainity = float(self.a_uncertainity)
        b_uncertainity = float(self.b_uncertainity)
        if self.a_uncertainity_unit =="%":
            x = (value * a_uncertainity) / 100
            y = b_uncertainity * unit_conversion[self.b_uncertainity_unit][cal_point_unit]
            z=x+y
        elif self.a_uncertainity_unit =="pmm":
            x = (value * a_uncertainity) / 1000000
            y = b_uncertainity * unit_conversion[self.b_uncertainity_unit][cal_point_unit]
            z=x+y
        return z
