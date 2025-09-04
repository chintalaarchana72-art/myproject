from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('members/',views.all_members,name='all_members'),
    path('members/details/<int:id>',views.details,name='details'),
    # path("", views.myapp,name='myapp'),
    # path('', views.hello,name='hello'),
    path("",views.myapp,name='myapp'),
    # path('testing/',views.testing1,name='testing'),
    # path('testing/',views.testing2,name='testing'),
    # path('testing/',views.testing,name='testing'),
    path('testing/',views.combo,name='combo'),
    path('forms/',views.forms,name='form'),
    path('add/',views.add_member,name='add_members'),
    path('all/',views.all_members,name='all_members')

]