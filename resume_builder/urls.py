from django.urls import path, include
from django.contrib.auth.views import LoginView, LogoutView  # Import LogoutView here
from resumes import views
from django.contrib import admin

urlpatterns = [
    # Home and authentication URLs
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', LoginView.as_view(template_name='resumes/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='home'), name='logout'),  # Correctly using LogoutView here
    path('home/', views.home, name='home'), 
    # Include URLs for the resumes app
    path('resumes/', include('resumes.urls')),
    path('admin/', admin.site.urls),
]