from django.urls import path
from .views import (
    StudentView,
    StudentCreateView,
    StudentDetailView,
    StudentUpdateView,
    StudentDeleteView,
    login_view,
    logout_view,
    signup_view,
    verify_email_view
)

urlpatterns = [
    # Asosiy sahifa (Ro'yxat)
    path('', StudentView.as_view(), name='index'),

    # Talaba bilan bog'liq amallar
    path('create/', StudentCreateView.as_view(), name='student_create'), # Mana shu qator yetishmayotgan edi
    path('student/<int:pk>/', StudentDetailView.as_view(), name='student_detail'),
    path('student/<int:pk>/update/', StudentUpdateView.as_view(), name='student_update'),
    path('student/<int:pk>/delete/', StudentDeleteView.as_view(), name='student_delete'),

    # Autentifikatsiya (Kirish/Chiqish)
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('signup/', signup_view, name='signup'),
    path('verify/', verify_email_view, name='verify_email'),
]