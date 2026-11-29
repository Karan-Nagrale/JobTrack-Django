from django.contrib import admin
from . models import JobApplication, Interview

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'company_name',
        'job_title',
        'user',
        'job_location',
        'job_type',
        'status',
        'applied_date',
    )
    
    list_filter = (
        'status',
        'job_type',
        'applied_date',
    )
    
    search_fields = (
        'company_name',
        'job_title',
        'job_location',
        'user__username',
    )
    
    ordering = ('-applied_date',)
    

@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = (
        'job_application',
        'round_name',
        'interview_date',
        'interview_time',
        'interview_type',
    )
    
    list_filter = (
        'interview_type',
        'interview_date',
    )
    
    search_fields = (
        'job_application__company_name',
        'job_application__job_title',
        'round_name',
    )
    
    ordering = ('interview_date', 'interview_time')
