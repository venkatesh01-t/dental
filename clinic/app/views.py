from django.shortcuts import render
from django.views import View
from django.http import HttpResponse
from django.http import JsonResponse

class index(View):
    def get(self,request):
        print("get")
        return render(request, 'base.html')
    def post(self,request):
        print("post")
        return render (request,'base.html')

# def index(request):
#     """Main shell page - loads once, never reloads"""
#     return render(request, 'base.html')



def dashboard_partial(request):
    """Dashboard content partial"""
    context = {
        'appointments_today': 24,
        'total_patients': 1847,
        'monthly_revenue': '18.5K',
        'pending_bills': 7,
    }
    return render(request, 'partials/dashboard.html', context)

class appointments_partial(View):
    def get(self,request):
        print("appp get")
        appointments = [
        {'initials': 'JD', 'name': 'John Doe', 'doctor': 'Dr. Sarah Miller', 'treatment': 'Root Canal', 'datetime': 'Jan 15, 9:00 AM', 'status': 'Confirmed', 'color': 'blue'},
        {'initials': 'MG', 'name': 'Maria Garcia', 'doctor': 'Dr. James Smith', 'treatment': 'Cleaning', 'datetime': 'Jan 15, 10:30 AM', 'status': 'In Progress', 'color': 'purple'},
        {'initials': 'RW', 'name': 'Robert Wilson', 'doctor': 'Dr. Linda Park', 'treatment': 'Implant', 'datetime': 'Jan 15, 11:45 AM', 'status': 'Pending', 'color': 'teal'},
        {'initials': 'EJ', 'name': 'Emily Johnson', 'doctor': 'Dr. James Smith', 'treatment': 'Braces Adjust', 'datetime': 'Jan 15, 2:00 PM', 'status': 'Confirmed', 'color': 'pink'},
    ]
        return render(request, 'partials/appointments.html', {'appointments': appointments})

    def post(self,request):
        print("post appp")
        print(request.POST)
        
        return JsonResponse({
            'status': 'success',
            'message': f'Appointment booked successfully for {"patient_name"}!',
            'duration': 4000,
            'closemodel':'appointmentModal'
            
        })
        # return HttpResponse("""
        #     <div class="mb-4 p-4 rounded-xl bg-green-50 text-green-700 text-sm font-medium">
        #         ✅ Appointment scheduled successfully!
        #     </div>
                            
        #     <script>
        #       setTimeout(() => closeModal('appointmentModal'), 1200);
        #     </script>
        # """)
        
        
# def appointments_partial(request):
#     """Appointments content partial"""
#     appointments = [
#         {'initials': 'JD', 'name': 'John Doe', 'doctor': 'Dr. Sarah Miller', 'treatment': 'Root Canal', 'datetime': 'Jan 15, 9:00 AM', 'status': 'Confirmed', 'color': 'blue'},
#         {'initials': 'MG', 'name': 'Maria Garcia', 'doctor': 'Dr. James Smith', 'treatment': 'Cleaning', 'datetime': 'Jan 15, 10:30 AM', 'status': 'In Progress', 'color': 'purple'},
#         {'initials': 'RW', 'name': 'Robert Wilson', 'doctor': 'Dr. Linda Park', 'treatment': 'Implant', 'datetime': 'Jan 15, 11:45 AM', 'status': 'Pending', 'color': 'teal'},
#         {'initials': 'EJ', 'name': 'Emily Johnson', 'doctor': 'Dr. James Smith', 'treatment': 'Braces Adjust', 'datetime': 'Jan 15, 2:00 PM', 'status': 'Confirmed', 'color': 'pink'},
#     ]
#     return render(request, 'partials/appointments.html', {'appointments': appointments})


def patients_partial(request):
    """Patients content partial"""
    patients = [
        {'initials': 'JD', 'name': 'John Doe', 'id': 'P-1001', 'phone': '(555) 123-4567', 'age': 34, 'gender': 'Male', 'last_visit': 'Jan 10, 2025', 'status': 'Active', 'color': 'blue'},
        {'initials': 'MG', 'name': 'Maria Garcia', 'id': 'P-1002', 'phone': '(555) 234-5678', 'age': 28, 'gender': 'Female', 'last_visit': 'Jan 12, 2025', 'status': 'Active', 'color': 'purple'},
        {'initials': 'RW', 'name': 'Robert Wilson', 'id': 'P-1003', 'phone': '(555) 345-6789', 'age': 45, 'gender': 'Male', 'last_visit': 'Dec 28, 2024', 'status': 'Active', 'color': 'teal'},
    ]
    return render(request, 'partials/patients.html', {'patients': patients})


def doctors_partial(request):
    """Doctors content partial"""
    doctors = [
        {'initials': 'SM', 'name': 'Dr. Sarah Miller', 'specialty': 'General Dentistry', 'status': 'Available Now', 'status_color': 'green', 'patients': 248, 'rating': 4.9, 'exp': '8yr', 'days': 'Mon-Fri', 'hours': '9AM - 5PM', 'gradient': 'from-teal-500 to-cyan-500', 'avatar_gradient': 'from-teal-400 to-teal-600', 'text_color': 'teal', 'badge_bg': 'teal'},
        {'initials': 'JS', 'name': 'Dr. James Smith', 'specialty': 'Orthodontics', 'status': 'In Session', 'status_color': 'amber', 'patients': 312, 'rating': 4.8, 'exp': '12yr', 'days': 'Mon-Thu', 'hours': '8AM - 4PM', 'gradient': 'from-blue-500 to-indigo-500', 'avatar_gradient': 'from-blue-400 to-blue-600', 'text_color': 'blue', 'badge_bg': 'blue'},
        {'initials': 'LP', 'name': 'Dr. Linda Park', 'specialty': 'Endodontics', 'status': 'Available Now', 'status_color': 'green', 'patients': 189, 'rating': 4.7, 'exp': '6yr', 'days': 'Tue-Sat', 'hours': '10AM - 6PM', 'gradient': 'from-purple-500 to-pink-500', 'avatar_gradient': 'from-purple-400 to-purple-600', 'text_color': 'purple', 'badge_bg': 'purple'},
    ]
    return render(request, 'partials/doctors.html', {'doctors': doctors})


def treatments_partial(request):
    """Treatments content partial"""
    treatments = [
        {'name': 'Root Canal Treatment', 'desc': 'Endodontic treatment to save infected tooth', 'price': '$800', 'duration': '60-90 min', 'color': 'teal', 'icon': 'heart'},
        {'name': 'Teeth Cleaning', 'desc': 'Professional dental cleaning and polishing', 'price': '$150', 'duration': '30-45 min', 'color': 'blue', 'icon': 'shield'},
        {'name': 'Dental Implant', 'desc': 'Permanent tooth replacement with titanium post', 'price': '$3,500', 'duration': '2-3 hrs', 'color': 'purple', 'icon': 'cube'},
        {'name': 'Teeth Whitening', 'desc': 'Professional in-office whitening treatment', 'price': '$450', 'duration': '45-60 min', 'color': 'amber', 'icon': 'sparkle'},
        {'name': 'Tooth Extraction', 'desc': 'Simple or surgical tooth removal', 'price': '$300', 'duration': '30-60 min', 'color': 'rose', 'icon': 'flask'},
        {'name': 'Orthodontics (Braces)', 'desc': 'Traditional or clear braces treatment', 'price': '$5,000', 'duration': '12-24 mo', 'color': 'indigo', 'icon': 'grid'},
    ]
    return render(request, 'partials/treatments.html', {'treatments': treatments})


def billing_partial(request):
    """Billing content partial"""
    invoices = [
        {'number': '#INV-1024', 'patient': 'John Doe', 'treatment': 'Root Canal', 'amount': '$800.00', 'date': 'Jan 10, 2025', 'status': 'Paid', 'status_color': 'green'},
        {'number': '#INV-1025', 'patient': 'Maria Garcia', 'treatment': 'Cleaning', 'amount': '$150.00', 'date': 'Jan 12, 2025', 'status': 'Pending', 'status_color': 'amber'},
        {'number': '#INV-1026', 'patient': 'Robert Wilson', 'treatment': 'Implant Consult', 'amount': '$200.00', 'date': 'Jan 13, 2025', 'status': 'Overdue', 'status_color': 'red'},
        {'number': '#INV-1027', 'patient': 'Emily Johnson', 'treatment': 'Braces Adjust', 'amount': '$350.00', 'date': 'Jan 14, 2025', 'status': 'Paid', 'status_color': 'green'},
    ]
    return render(request, 'partials/billing.html', {'invoices': invoices})


def reports_partial(request):
    """Reports content partial"""
    return render(request, 'partials/reports.html')


def settings_partial(request):
    """Settings content partial"""
    return render(request, 'partials/settings.html')
