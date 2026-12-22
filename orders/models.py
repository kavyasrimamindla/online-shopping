from django.db import models
from django.contrib.auth.models import User
from products.models import Product

# Create your models here.

class Orders(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    orderno=models.AutoField(primary_key=True)
    created_at=models.DateField(auto_now_add=True)
    status=models.CharField(max_length=20,default='Pending')

class OrderItems(models.Model):
    orderitemno=models.AutoField(primary_key=True)
    order=models.ForeignKey(Orders,on_delete=models.CASCADE)
    product=models.ForeignKey(Product,on_delete=models.SET_NULL,null=True)
    quantity=models.IntegerField()
    amount=models.IntegerField()
