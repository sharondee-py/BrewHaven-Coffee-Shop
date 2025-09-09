from django import forms
from datetime import date


class ReservationForm(forms.Form):
    """Form for making a new reservation."""

    date = forms.DateField(
        widget=forms.SelectDateWidget(),
        initial=date.today(),
        label="Reservation Date"
    )

    time_slot = forms.ChoiceField(
        choices=[
            ('09:00:00', '9:00 AM'),
            ('10:00:00', '10:00 AM'),
            ('11:00:00', '11:00 AM'),
            ('12:00:00', '12:00 PM'),
            ('13:00:00', '1:00 PM'),
            ('14:00:00', '2:00 PM'),
            ('15:00:00', '3:00 PM'),
            ('16:00:00', '4:00 PM'),
            ('17:00:00', '5:00 PM'),
        ],
        label="Time Slot"
    )

    number_of_guests = forms.IntegerField(
        min_value=1,
        max_value=20,
        initial=2,
        label="Number of Guests"
    )

    special_requests = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Any special requirements?'}),
        required=False,
        label="Special Requests"
    )