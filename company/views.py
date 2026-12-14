from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.core.mail import send_mail
from django.conf import settings

from company.models import Company
from students.models import Student, AppliedDrive
# Create your views here.

@never_cache
@login_required
def company_home(request):
    return render(request, 'company.html')

@never_cache
@login_required
def add_company(request):

    if request.method == "POST":

        company_name = request.POST.get('company_name')
        role = request.POST.get('role')
        salary = request.POST.get('salary')
        tech_stack = request.POST.get('tech_stack')
        address = request.POST.get('address')
        year_of_passing = request.POST.get('year_of_passing')

        # Create company
        Company.objects.create(
            company_name=company_name,
            role=role,
            salary=salary,
            tech_stack=tech_stack,
            address=address,
            year_of_passing=year_of_passing,
            added_by=request.user
        )

        # -----------------------------
        # Email notification
        # -----------------------------

        subject = f"New Job Alert: {role} at {company_name}"

        message = f"""
        Dear Student,
        
        We are excited to inform you that a new job opportunity has been posted on CampusHire!

        Here are the job details:

        Company Name: {company_name}
        Job Role: {role}
        Required Tech Stack: {tech_stack}
        Salary Package: {salary}
        Eligible Year of Passing: {year_of_passing}

        If this opportunity matches your qualifications and interests, log in to your CampusHire account to review the details and apply.
        Don't miss this opportunity to take the next step in your career!

        Best Regards,
        CampusHire Team
        Campus Placement and Recruitment Management System
        """

        # Get all students
        all_students = Student.objects.select_related('user').all()

        # Get student email addresses
        recipient_list = [
            student.user.email
            for student in all_students
            if student.user.email
        ]

        # Send email
        if recipient_list:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                recipient_list,
                fail_silently=False,
            )

        messages.success(
            request,
            "Company added and emails sent successfully!"
        )

        return redirect('view_company')

    return render(
        request,
        'add_company.html',
        {'action': 'Add'}
    )

@never_cache
@login_required
def view_company(request):
    companies = Company.objects.all()  # Fetch all companies
    for company in companies:
        company.auto_update_status()
    context = {'companies': companies}
    return render(request, 'view_company.html', context)

@never_cache
@login_required
def update_company(request,id):
    company = get_object_or_404(Company, id=id)
    if request.method == 'POST':
        company.company_name = request.POST.get('company_name')
        company.role = request.POST.get('role')
        company.salary = request.POST.get('salary')
        company.tech_stack = request.POST.get('tech_stack')
        company.address = request.POST.get('address')
        company.year_of_passing = request.POST.get('year_of_passing')
        company.save()
        return redirect('view_company')
    return render(request,'add_company.html',{'action':'update',"company": company})

@never_cache
@login_required
def delete_company(request,id):
    company = get_object_or_404(Company, id=id)
    company.delete()
    return redirect('view_company')

@never_cache
@login_required
def view_applied_students(request, company_id):
    company = get_object_or_404(Company, id=company_id)

    applied_students = AppliedDrive.objects.filter(company=company).select_related("student__user")

    return render(request, "view_applied_students.html", {
        "company": company,
        "applied_students": applied_students
    })
