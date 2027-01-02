{
    'name': 'PashuMitra - Pet Care Management',
    'version': '1.0.0',
    'category': 'Services',
    'summary': 'Pet Care and Veterinary Clinic Management System',

    'description': """
        PashuMitra - Pet Care & Veterinary Clinic Management
        -----------------------------------------------
        Manage:
        - Pet and Owner Records
        - Veterinary Appointments
        - Vaccinations
        - Grooming Services
        - Pet Boarding
        - Billing and Reports
    """,

    'depends': [
        'base',
        'website',
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/templates.xml',
    ],

    'assets': {
        'web.assets_frontend': [
            'pashumitra/static/src/css/style.css',
            'pashumitra/static/src/js/script.js',
        ],
    },

    'installable': True,
    'application': True,
    'auto_install': False,
}