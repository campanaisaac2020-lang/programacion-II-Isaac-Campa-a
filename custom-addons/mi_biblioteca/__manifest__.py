{
    'name': 'Mi Biblioteca',
    'version': '1.0',
    'category': 'Education',
    'summary': 'Gestión de libros de una biblioteca',
    'author': 'Mi Biblioteca',
    'license': 'LGPL-3',
    'depends': ['base', 'mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/libro_views.xml',
    ],
    'installable': True,
    'application': True,
}
