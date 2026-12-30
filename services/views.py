from django.shortcuts import render

def service_list(request):
    healthcare_services = [
        {
            'title': 'Pharmaceutical Manufacturing',
            'description': 'Production of quality-assured formulations following strict GMP protocols.',
        },
        {
            'title': 'Quality Control & Testing',
            'description': 'Analytical testing of raw materials, in-process batches, and finished products.',
        },
        {
            'title': 'Distribution & Supply Chain',
            'description': 'Reliable logistics connecting healthcare providers and authorized distributors.',
        },
        {
            'title': 'Regulatory & Documentation Support',
            'description': 'Structured product dossiers, compliance records, and partner guidance.',
        },
    ]
    return render(request, 'services/services_list.html', {'services': healthcare_services})