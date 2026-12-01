from odoo import models, fields


class Autor(models.Model):
    _name = 'mi.biblioteca.autor'
    _description = 'Autor de biblioteca'
    _order = 'nombre'

    nombre = fields.Char(string='Nombre', required=True)
    nacionalidad = fields.Char(string='Nacionalidad')
    fecha_nacimiento = fields.Date(string='Fecha de nacimiento')
    biografia = fields.Text(string='Biografía')
