from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Cart,CartItems
from products.models import Product
from django.db.models import F,Q

# Create your views here.
def addtocart(request,pk):
    if request.method=='POST':
        #insert inot cart values(reuqets.user,1)
        qty=int(request.POST['qty'])
        #insert into cart vales(user,1)
        cart_list=Cart.objects.filter(user=request.user)
        prdobj=Product.objects.get(prdno=pk)
        if len(cart_list)==0:
            cartobj=Cart.objects.create(user=request.user)
            CartItems.objects.create(cart=cartobj,product=prdobj,quantity=qty)
        else:
             CartItems.objects.create(cart=cart_list[0],product=prdobj,quantity=qty)
        return redirect('viewcarturl') 
def viewcart(request):
       if request.method=='GET':
            cartitems=[]
            cartobj=Cart.objects.filter(user=request.user)
            if len(cartobj)>0:
                 cartitems=CartItems.objects.filter(cart=list(cartobj)[0])
            return render(request,'cart/viewcart.html',{'cartitems':cartitems})
       
def updatecart(request,pk):
    if request.method=='POST':
         cartobj=Cart.objects.get(user=request.user)
         if 'inc' in request.POST:  
            CartItems.objects.filter(Q(cart=cartobj)& Q(cartitemid=pk)).update(quantity=F('quantity')+1)
         else:
            CartItems.objects.filter(Q(cart=cartobj)& Q(cartitemid=pk)).update(quantity=F('quantity')-1)
         return redirect('viewcarturl')
            

       
