from django.urls import path
from . import views

urlpatterns=[
      path('checkout/',views.CheckOut.as_view(),name='checkouturl'),
      path('generatebill/<int:ordno>/',views.GenerateBill.as_view(),name='generatebillurl')
]
