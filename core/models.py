from django.db import models



class Farmer(models.Model):
    name = models.CharField(max_length=100)
    serial_number=models.IntegerField(null=True,unique=True)

    def __str__(self):
        return self.name

class MilkEntry(models.Model):
    SHIFT_CHOICES = [('AM', 'AM'), ('PM', 'PM')]

    farmer = models.ForeignKey(Farmer, on_delete=models.CASCADE)
    date = models.DateField()
    shift = models.CharField(max_length=2, choices=SHIFT_CHOICES)
    liters = models.DecimalField(max_digits=4,decimal_places=1,null=True)
    fat = models.DecimalField(max_digits=4,decimal_places=1,null=True)
    rate = models.DecimalField(max_digits=4,decimal_places=2,null=True)

    def amount(self):
        return self.liters * self.fat * self.rate