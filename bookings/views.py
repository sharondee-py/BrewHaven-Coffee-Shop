from django.shortcuts import render, redirect
from .models import Product # Import the Product model at the top
from .models import Table, Reservation
from .forms import ReservationForm  # Import the form we just made
import datetime

# Create your views here.
def homepage(request):
    """A simple view to display the homepage."""
    # The 'render' function takes the user's request, a template name, and a context (data).
    # For now, we don't have any data to pass, so we use an empty dictionary {}.
    return render(request, 'bookings/homepage.html', {})

def about_page(request):
    """View for the about page"""
    return render(request, 'bookings/about.html')

def contact_page(request):
    """View for the contact page"""
    return render(request, 'bookings/contact.html')

def menu_page(request):
    """View for the menu page"""
    # Get all available products from the database
    products = Product.objects.filter(is_available=True)
    # Pass them to the template in a variable called 'products'
    context = {'products': products}
    return render(request, 'bookings/menu.html', context)

def reservation_success(request, reservation_id):
    """View to show after a successful reservation."""
    reservation = Reservation.objects.get(id=reservation_id)
    return render(request, 'bookings/reservation_success.html', {'reservation': reservation})

def reserve_table(request):
    """View for handling table reservations."""
    if request.method == 'POST':
        # Form was submitted
        form = ReservationForm(request.POST)
        if form.is_valid():
            # Get data from the cleaned form
            date = form.cleaned_data['date']
            time_slot = form.cleaned_data['time_slot']
            number_of_guests = form.cleaned_data['number_of_guests']
            special_requests = form.cleaned_data['special_requests']

            # Find available tables for the requested time and party size
            # First, get all tables that are marked as available and can fit the party
            available_tables = Table.objects.filter(
                is_available=True,
                capacity__gte=number_of_guests  # __gte means "greater than or equal to"
            )

            # Then, exclude tables that already have a reservation for this timeslot
            booked_tables = Reservation.objects.filter(
                date=date,
                time_slot=time_slot
            ).values_list('table_id', flat=True)  # Get just the IDs of booked tables

            # Final list of available tables
            available_tables = available_tables.exclude(id__in=booked_tables)

            if available_tables.exists():
                # Get the first available table
                table = available_tables.first()

                # Create the reservation (for now, assign it to the admin user)
                from django.contrib.auth.models import User
                # Get the first user in the database (usually your superuser)
                user = User.objects.first() # Replace 'admin' with your username

                reservation = Reservation.objects.create(
                    customer=user,
                    table=table,
                    date=date,
                    time_slot=time_slot,
                    number_of_guests=number_of_guests,
                    special_requests=special_requests,
                    status='confirmed'
                )

                # Redirect to a success page, passing the reservation ID
                return redirect('reservation_success', reservation_id=reservation.id)
            else:
                # No tables available - add an error to the form
                form.add_error(None, 'Sorry, no tables available for your selected time and party size.')
    else:
        # This is a GET request - show empty form
        form = ReservationForm()

    # Render the form page
    return render(request, 'bookings/reserve.html', {'form': form})


