from django.db import models

# Create your models here.
class catogery(models.Model):
    catid=models.IntegerField(primary_key=True)
    catname=models.CharField(max_length=20)
    def __str__(self):
        return self.catname

class Product(models.Model):
    prdno=models.IntegerField(primary_key=True)
    prdname=models.CharField(max_length=20)
    price=models.IntegerField()
    stock=models.IntegerField()
    catogery=models.ForeignKey(catogery,null=True,on_delete=models.SET_NULL)
    picture=models.ImageField(upload_to='images/',null=True)
    def __str__(self):
        return self.prdname
