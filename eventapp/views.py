
from django.shortcuts import render
from django.db import transaction
from django.db.models import F

from .models import Event, Registration
from .forms import RegistrationForm


def event_list(request):
    events = Event.objects.all()

    return render(request, 'eventapp/event_list.html', {
        'events': events
    })


def register_event(request):
    form = RegistrationForm()

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            event = form.cleaned_data['event']
            email = form.cleaned_data['student_email']

            already_registered = Registration.objects.filter(
                event=event,
                student_email=email
            ).exists()

            if already_registered:
                form.add_error(
                    'student_email',
                    'You have already registered for this event.'
                )

            else:
                with transaction.atomic():
                    updated = Event.objects.filter(
                        id=event.id,
                        available_seats__gt=0
                    ).update(
                        available_seats=F('available_seats') - 1
                    )

                    if updated:
                        registration = form.save(commit=False)
                        registration.save()

                        return render(
                            request,
                            'eventapp/success.html',
                            {'registration': registration}
                        )

                    form.add_error(
                        'event',
                        'Sorry, this event is full.'
                    )

    return render(request, 'eventapp/register.html', {
        'form': form
    })
