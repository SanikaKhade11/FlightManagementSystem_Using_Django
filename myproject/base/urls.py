from django.urls import path
from .views import *

urlpatterns=[
    path('',home, name='home'),
    path('booking/',booking, name='booking'),
    path('history/',history,name='history'),
    path('about/',about,name='about'),
    path('bookNow/<int:id>',bookNow, name= 'bookNow'),
    path('support/',support,name='support'),
    path('updateDetail/<int:id>', updateDetail, name='updateDetail'),
]