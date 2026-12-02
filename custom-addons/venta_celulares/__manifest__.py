{
    'name': "Venta de Celulares",

    'summary': "Gestion de celulares a la venta",

    'description': """
Gestion centralizada de celulares disponibles y vendidos.
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    'category': 'Sales',
    'version': '0.1',
    'license': 'LGPL-3',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/views.xml',
        'views/venta_views.xml',
        'views/marca_views.xml',
        'views/templates.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
