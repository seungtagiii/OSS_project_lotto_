from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.buy_ticket, name='buy_ticket'),
    path('admin-draw/', views.admin_draw, name='admin_draw'),
    
    # 장고 내장 인증 뷰 직접 연결
    path('login/', auth_views.LoginView.as_view(template_name='admin/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/lotto/login/'), name='logout'),   
]