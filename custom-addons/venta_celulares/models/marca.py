# models/marca.py
from odoo import fields, models


class Marca(models.Model):
    _name = 'venta.celulares.marca'
    _description = 'Marca de celular'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de Marca')
    description = fields.Text(string='Descripción')

    # Relación One2many: 1 marca -> N celulares (no crea columna aquí)
    celular_ids = fields.One2many(
        comodel_name='venta.celulares.celular',
        inverse_name='marca_id',
        string='Celulares',
    )
