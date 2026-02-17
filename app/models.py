from django.db import models

# Create your models here.

class FuelTypeChoises(models.TextChoices):

            # Value   representation
    PETROL='Petrol','Petrol'

    DIESEL='Diesel','Diesel'

    EV='EV','EV'

class Car(models.Model):

    name=models.CharField(max_length=15)

    brand=models.CharField(max_length=15)

    photo=models.ImageField(upload_to='car-images')

    reg_num=models.CharField(max_length=10)

    fuel_type=models.CharField(max_length=15,choices=FuelTypeChoises.choices)

    registration_date=models.DateField()

    def __str__(self):

        return self.name
    
    class Meta:

        verbose_name='Car'
        verbose_name_plural='Car'
        ordering=['id']
        # ordering=['-name']
        # ordering=['name']

class GenderChoices(models.TextChoices):

    MALE = 'Male','Male'

    FEMALE = 'Female','Female'

    OTHERS = 'Others','Others'

class PositionChoices(models.TextChoices):

    JUNIOR_DEVELOPER = 'Junior developer','Junior developer'

    MID_DEVELOPER = 'mid developer','mid developer'

    SENIOR_DEVELOPER = 'senior developer','senior developer'

class ProgrammingLanguageChoices(models.TextChoices):

    JAVA = 'java','java'

    JAVASCRIPT = 'javascript','javascript'

    PYTHON = 'python','python'


# https://media.discordapp.net/attachments/1387040417505218633/1430228438458961971/HTML-application-form.png?ex=68f90388&is=68f7b208&hm=c72eba45b7b221c633356272277c81f169b22f82fb1edb64b70291937664dcbe&=&format=webp&quality=lossless&width=556&height=346


class Application(models.Model):

    firstname = models.CharField(max_length=15)

    lastname = models.CharField(max_length=15)

    dob = models.DateField()

    age = models.CharField(max_length=2)

    gender = models.CharField(max_length=10,choices=GenderChoices.choices)

    email_address = models.EmailField()

    positions_available = models.CharField(max_length=25,choices=PositionChoices.choices)

    Programming_language = models.CharField(max_length=15,choices=ProgrammingLanguageChoices.choices)

    password = models.CharField(max_length=15)

    confirm_password = models.CharField(max_length=15)




# TASK
# https://media.discordapp.net/attachments/1387040417505218633/1430227295779557497/173225145-ec37425e-f43c-4e9e-b4b1-badae65fa309.png?ex=68f90277&is=68f7b0f7&hm=f7345faf4af81ea18032316802bcd6ffe783a5ef814e387678f015dec0d9c97e&=&format=webp&quality=lossless&width=540&height=346

class SalutationChoices(models.TextChoices):

    MR='MR','MR'

    MS='MS','MS'

class GenderChoices(models.TextChoices):

    MALE='Male','Male'

    FEMALE='Female','Female'

    OTHER='Other','Other'

class PersonalDetails(models.Model):

    salutation=models.CharField(max_length=5,choices=SalutationChoices.choices)

    firstname=models.CharField(max_length=10)

    lastname=models.CharField(max_length=15)

    gender=models.CharField(max_length=10,choices=GenderChoices.choices)

    email=models.EmailField()

    dob=models.DateField()

    address=models.TextField()

class CalculatorHistory(models.Model):

    expression=models.TextField()

    created_at=models.DateTimeField(auto_now_add=True)          #auto_now and auto_now_add      ->

    def __str__(self):
        return f'History{self.id}'
    
    class meta:

        verbose_name='calculator History'
        verbose_name_plural='calculator History'

