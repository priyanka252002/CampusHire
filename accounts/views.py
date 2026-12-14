from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password
# Create your views here.
@never_cache
@login_required
def dashboard_view(request):
    return render(request,'dashboard.html')

@never_cache
@login_required
def employee_home(request):
    return render(request,'employee.html')

CustomUser = get_user_model()

@never_cache
@login_required
def add_employee(request):
    if request.method == "POST":
        username = request.POST.get('username')
        # age = request.POST.get('age')
        email = request.POST.get('email')
        # user_type = request.POST.get('user_type')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Check password match
        if password != confirm_password:
            return render(request, 'add_employee.html', {"error": "Passwords do not match!"})

        # Create User with selected user_type
        user = CustomUser(username=username, email=email, user_type='hr')
        user.password = make_password(password)
        user.save()

        messages.success(request, "User Created Successfully!")
        return redirect('view_employee')

    return render(request, 'add_employee.html', {"password": True,"action":"Add"})

@never_cache
@login_required
def view_employee(request):
    if request.user.user_type == 'admin':
        employees = CustomUser.objects.filter(user_type='hr')
        return render(request,'view_employee.html',{"employees":employees})
    # other user : show restrict messgae
    return render(request,'view_employee.html',{"error": "You do not have permission to view this page!"})

# @never_cache
# @login_required
# def update_employee(request, id):
#     employee = get_object_or_404(CustomUser, id=id)
#     if request.method == 'POST':
#         employee.name = request.POST.get("username")
#         employee.email = request.POST.get("email")
#         employee.save()
#         return redirect('view_employee')
#     return render(request,'add_employee.html',{"password":False,"action":"Update"})

@never_cache
@login_required
def update_employee(request, id):

    # Only admin can update employees
    if request.user.user_type != 'admin':
        return HttpResponse("You do not have permission to update employees.", status=403)

    # Safely find an HR employee
    employee = get_object_or_404(
        CustomUser,
        id=id,
        user_type='hr'
    )

    if request.method == 'POST':
        employee.username = request.POST.get("username")
        employee.email = request.POST.get("email")
        employee.save()

        messages.success(request, "Employee updated successfully!")
        return redirect('view_employee')

    return render(request, 'add_employee.html', {
        'employee': employee,
        'password': False,
        'action': 'Update'
    })

@never_cache
@login_required
def delete_employee(request, id):

    # Only admin can delete employees
    if request.user.user_type != 'admin':
        return HttpResponse("You do not have permission to delete employees.", status=403)

    # Safely find an HR employee
    employee = get_object_or_404(
        CustomUser,
        id=id,
        user_type='hr'
    )

    employee.delete()

    messages.success(request, "Employee deleted successfully!")
    return redirect('view_employee')

@never_cache
@login_required
def contact_admin(request):
    admins = CustomUser.objects.filter(
        user_type='admin',
        is_active=True
    ).order_by('first_name', 'last_name')

    return render(
        request,
        'contact_admin.html',
        {'admins': admins}
    )

CustomUser = get_user_model()

