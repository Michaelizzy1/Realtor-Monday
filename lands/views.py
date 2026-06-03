from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Land, Enquiry


def home(request):
    featured = Land.objects.filter(is_featured=True, status='available')[:3]
    stats = {
        'total_listings': Land.objects.count(),
        'available': Land.objects.filter(status='available').count(),
        'sold': Land.objects.filter(status='sold').count(),
    }
    if request.method == 'POST':
        _handle_enquiry(request, land=None)
        return redirect('home')
    return render(request, 'jaswill/home.html', {'featured': featured, 'stats': stats})


def land_list(request):
    lands = Land.objects.all()
    land_type = request.GET.get('type', '')
    status = request.GET.get('status', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')

    if land_type:
        lands = lands.filter(land_type=land_type)
    if status:
        lands = lands.filter(status=status)
    if min_price:
        lands = lands.filter(price__gte=min_price)
    if max_price:
        lands = lands.filter(price__lte=max_price)

    context = {
        'lands': lands,
        'land_types': Land.LAND_TYPE_CHOICES,
        'status_choices': Land.STATUS_CHOICES,
        'current_type': land_type,
        'current_status': status,
        'min_price': min_price,
        'max_price': max_price,
    }
    return render(request, 'jaswill/land_list.html', context)


def land_detail(request, pk):
    land = get_object_or_404(Land, pk=pk)
    related = Land.objects.filter(land_type=land.land_type, status='available').exclude(pk=pk)[:3]
    if request.method == 'POST':
        _handle_enquiry(request, land=land)
        return redirect('land_detail', pk=pk)
    return render(request, 'jaswill/land_detail.html', {'land': land, 'related': related})


def _handle_enquiry(request, land):
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    phone = request.POST.get('phone', '').strip()
    message = request.POST.get('message', '').strip()
    if name and email and message:
        Enquiry.objects.create(land=land, name=name, email=email, phone=phone, message=message)
        messages.success(request, "Thank you! Your enquiry has been received. We'll be in touch shortly.")
    else:
        messages.error(request, "Please fill in all required fields.")
