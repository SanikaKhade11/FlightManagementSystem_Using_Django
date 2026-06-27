from django.urls import path
from .views import *

urlpatterns = [
    path('login/', login_, name='login_'),
    path('register/', register, name='register'),
    path('logout/', logout_, name='logout_'),
    path('update-profile/', updateProfile, name='updateProfile'),
    path('reset-password/', resetPass, name='resetPass'),
    path('forget-password/', forgetPass, name='forgetPass'),
    path('new-password/', new_password, name='new_password'),
    path('profile/',profile, name='profile')
]