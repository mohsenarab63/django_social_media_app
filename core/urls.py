
from django.urls import path
from core import views

urlpatterns = [
   path('login',views.login_view,name="login"),
   path('register',views.register_view,name="register"),
   path('logout',views.logout_view,name="logout"),
   path('',views.home_view, name="home"),
]