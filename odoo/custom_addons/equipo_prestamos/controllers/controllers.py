# from odoo import http


# class EquipoPrestamos(http.Controller):
#     @http.route('/equipo_prestamos/equipo_prestamos', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/equipo_prestamos/equipo_prestamos/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('equipo_prestamos.listing', {
#             'root': '/equipo_prestamos/equipo_prestamos',
#             'objects': http.request.env['equipo_prestamos.equipo_prestamos'].search([]),
#         })

#     @http.route('/equipo_prestamos/equipo_prestamos/objects/<model("equipo_prestamos.equipo_prestamos"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('equipo_prestamos.object', {
#             'object': obj
#         })

