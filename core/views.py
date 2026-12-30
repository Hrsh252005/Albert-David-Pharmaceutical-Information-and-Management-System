from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def activities(request):
    company_activities = [
        {
            'title': 'Quality Assurance Audits',
            'category': 'Quality',
            'summary': 'Routine internal and compliance reviews across manufacturing and storage processes.',
        },
        {
            'title': 'Medical Representative Training',
            'category': 'Training',
            'summary': 'Ongoing workshops keeping field teams updated on formulations and clinical guidelines.',
        },
        {
            'title': 'Distributor Meets',
            'category': 'Partnerships',
            'summary': 'Quarterly sessions aligning supply schedules, inventory needs, and regional distribution.',
        },
    ]
    return render(request, 'core/activities.html', {'activities': company_activities})

def contact(request):
    return render(request, 'core/contact.html')