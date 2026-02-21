"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('first',views.demo),
    path('second',views.f),
    path('third',views.fun2),
    path('product',views.product_list),
    path('read',views.reads,name='read1'),
    path('create',views.create),
    path('update/<int:id>',views.update,name='updates'),
    path('delete/<int:id>',views.delete,name='deletes'),
    path('createstu/', views.createstu, name='createstu'),  
    path('readstu/', views.readstu, name='read1'), 
    path('updates/<int:id>/', views.updatestu, name='updates'),
    path('deletestu/<int:id>/', views.deletestu, name='deletes'),
    path('createproduct/', views.createproduct, name='createproduct'),
    path('readproduct/', views.readproduct, name='readproduct'),
    path('updateproduct/<int:id>/', views.updateproduct, name='updateproduct'),
    path('deleteproduct/<int:id>/', views.deleteproduct, name='deleteproduct'),
    path('employees/', views.list_emp, name='list_emp'),
    path('employees/create/', views.create_emp, name='create_emp'),
    path('employees/update/<int:id>/', views.update_emp, name='update_emp'),
    path('employees/delete/<int:id>/', views.delete_emp, name='delete_emp'),
]
