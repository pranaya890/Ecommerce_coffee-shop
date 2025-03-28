from django.contrib import admin
from django.urls import path
from .views.home import Index , store
from .views.signup import Signup
from .views.login import Login , logout
from .views.cart import Cart
from .views.search import search
from .views.checkout import CheckOut
from .views.orders import OrderView
from .middlewares.auth import  auth_middleware
from .views.home import about_us,terms_and_conditions,products,services,locations,blog




urlpatterns = [
    path('', Index.as_view(), name='homepage'),
    path('store', store , name='store'),
    path('search', search, name='search'),
    path('signup', Signup.as_view(), name='signup'),
    path('login', Login.as_view(), name='login'),
    path('logout', logout , name='logout'),
    path('cart', auth_middleware(Cart.as_view()) , name='cart'),
    path('check-out', CheckOut.as_view() , name='checkout'),
    path('orders', auth_middleware(OrderView.as_view()), name='orders'),
    path('about-us/', about_us, name='about_us'),
    path('terms-and-conditions/', terms_and_conditions, name='terms_and_conditions'),
    path('services/', services, name='services'),  # URL for the services page
    path('locations/', locations, name='locations'),
    path('blog/',blog,name='blog')
]
