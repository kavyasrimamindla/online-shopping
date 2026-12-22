from django.urls import path
from . import views
urlpatterns=[
    path('add-cart/<int:pk>/',views.addtocart,name='addcarturl'),
    path('view-cart/',views.viewcart,name='viewcarturl'),
    path('update-cart/<int:pk>/',views.updatecart,name='updatecarturl')

]

