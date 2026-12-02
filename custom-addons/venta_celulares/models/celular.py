# models/celular.py
from odoo import fields, models


class Celular(models.Model):
    _name = 'venta.celulares.celular'
    _description = 'Celular disponible para la venta'
    _order = 'name'

    name = fields.Char(string='Modelo', required=True)
    codigo = fields.Char(string='Código / IMEI')
    # Relación Many2one: N celulares -> 1 marca (crea la columna marca_id)
    marca_id = fields.Many2one(
        comodel_name='venta.celulares.marca',
        string='Marca',
        ondelete='restrict',
        index=True,
    )
    precio = fields.Float(string='Precio', digits=(10, 2))
    gama = fields.Selection([
        ('baja', 'Gama baja'),
        ('media', 'Gama media'),
        ('alta', 'Gama alta'),
    ], string='Gama')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('vendido', 'Vendido'),
        ('reparacion', 'En reparación'),
    ], string='Estado', default='disponible')

    # Relación One2many: 1 celular -> N ventas (no crea columna aquí)
    venta_ids = fields.One2many(
        comodel_name='venta.celulares.venta',
        inverse_name='celular_id',
        string='Ventas',
    )
