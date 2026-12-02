# from odoo import http


# class VentaCelulares(http.Controller):
#     @http.route('/venta_celulares/venta_celulares', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/venta_celulares/venta_celulares/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('venta_celulares.listing', {
#             'root': '/venta_celulares/venta_celulares',
#             'objects': http.request.env['venta_celulares.venta_celulares'].search([]),
#         })

#     @http.route('/venta_celulares/venta_celulares/objects/<model("venta_celulares.venta_celulares"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('venta_celulares.object', {
#             'object': obj
#         })

