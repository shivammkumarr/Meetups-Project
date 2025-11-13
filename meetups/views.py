from django.shortcuts import render
from .models import Meetup
from .forms import RegistrationForm
# Create your views here.

def index(request):
    meetups = Meetup.objects.all()

    return render(request, "meetups/index.html",{
        'meetups':meetups
    })


    # in meetups/views.py

from django.shortcuts import render, redirect # Make sure redirect is imported

def meetup_details(request, meetup_slug):
    try:
        selected_meetup = Meetup.objects.get(slug=meetup_slug)
        
        if request.method == 'POST':
            # This block handles the form submission
            registration_form = RegistrationForm(request.POST)
            if registration_form.is_valid():
                participant = registration_form.save()
                selected_meetup.participants.add(participant)
                # It's best practice to redirect after a successful POST
                return redirect('registration-success-page') # Make sure you have a URL named this
        else:
            # This block handles the initial GET request
            registration_form = RegistrationForm()

        # This context is now used for both GET requests and INVALID POST requests.
        # It ensures 'selected_meetup' is always available.
        context = {
            'meetup_found': True,
            'meetup': selected_meetup,
            'form': registration_form
        }
        return render(request, 'meetups/meetup-details.html', context)

    except Meetup.DoesNotExist:
        # This handles the case where the slug doesn't match any meetup
        return render(request, 'meetups/meetup-details.html', {
            'meetup_found': False
        })

    # In meetups/views.py

def registration_success_view(request):
    return render(request, 'meetups/registration-success.html') 
