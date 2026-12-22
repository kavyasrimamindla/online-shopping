from django.urls import path
from . import views
urlpatterns=[
    path('',views.display),
    path('hi/',views.show),
    path('calculator/',views.calculator),
    path('students/',views.students_list),
    path('welcome/',views.welcome),
    path('mtable/',views.mathtable),
    path('home/',views.home_view),
    path('about/',views.about_view),
    path('contact/',views.contact_view)
]


