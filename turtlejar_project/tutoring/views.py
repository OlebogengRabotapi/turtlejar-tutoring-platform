from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Booking
from .forms import BookingForm

def dashboard(request):
    return render(request, 'tutoring/dashboard.html')

def book_tutor(request):
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            request.session['booking_data'] = form.cleaned_data
            return redirect('confirm_booking')
    else:
        form = BookingForm()
    return render(request, 'tutoring/book_tutor.html', {'form': form})

def confirm_booking(request):
    booking_data = request.session.get('booking_data')
    if not booking_data:
        return redirect('book_tutor')

    if request.method == 'POST':
        booking = Booking(
            student=request.user,
            tutor=booking_data['tutor'],
            subject=booking_data['subject'],
            time=booking_data['time'],
            notes=booking_data['notes']
        )
        booking.save()
        messages.success(request, 'Booking confirmed successfully!')
        return redirect('my_sessions')

    return render(request, 'tutoring/confirm_booking.html', {'booking': booking_data})

def my_sessions(request):
    bookings = Booking.objects.all()
    return render(request, 'tutoring/my_sessions.html', {'bookings': bookings})
