from django.db import models
from procedure.models import ProcedureMaster

# Create your models here.

from django.db.models.functions import Lower


class UUCMaster(models.Model):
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

    mode = (
        ('Source Mode', 'Source Mode'),
        ('Measure Mode', 'Measure Mode')
    )
    instrument_name = models.CharField(max_length=200,verbose_name="Name of Instrument", null=True, blank=True)
    size = models.CharField(max_length=200,verbose_name="Range/Size" , null= True, blank=True)
    parameter = models.CharField(max_length=200,verbose_name="Parameter" , null= True, blank=True)
    ecentricity =  models.CharField(max_length=200,verbose_name="Ecentricity" , null= True, blank=True)
    linerity = models.CharField(max_length=200, verbose_name="Linerity", null=True, blank=True)
    lc_resolution = models.CharField(max_length=200,verbose_name="L.C/Resolution" , null= True, blank=True)
    coefficient_of_temp = models.ForeignKey("instrument.MaterialMaster", on_delete=models.SET_NULL,verbose_name="Coefficient of Temp",related_name="coefficient_temp",blank=True,null=True)
    # image = models.ImageField(upload_to='UUC',null= True, blank=True)
    # uncertainty = models.CharField(max_length=200,verbose_name="Uncertainty of Instrument", null=True)
    material_type =models.CharField(max_length=200,blank=True,choices=choice_clarification,default="Material/Type",null=True)
    procedure_master= models.ForeignKey("procedure.ProcedureMaster", on_delete=models.SET_NULL,verbose_name="Procedure Master",related_name="procedure",blank=True,null=True)
    Price = models.CharField(max_length=200, verbose_name="Price", null=True)
    source = models.CharField(max_length=200, blank=True, choices=mode, null=True, default="Source Mode")

    # instruments = models.ManyToManyField(instrumentMaster,verbose_name="Instruments", blank = True,related_name="UUC_intrument")

    def __str__(self):
        return str(self.instrument_name)

    class Meta:
        ordering = [Lower('instrument_name')]
class InstrumentalSpecification(models.Model):
    instrument = models.ForeignKey(UUCMaster,related_name="leads_opp",on_delete=models.CASCADE, blank=True,null=True)
    least_count = models.CharField(max_length=200,verbose_name="Least Count", null=True)
    range = models.CharField(max_length=200,verbose_name="Range" , null= True)
    Price = models.CharField(max_length=200,verbose_name="Price" , null= True)
    size = models.CharField(max_length=200,verbose_name="Size" , null= True, blank=True)
    lc_resolution = models.CharField(max_length=200,verbose_name="L.C/Resolution" , null= True)
    uncertainty = models.CharField(max_length=200,verbose_name="Uncertainty of Instrument", null=True)
    coefficient = models.CharField(max_length=200,verbose_name="Coefficient of Thermal Expansion" , null= True)
    # procedure_master= models.ForeignKey("procedure.ProcedureMaster", on_delete=models.SET_NULL,verbose_name="Procedure Master",related_name="procedure",blank=True,null=True)

    def __str__(self):
        return f'{self.instrument}'

class InstrumentType(models.Model):
    choice_material_type=(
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
    instrument_name = models.CharField(max_length=200,verbose_name="Instrument Name", null=True)
    image = models.ImageField(max_length=200,verbose_name="img_instr", null=True)
    material_type =models.CharField(max_length=200,blank=True,choices=choice_material_type,default="Material/Type",null=True)


    def __str__(self):
        return f'{self.material_type}'
