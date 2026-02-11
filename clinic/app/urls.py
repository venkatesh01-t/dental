from django.urls import path
from .views import *

app_name = 'clinic'

urlpatterns = [
    # Main shell page
    path('', index.as_view(), name='index'),

    # HTMX partial views (loaded dynamically without page reload)
    path('partials/dashboard/', dashboard_partial, name='dashboard_partial'),
    path('partials/appointments/', appointments_partial.as_view(), name='appointments_partial'),
    path('partials/patients/', patients_partial, name='patients_partial'),
    path('partials/doctors/', doctors_partial, name='doctors_partial'),
    path('partials/treatments/', treatments_partial, name='treatments_partial'),
    path('partials/billing/', billing_partial, name='billing_partial'),
    path('partials/reports/', reports_partial, name='reports_partial'),
    path('partials/settings/', settings_partial, name='settings_partial'),
]
