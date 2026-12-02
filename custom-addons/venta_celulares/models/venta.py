# models/venta.py
from odoo import api, fields, models


class Venta(models.Model):
    _name = 'venta.celulares.venta'
    _description = 'Venta de celular'
    _order = 'fecha desc, id desc'

    name = fields.Char(string='N° de venta', required=True)
    cliente = fields.Char(string='Cliente', required=True)
    fecha = fields.Date(string='Fecha', default=fields.Date.today)

    # Relación Many2one: N ventas -> 1 celular (crea la columna celular_id)
    celular_id = fields.Many2one(
        comodel_name='venta.celulares.celular',
        string='Celular',
        required=True,
        ondelete='restrict',
        index=True,
    )
    precio = fields.Float(string='Precio de venta', digits=(10, 2))

    @api.onchange('celular_id')
    def _onchange_celular_id(self):
        # Propone el precio del celular elegido (se puede editar)
        if self.celular_id:
            self.precio = self.celular_id.precio
