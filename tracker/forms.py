from django import forms
from .models import JobApplication, Interview


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        fields = [
            'company_name',
            'job_title',
            'job_location',
            'job_type',
            'job_link',
            'salary',
            'applied_date',
            'status',
            'description',
            'notes',
        ]
        
        widgets = {
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter company name'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter job title'}),
            'job_location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter job location'}),
            'job_type': forms.Select(attrs={'class': 'form-select'}),
            'job_link': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://example.com/job'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter expected salary'}),
            'applied_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter job description', 'rows': 4}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Enter additional notes', 'rows': 3}),
        }


class InterviewForm(forms.ModelForm):

    class Meta:
        model = Interview

        fields = [
            'job_application',
            'round_name',
            'interview_date',
            'interview_time',
            'interview_type',
            'meeting_link',
            'location',
            'notes',
        ]

        widgets = {
            'job_application': forms.Select(attrs={
                'class': 'form-select'
            }),

            'round_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Technical Round 1'
            }),

            'interview_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'interview_time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time'
            }),

            'interview_type': forms.Select(attrs={
                'class': 'form-select'
            }),

            'meeting_link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'https://meet.google.com/...'
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter interview location'
            }),

            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter interview preparation notes'
            }),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['job_application'].queryset = (
            JobApplication.objects.filter(user=user)
            if user is not None
            else JobApplication.objects.none()
        )