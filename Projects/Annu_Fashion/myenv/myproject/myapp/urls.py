"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from .import views
from django.conf.urls.static import static

urlpatterns = [
   path('', views.index, name='home'),
   path('index/', views.index, name='index'),
   path('about/', views.about, name='about'),
#    path('contact/', views.contact, name= 'contact'),
   path('cpass/', views.cpass, name= 'cpass'),
   path('blog/', views.blog, name= 'blog'),
   path('signup/', views.signup, name= 'signup'),
   path('login/', views.login, name='login'),
   path('logout/', views.logout, name= 'logout'),
   path('fpass/', views.fpass, name= 'fpass'),
   path('otp/', views.otp, name= 'otp'),
   path('newpass/', views.newpass, name= 'newpass'),
   path('cprofile/', views.cprofile, name= 'cprofile'),
   path('shop/', views.shop, name= 'shop'),
   path('cart/', views.cart, name= 'cart'),
   path('checkout/', views.checkout, name= 'checkout'),
   path('product-single/', views.product_single, name= 'product_single'),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root= settings.MEDIA_ROOT)
