from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Product
from rest_framework.decorators import api_view
from .serializer  import PrdSerializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,\
HTTP_201_CREATED,HTTP_400_BAD_REQUEST
from rest_framework.pagination import PageNumberPagination
# Create your views here.

@login_required(login_url='loginurl')
def home(request):
    if request.method == 'GET':
        prds = Product.objects.all()

        '''print("===== PRODUCT IMAGE CHECK =====")
        for prd in prds:
            print("ID:", prd.prdno)
            print("NAME:", prd.prdname)
            print("IMAGE:", prd.picture.name)
            print("HAS IMAGE:", bool(prd.picture))
        print("===== END CHECK =====")'''

        return render(request, 'products/home.html', {'products': prds})

def detailpage(request,pk):
    if request.method=='GET':
        prd=Product.objects.get(prdno=pk)

    return render(request,'products/detail.html',{'product':prd})

@api_view(['GET','POST'])
def getproducts(request):
    if request.method=='GET':
        paginator=PageNumberPagination()
        paginator.page_size=2
        prds=Product.objects.all()
        pages=paginator.paginate_queryset(prds,request)
        #serialization
        s_obj=PrdSerializer(pages,many=True)
        return paginator.get_paginated_response(s_obj.data)
    if request.method=='POST':
        s_obj=PrdSerializer(data=request.data)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
        
@api_view(['GET','PUT','DELETE'])      
def modifyproduct(request,pk):  
    
    if request.method=='GET':
        prd=get_object_or_404(Product,pk=pk)
        if prd is None:
            return Response(status=HTTP_400_BAD_REQUEST)
        s_obj=PrdSerializer(prd)
        return Response(s_obj.data,status=HTTP_200_OK)
    if request.method=='PUT':
        prd=get_object_or_404(Product,pk=pk)
        s_obj=PrdSerializer(prd,data=request.data,partial=True)
        if s_obj.is_valid()==True:
            s_obj.save()
            return Response(status=HTTP_200_OK)

        else:
            return Response(s_obj.errors,status=HTTP_400_BAD_REQUEST)
    if request.method=='DELETE':
        prd=get_object_or_404(Product,pk=pk)
        prd.delete()
        return Response(status=HTTP_200_OK)


    


