# from odoo import models, fields, api


# class equipo_prestamos(models.Model):
#     _name = 'equipo_prestamos.equipo_prestamos'
#     _description = 'equipo_prestamos.equipo_prestamos'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

