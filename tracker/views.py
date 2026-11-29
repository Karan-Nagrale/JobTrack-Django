from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone
from django.core.paginator import Paginator
from .models import JobApplication, Interview
from .forms import JobApplicationForm, InterviewForm
from django.db.models import Q, Count
from datetime import date, timedelta
from django.http import JsonResponse
from django.urls import reverse


# user registration
def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(
                request, 'Your account has been created successfully. Please login.'
            )
            return redirect('login')
    
    else:
        form = UserCreationForm()
        
    return render(request, 'registration/register.html', {
        'form':form
    })


# user login
def login_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            next_url = request.GET.get('next')
            if next_url and next_url.startswith('/') and not next_url.startswith('//'):
                return redirect(next_url)
            return redirect('dashboard')
    
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'registration/login.html')


# user logout
@login_required
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, 'You have been logged out successfully.')
        return redirect('login')
    
    return redirect('dashboard')


# dashboard
@login_required
def dashboard_view(request):
    
    applications = JobApplication.objects.filter(user=request.user)
    
    total_applications = applications.count()
    applied_count = applications.filter(status=JobApplication.Status.APPLIED).count()
    interview_count = applications.filter(status=JobApplication.Status.INTERVIEW).count()
    assessment_count = applications.filter(status=JobApplication.Status.ASSESSMENT).count()
    offered_count = applications.filter(status=JobApplication.Status.OFFERED).count()
    rejected_count = applications.filter(status=JobApplication.Status.REJECTED).count()
    accepted_count = applications.filter(status=JobApplication.Status.ACCEPTED).count()
    
    recent_applications = applications.order_by('-applied_date')[:5]
    
    upcoming_interviews = Interview.objects.filter(
        job_application__user=request.user,
        interview_date__gte=timezone.localdate()
    ).select_related('job_application').order_by('interview_date')[:5]
    
    # application status analytics
    status_data = applications.values('status').annotate(total=Count('id')).order_by('status')
    status_labels = [item['status'] for item in status_data]
    status_values = [item['total'] for item in status_data]

    # Monthly application trends (last 6 months)
    today = timezone.localdate()
    monthly_labels = []
    monthly_values = []
    for offset in range(5, -1, -1):
        month_index = today.month - 1 - offset
        year = today.year + month_index // 12
        month = month_index % 12 + 1
        monthly_count = applications.filter(applied_date__year=year, applied_date__month=month).count()
        monthly_labels.append(date(year, month, 1).strftime('%b %Y'))
        monthly_values.append(monthly_count)

    # Upcoming interviews within the next 7 days
    today = timezone.localdate()
    reminder_end_date = today + timedelta(days=7)
    upcoming_reminders = Interview.objects.filter(
        job_application__user=request.user,
        interview_date__gte=today,
        interview_date__lte=reminder_end_date
    ).select_related(
        'job_application'
    ).order_by(
        'interview_date',
        'interview_time'
    )
    
    context = {
        'total_applications': total_applications,
        'applied_count': applied_count,
        'interview_count': interview_count,
        'assessment_count': assessment_count,
        'offered_count': offered_count,
        'rejected_count': rejected_count,
        'accepted_count': accepted_count,
        'recent_applications': recent_applications,
        'upcoming_interviews': upcoming_interviews,
        'status_labels': status_labels,
        'status_values': status_values,
        'monthly_labels': monthly_labels,
        'monthly_values': monthly_values,
        'upcoming_reminders': upcoming_reminders,
    }
    return render(request, 'tracker/dashboard.html', context)


# application list view
@login_required
def application_list_view(request):
    applications = JobApplication.objects.filter(user=request.user)
    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    
    if search_query:
        applications = applications.filter(
            Q(company_name__icontains=search_query) |
            Q(job_title__icontains=search_query) | 
            Q(job_location__icontains=search_query)
        )
        
    if status_filter:
        applications = applications.filter(status=status_filter)
        
    paginator = Paginator(applications, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
        
        'status_choices': JobApplication.Status.choices,
    }
    
    return render(request, 'tracker/application_list.html', context)


# add application view
@login_required
def add_application_view(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            messages.success(request, 'Job application added successfully.')
            return redirect('application_list')
    else:
        form = JobApplicationForm()
        
    context = {
        'form': form,
        'title': 'Add Job Application',
        'button_text': 'Add Application',
    }

    return render(request, 'tracker/add_application.html', context)


# application detail view
@login_required
def application_detail_view(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    
    context = {
        'application': application,
    }
    
    return render(request, 'tracker/application_detail.html', context)


# edit application view
@login_required
def edit_application_view(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    
    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job application updated successfully.')
            return redirect('application_detail', pk=application.pk)
    else:
        form = JobApplicationForm(instance=application)
        
    context = {
        'form': form,
        'title': 'Edit Job Application',
        'button_text': 'Update Application',
    }
    
    return render(request, 'tracker/add_application.html', context)


# delete application view
@login_required
def delete_application_view(request, pk):
    application = get_object_or_404(JobApplication, pk=pk, user=request.user)
    
    if request.method == 'POST':
        application.delete()
        messages.success(request, 'Job application deleted successfully.')
        return redirect('application_list')
    
    context = {
        'application': application,
    }
    
    return render(request, 'tracker/application_confirm_delete.html', context)


# interview list view
@login_required
def interview_list_view(request):

    interviews = Interview.objects.filter(
        job_application__user=request.user
    ).select_related('job_application')

    # Search functionality
    search_query = request.GET.get('search', '')

    if search_query:
        interviews = interviews.filter(
            Q(job_application__company_name__icontains=search_query) |
            Q(job_application__job_title__icontains=search_query) |
            Q(round_name__icontains=search_query)
        )

    # Filter upcoming or past interviews
    filter_type = request.GET.get('filter', 'upcoming')

    today = timezone.localdate()

    if filter_type == 'upcoming':
        interviews = interviews.filter(
            interview_date__gte=today
        )

    elif filter_type == 'past':
        interviews = interviews.filter(
            interview_date__lt=today
        )

    # Ordering
    interviews = interviews.order_by(
        'interview_date',
        'interview_time'
    )

    # Pagination
    paginator = Paginator(interviews, 6)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'filter_type': filter_type,
    }

    return render(
        request,
        'tracker/interview_list.html',
        context
    )
    
# scheduled new interview
@login_required
def interview_create_view(request):

    if request.method == 'POST':

        form = InterviewForm(
            request.POST,
            user=request.user
        )

        if form.is_valid():

            interview = form.save()

            messages.success(
                request,
                'Interview scheduled successfully!'
            )

            return redirect(
                'interview_detail',
                pk=interview.pk
            )

    else:

        form = InterviewForm(user=request.user)

    context = {
        'form': form,
        'title': 'Schedule Interview',
        'button_text': 'Schedule Interview',
    }

    return render(
        request,
        'tracker/interview_form.html',
        context
    )
    
# interview detail view
@login_required
def interview_detail_view(request, pk):

    interview = get_object_or_404(
        Interview,
        pk=pk,
        job_application__user=request.user
    )

    context = {
        'interview': interview,
    }

    return render(
        request,
        'tracker/interview_detail.html',
        context
    )
    
# edit interview 
@login_required
def interview_edit_view(request, pk):

    interview = get_object_or_404(
        Interview,
        pk=pk,
        job_application__user=request.user
    )

    if request.method == 'POST':

        form = InterviewForm(
            request.POST,
            instance=interview,
            user=request.user
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Interview updated successfully!'
            )

            return redirect(
                'interview_detail',
                pk=interview.pk
            )

    else:

        form = InterviewForm(
            instance=interview,
            user=request.user
        )

    context = {
        'form': form,
        'title': 'Edit Interview',
        'button_text': 'Update Interview',
    }

    return render(
        request,
        'tracker/interview_form.html',
        context
    )
    
# delete interview
@login_required
def interview_delete_view(request, pk):

    interview = get_object_or_404(
        Interview,
        pk=pk,
        job_application__user=request.user
    )

    if request.method == 'POST':

        interview.delete()

        messages.success(
            request,
            'Interview deleted successfully!'
        )

        return redirect('interview_list')

    context = {
        'interview': interview,
    }

    return render(
        request,
        'tracker/interview_confirm_delete.html',
        context
    )
    

# create status update view
@login_required
def application_status_update_view(request, pk):

    application = get_object_or_404(
        JobApplication,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        new_status = request.POST.get('status')

        valid_statuses = [
            value for value, label in JobApplication.Status.choices
        ]

        if new_status in valid_statuses:

            application.status = new_status
            application.save()

            messages.success(
                request,
                'Application status updated successfully!'
            )

        else:

            messages.error(
                request,
                'Invalid application status.'
            )

    return redirect('application_list')



# interview calender view
@login_required
def interview_calendar_view(request):
    return render(request,'tracker/interview_calendar.html')

# calender events api
@login_required
def interview_events_view(request):
    interviews = Interview.objects.filter(
        job_application__user=request.user
    ).select_related('job_application')

    events = []

    for interview in interviews:
        events.append({
            'id': interview.pk,
            'title': (
                f"{interview.job_application.company_name} - "
                f"{interview.round_name or 'Interview'}"
            ),
            'start': (
                f"{interview.interview_date.isoformat()}T"
                f"{interview.interview_time.isoformat()}"
            ),
            'url': reverse(
                'interview_detail',
                args=[interview.pk]
            ),
        })

    return JsonResponse(events, safe=False)


# 
@login_required
def settings_view(request):
    return render(request, 'tracker/settings.html')