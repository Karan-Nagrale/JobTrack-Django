from django.db import models
from django.conf import settings
from django.utils import timezone


# job application
class JobApplication(models.Model):

    # job application status
    class Status(models.TextChoices):
        APPLIED = 'Applied', 'Applied'
        INTERVIEW = 'Interview', 'Interview'
        ASSESSMENT = 'Assessment', 'Assessment'
        OFFERED = 'Offered', 'Offered'
        REJECTED = 'Rejected', 'Rejected'
        ACCEPTED = 'Accepted', 'Accepted'

    # job types
    class JobType(models.TextChoices):
        FULL_TIME = 'Full Time', 'Full Time'
        PART_TIME = 'Part Time', 'Part Time'
        INTERNSHIP = 'Internship', 'Internship'
        CONTRACT = 'Contract', 'Contract'
        FREELANCE = 'Freelance', 'Freelance'

    # user relationship
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='job_applications'
    )

    company_name = models.CharField(max_length=200)

    job_title = models.CharField(max_length=200)

    job_location = models.CharField(max_length=200)

    job_type = models.CharField(
        max_length=20,
        choices=JobType.choices,
        default=JobType.FULL_TIME
    )

    job_link = models.URLField(blank=True)

    salary = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    applied_date = models.DateField(default=timezone.localdate)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.APPLIED
    )

    description = models.TextField(blank=True)

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.job_title} at {self.company_name}"

    class Meta:
        ordering = ['-applied_date']
        verbose_name = 'Job Application'
        verbose_name_plural = 'Job Applications'

        

# interview 
class Interview(models.Model):

    # interview types
    class InterviewType(models.TextChoices):
        ONLINE = 'Online', 'Online'
        OFFLINE = 'Offline', 'Offline'
        PHONE = 'Phone', 'Phone'

    # job application relationship
    job_application = models.ForeignKey(
        JobApplication,
        on_delete=models.CASCADE,
        related_name='interviews'
    )

    round_name = models.CharField(max_length=100, blank=True)

    interview_date = models.DateField()

    interview_time = models.TimeField()

    interview_type = models.CharField(
        max_length=20,
        choices=InterviewType.choices,
        default=InterviewType.ONLINE
    )

    meeting_link = models.URLField(blank=True)

    location = models.CharField(max_length=200, blank=True)

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.round_name or 'Interview'} - {self.job_application}"
    
    class Meta:
        ordering = ['interview_date', 'interview_time']
        verbose_name = 'Interview'
        verbose_name_plural = 'Interviews'