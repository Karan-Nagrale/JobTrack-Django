from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # authentication urls
    path('register/', views.register_view, name='register'),
    path('', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # dashboard url
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # applications urls
    path('applications/', views.application_list_view, name='application_list'),
    path('applications/add/', views.add_application_view, name='add_application'),
    path('applications/<int:pk>/', views.application_detail_view, name='application_detail'),
    path('applications/<int:pk>/edit/', views.edit_application_view, name='edit_application'),
    path('applications/<int:pk>/delete/', views.delete_application_view, name='delete_application'),
    
    # interviews urls
    path('interviews/', views.interview_list_view, name='interview_list'),
    path('interviews/add/', views.interview_create_view, name='interview_create'),
    path('interviews/<int:pk>/', views.interview_detail_view, name='interview_detail'),
    path('interviews/<int:pk>/edit/', views.interview_edit_view, name='interview_edit'),
    path('interviews/<int:pk>/delete/', views.interview_delete_view, name='interview_delete'),

    # application status update url
    path('applications/<int:pk>/update-status/', views.application_status_update_view, name='application_status_update'),
    
    # interview calendar and events urls
    path('interviews/calendar/', views.interview_calendar_view, name='interview_calendar'),
    path('interviews/events/', views.interview_events_view, name='interview_events'),

    # settings urls 
    path('settings/', views.settings_view, name='settings'),
    path('settings/password/', auth_views.PasswordChangeView.as_view(template_name='registration/password_change.html', success_url='/settings/'), name='password_change'),
]