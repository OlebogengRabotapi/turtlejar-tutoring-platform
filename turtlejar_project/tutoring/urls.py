from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('book/', views.book_tutor, name='book_tutor'),
    path('confirm/', views.confirm_booking, name='confirm_booking'),
    path('my-sessions/', views.my_sessions, name='my_sessions'),
]
