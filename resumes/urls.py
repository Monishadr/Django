from django.urls import path
from . import views

urlpatterns = [
    path('', views.resume_list, name='resume_list'),
    path('resume/new/', views.resume_form, name='resume_form'),
    path('resume/<int:resume_id>/', views.view_resume, name='view_resume'),
    path('resume/<int:resume_id>/edit/', views.update_resume, name='update_resume'),
    path('resume/<int:resume_id>/delete/', views.delete_resume, name='delete_resume'),
    path('resume/<int:resume_id>/download/', views.download_resume, name='download_resume'),
]