from odoo import fields, models


class Etiqueta(models.Model):
    _name = 'equipo.prestamos.etiqueta'
    _description = 'Etiqueta de equipos'
    _order = 'name'

    name = fields.Char(
        string='Nombre de la etiqueta',
        required=True
    )

    descripcion = fields.Text(
        string='Descripción'
    )

    color = fields.Integer(
        string='Color'
    )
    
    codigo = fields.Char(string='Código de etiqueta')