from django.urls import path

from Public import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.CaseRegister, name='register'),
    path('my-cases/', views.my_cases, name='my_cases'),
    path('my-cases/<int:pk>/view/', views.view_case, name='view_case'),
    path('my-cases/<int:pk>/heatmap/', views.heat_map, name='heat_map'),
    path('my-cases/<int:pk>/edit/', views.edit_case, name='edit_case'),
    path('my-cases/<int:pk>/delete/', views.delete_case, name='delete_case'),
]