
from django.contrib import admin
from .models import Event, Registration


class EventAdmin(admin.ModelAdmin):
    list_display = (
        'event_name',
        'event_date',
        'event_time',
        'location',
        'available_seats'
    )
    search_fields = ('event_name', 'location')
    list_filter = ('event_date',)


class RegistrationAdmin(admin.ModelAdmin):
    list_display = (
        'student_name',
        'student_email',
        'event',
        'registered_at'
    )
    search_fields = ('student_name', 'student_email')
    list_filter = ('event', 'registered_at')


admin.site.register(Event, EventAdmin)
admin.site.register(Registration, RegistrationAdmin)
