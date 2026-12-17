from django.shortcuts import render

def home(request):
    context = {
        'site_name': 'Student Management Portal',
        'user_name': 'Student',
        'is_logged_in': True,
    }
    return render(request, 'students/home.html', context)

def about(request):
    context = {
        'description': 'A simple Django web application to manage student records.',
        'features': [
            'Student Registration',
            'Course Tracking',
            'Attendance Monitoring',
            'Easy Reporting',
        ],
    }
    return render(request, 'students/about.html', context)

def contact(request):
    context = {
        'email': 'students@example.com',
        'phone': '+91 98765 43210',
        'location': 'Kozhikode, Kerala',
    }
    return render(request, 'students/contact.html', context)

def student_list(request):
    context = {
        'students': [
            {'name': 'Arjun', 'course': 'MCA', 'passed': True},
            {'name': 'Meera', 'course': 'BCA', 'passed': True},
            {'name': 'Rahul', 'course': 'BSc CS', 'passed': False},
        ]
    }
    return render(request, 'students/student_list.html', context)