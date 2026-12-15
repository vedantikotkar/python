from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='courses/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('enroll/<int:pk>/', views.enroll, name='enroll'),

    path('my-courses/', views.my_courses, name='my_courses'),

    path('manage/add/', views.course_add, name='course_add'),

    path(
        'manage/edit/<int:pk>/',
        views.course_edit,
        name='course_edit'
    ),

    path(
        'manage/delete/<int:pk>/',
        views.course_delete,
        name='course_delete'
    ),
]