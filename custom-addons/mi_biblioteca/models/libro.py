from odoo import models, fields, api


class Libro(models.Model):
    _name = 'mi.biblioteca.libro'
    _description = 'Libro de biblioteca'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'titulo, id'
    _rec_name = 'titulo'

    # Campos de texto
    titulo = fields.Char(string='Título', required=True)
    isbn = fields.Char(string='ISBN', size=13)
    autor = fields.Char(string='Autor')

    # Relación Many2one
    autor_id = fields.Many2one(
        'mi.biblioteca.autor',
        string='Autor relacionado',
        ondelete='restrict'
    )

    # Campos numéricos
    anio_publicacion = fields.Integer(string='Año de publicación')
    precio = fields.Float(string='Precio', digits=(10, 2))
    paginas = fields.Integer(string='Número de páginas')

    # Campos booleanos
    disponible = fields.Boolean(string='Disponible', default=True)
    active = fields.Boolean(string='Activo', default=True)

    # Estado del libro
    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('disponible', 'Disponible'),
        ('agotado', 'Agotado'),
        ('descatalogado', 'Descatalogado'),
    ], string='Estado', default='borrador', required=True)

    # Campo calculado
    titulo_completo = fields.Char(
        string='Título completo',
        compute='_compute_titulo_completo',
        store=True
    )

    @api.depends('titulo', 'autor_id')
    def _compute_titulo_completo(self):
        for libro in self:
            if libro.autor_id:
                libro.titulo_completo = (
                    f"{libro.titulo} - {libro.autor_id.display_name}"
                )
            else:
                libro.titulo_completo = libro.titulo

    def action_disponible(self):
        self.write({'estado': 'disponible', 'disponible': True})

    def action_agotado(self):
        self.write({'estado': 'agotado', 'disponible': False})

    def action_descatalogado(self):
        self.write({'estado': 'descatalogado', 'disponible': False, 'active': False})

    def action_borrador(self):
        self.write({'estado': 'borrador'})
