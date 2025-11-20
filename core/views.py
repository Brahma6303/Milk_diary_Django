from django.shortcuts import render, redirect, get_object_or_404
from .models import Farmer, MilkEntry
from .forms import FarmerForm, MilkEntryForm
from datetime import date, datetime
from calendar import monthrange
from django.contrib import messages



from collections import defaultdict

def home(request):
    selected_date_str = request.GET.get('date')
    selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date() if selected_date_str else date.today()

    entries = MilkEntry.objects.filter(date=selected_date)
    farmers = Farmer.objects.all()

    total_am = sum(e.liters for e in entries if e.shift == 'AM')
    total_pm = sum(e.liters for e in entries if e.shift == 'PM')
    total_liters = total_am + total_pm
    total_amount = sum(e.amount() for e in entries)

    farmer_entries = defaultdict(list)
    farmer_totals = defaultdict(lambda: {'am': 0, 'pm': 0, 'total': 0, 'amount': 0})

    for e in entries:
        farmer_entries[e.farmer].append(e)
        if e.shift == 'AM':
            farmer_totals[e.farmer]['am'] += e.liters
        else:
            farmer_totals[e.farmer]['pm'] += e.liters
        farmer_totals[e.farmer]['total'] += e.liters
        farmer_totals[e.farmer]['amount'] += e.amount()

    return render(request, 'core/daily_summary.html', {
        'selected_date': selected_date,
        'farmers': farmers,
        'farmer_entries': dict(farmer_entries),
        'farmer_totals': dict(farmer_totals),
        'total_am': total_am,
        'total_pm': total_pm,
        'total_liters': total_liters,
        'total_amount': total_amount
    })

def add_farmer(request):
    form = FarmerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'core/add_farmer.html', {'form': form})

def add_milk_entry(request):
    form = MilkEntryForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'core/add_milk_entry.html', {'form': form})

def farmer_detail(request, farmer_id):
    farmer = get_object_or_404(Farmer, id=farmer_id)
    entries = MilkEntry.objects.filter(farmer=farmer).order_by('-date')
    # print(entries.count())
    # Get selected period from GET param
    period = request.GET.get('period', '1-10')
    today = date.today()
    year = today.year
    month = today.month
    last_day = monthrange(year, month)[1]

    # Define calendar-based ranges
    if period == '1-10':
        start_date = date(year, month, 1)
        end_date = date(year, month, 10)
    elif period == '11-20':
        start_date = date(year, month, 11)
        end_date = date(year, month, 20)
    else:  # '21-end'
        start_date = date(year, month, 21)
        end_date = date(year, month, last_day)


    filtered_entries = entries.filter(date__range=[start_date, end_date])

    total_liters = sum(e.liters for e in filtered_entries)
    total_fat = sum(e.fat for e in filtered_entries)
    total_amount = sum(e.amount() for e in filtered_entries)
    avg_rate = round(total_amount / total_liters, 2) if total_liters else 0
    entry_count = entries.count()
    avg_fat = round(total_fat / entry_count, 2) if entry_count else 0


    return render(request, 'core/farmer_detail.html', {
        'farmer': farmer,
        'entries': entries,
        'filtered_entries': filtered_entries,
        'total_liters': total_liters,
        'total_fat': total_fat,
        'avg_rate': avg_rate,
        'avg_fat':avg_fat,
        'total_amount': total_amount,
        'start_date': start_date,
        'end_date': end_date,
        'period': period
    })


def ten_day_summary(request):
    today = date.today()
    year = today.year
    month = today.month

    # Get selected period from GET param or default to current
    period = request.GET.get('period', '1-10')

    if period == '1-10':
        start_date = date(year, month, 1)
        end_date = date(year, month, 10)
    elif period == '11-20':
        start_date = date(year, month, 11)
        end_date = date(year, month, 20)
    else:  # '21-end'
        last_day = monthrange(year, month)[1]
        start_date = date(year, month, 21)
        end_date = date(year, month, last_day)

    entries = MilkEntry.objects.filter(date__range=[start_date, end_date])

    total_liters = sum(e.liters for e in entries)
    total_fat = sum(e.fat for e in entries)
    total_amount = sum(e.amount() for e in entries)
    farmer_totals = defaultdict(lambda: {'liters': 0, 'fat': 0, 'amount': 0})
    for e in entries:
        farmer_totals[e.farmer]['liters'] += e.liters
        farmer_totals[e.farmer]['fat'] += e.fat
        farmer_totals[e.farmer]['amount'] += e.amount()

    return render(request, 'core/ten_days_summary.html', {
        'period': period,
        'start_date': start_date,
        'end_date': end_date,
        'total_liters': total_liters,
        'total_fat': total_fat,
        'total_amount': total_amount,
        'farmer_totals': dict(farmer_totals)
    })




def edit_farmer(request, farmer_id):
    farmer = get_object_or_404(Farmer, id=farmer_id)
    form = FarmerForm(request.POST or None, instance=farmer)
    if form.is_valid():
        form.save()
        return redirect('farmer_details')  # or 'farmer_detail', farmer_id=farmer.id
    return render(request, 'core/edit_farmer.html', {'form': form, 'farmer': farmer})

def edit_milk_entry(request, entry_id):
    entry = get_object_or_404(MilkEntry, id=entry_id)
    form = MilkEntryForm(request.POST or None, instance=entry)
    if form.is_valid():
        form.save()
        return redirect('home')  # or redirect to farmer_detail
    return render(request, 'core/edit_milk_entry.html', {'form': form, 'entry': entry})

def delete_milk_entry(request,id):
    entry=MilkEntry.objects.get(id=id)
    entry.delete()
    return redirect('home')

def delete_farmer(request,id):
    farmer=Farmer.objects.get(id=id)
    farmer.delete()
    return redirect('farmer_details')

def Farmer_details(request):
    farmers=Farmer.objects.all()
    return render(request,'core/farmers_details.html',{'farmers':farmers})



def search_by_serial(request):
    serial = request.GET.get('serial')
    if serial and serial.isdigit():
        try:
            farmer = Farmer.objects.get(serial_number=int(serial))
            return redirect('farmer_detail', farmer_id=farmer.id)
        except Farmer.DoesNotExist:
            messages.error(request, f"No farmer found with serial number {serial}.")
    else:
        messages.error(request, "Please enter a valid serial number.")
    return redirect('home')
 