from django.shortcuts import render, redirect, get_object_or_404
from .models import Missing_person
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.
def landing(request):
    return render(request, 'public/landing.html')

@login_required
def dashboard(request):
    return render(request, 'public/dashboard.html')

@login_required
def CaseRegister(request):
    if request.method == 'POST':
        Missing_person.objects.create(
            user=request.user,
            name=request.POST.get('name'),
            age=request.POST.get('age'),
            gender=request.POST.get('gender'),
            last_seen_location=request.POST.get('last_seen_location'),
            last_seen_date=request.POST.get('last_seen_date'),
            last_seen_time=request.POST.get('last_seen_time'),
            description=request.POST.get('description'),
            photo=request.FILES.get('photo'),
            contact_name=request.POST.get('contact_name'),
            contact_phone=request.POST.get('contact_phone'),
            contact_email=request.POST.get('contact_email')
        )
        messages.success(request, 'Case registered successfully.')
        return redirect('my_cases')
    return render(request, 'public/Caseform.html')


@login_required
def edit_case(request, pk):
    case = get_object_or_404(Missing_person, pk=pk, user=request.user)
    if request.method == 'POST':
        case.name = request.POST.get('name')
        case.age = request.POST.get('age')
        case.gender = request.POST.get('gender')
        case.last_seen_location = request.POST.get('last_seen_location')
        case.last_seen_date = request.POST.get('last_seen_date')
        case.last_seen_time = request.POST.get('last_seen_time')
        case.description = request.POST.get('description')
        case.contact_name = request.POST.get('contact_name')
        case.contact_phone = request.POST.get('contact_phone')
        case.contact_email = request.POST.get('contact_email')
        photo = request.FILES.get('photo')
        if photo:
            case.photo = photo
        case.save()
        messages.success(request, 'Case updated successfully.')
        return redirect('my_cases')
    return render(request, 'public/Caseform.html', {'case': case, 'edit_mode': True})


@login_required
def delete_case(request, pk):
    case = get_object_or_404(Missing_person, pk=pk, user=request.user)
    if request.method == 'POST':
        case.delete()
        messages.success(request, 'Case deleted successfully.')
        return redirect('my_cases')
    return render(request, 'public/confirm_delete.html', {'case': case})


@login_required
def view_case(request, pk):
    case = get_object_or_404(Missing_person, pk=pk, user=request.user)
    return render(request, 'public/case_detail.html', {'case': case})


@login_required
def heat_map(request, pk):
    case = get_object_or_404(Missing_person, pk=pk, user=request.user)
    return render(request, 'public/heat_map.html', {'case': case})


@login_required
def my_cases(request):
    cases = Missing_person.objects.filter(user=request.user)
    return render(request, 'public/MyCase.html', {'cases': cases})




