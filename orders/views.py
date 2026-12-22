from django.shortcuts import render,redirect
from django.views import View
from cart.models import Cart,CartItems
from .models import Orders,OrderItems
from django.db.models import Sum,Avg,Count,Min,Max,Q,F

# Create your views here.
class CheckOut(View):
    def get(self,request):
        pass
    def post(self,request):
        cartobj=Cart.objects.get(user=request.user)
        cartitems=CartItems.objects.all().filter(cart__exact=cartobj)
        orderobj=Orders.objects.create(user=request.user)
        for item in cartitems:
            OrderItems.objects.create(order=orderobj,product=item.product,quantity=item.quantity,amount=item.product.price*item.quantity)
            item.delete()
        cartobj.delete()
        return redirect('generatebillurl',ordno=orderobj.orderno)
    
class GenerateBill(View):
    def get(self,request,ordno):
        ord=Orders.objects.get(Q(orderno=ordno) & Q(user=request.user) )
        orditems=OrderItems.objects.filter(order=ord)
        total=OrderItems.objects.filter(order=ordno).aggregate(Sum('amount'))['amount__sum']
        return render(request,'orders/bill.html',{'orderitems':orditems,'total':total})




