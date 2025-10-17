from django.db import models
from django.utils import timezone

# Create your models here.

class Xodim(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    position = models.CharField(max_length=100)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    joined_at = models.DateField(default=timezone.now, blank=True)
    city = models.CharField()
    department = models.CharField(choices=[
        ('IT', 'IT Department'),
        ('HR', 'HR Department'),
        ('Sales', 'Sales Department'),
        ('Study', 'Study Department'),
    ], default='IT')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Xodim"
        verbose_name_plural = "Xodimlar"


    
