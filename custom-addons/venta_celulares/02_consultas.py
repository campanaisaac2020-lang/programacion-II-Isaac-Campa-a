Marca = env['venta.celulares.marca']
Celular = env['venta.celulares.celular']
Venta = env['venta.celulares.venta']

marca_demo = Marca.search([('codigo', '=', 'DEMO-SAM')], limit=1)
celular_demo = Celular.search([('codigo', '=', 'DEMO-CEL-001')], limit=1)
if not marca_demo or not celular_demo: raise RuntimeError('Ejecute primero 01_datos_demo.py en el Shell de Odoo.')

def actividad(n, titulo):
    print('\nACTIVIDAD %s: %s' % (n, titulo))

def guardar(modelo, dominio, valores):
    registro = modelo.search(dominio, limit=1)
    if registro:
        registro.write(valores)
        return registro
    return modelo.create(valores)

actividad(1, 'crear cinco celulares')
codigos = ['PRA-CEL-%03d' % n for n in range(1, 6)]
celulares = [
    guardar(Celular, [('codigo', '=', codigo)], {
        'codigo': codigo, 'name': 'Celular práctica %02d' % n,
        'marca_id': marca_demo.id, 'precio': 200 + n * 50,
        'gama': 'media', 'estado': 'disponible',
    })
    for n, codigo in enumerate(codigos, 1)
]
actividad(2, 'crear ventas relacionadas')
for folio, i, cliente, precio in [
    ('PRA-VTA-001', 0, 'Cliente práctica 1', 250),
    ('PRA-VTA-002', 1, 'Cliente práctica 2', 300),
    ('PRA-VTA-003', 2, 'Cliente práctica 3', 350),
    ('PRA-VTA-004', 3, 'Cliente práctica 4', 400),
    ('PRA-VTA-005', 0, 'Cliente práctica 5', 250),
]:
    guardar(Venta, [('name', '=', folio)], {
        'name': folio, 'cliente': cliente,
        'celular_id': celulares[i].id, 'precio': precio,
    })
actividad(3, 'consultar celulares con search()')
for c in Celular.search([], order='codigo'):
    print(c.codigo, c.name, c.precio, c.estado)
actividad(4, 'consultar con browse()'); print(Celular.browse(celular_demo.id).name)
actividad(5, 'filtrar celulares')
for c in Celular.search(
    [('precio', '>=', 350), ('estado', '=', 'disponible')],
    order='precio desc',
):
    print(c.name, c.precio)
actividad(6, 'actualizar con write()'); c = Celular.search([('codigo', '=', codigos[0])], limit=1)
c.write({'precio': 275, 'estado': 'vendido'}); print(c.name, c.precio, c.estado)
actividad(7, 'actualizar varios con write()')
media = Celular.search([('codigo', 'in', codigos), ('gama', '=', 'media')]); media.write({'estado': 'vendido'})
print('Actualizados:', len(media))
actividad(8, 'eliminar con unlink()'); Celular.search([('codigo', '=', codigos[4])], limit=1).unlink()
print(
    'Restantes:', Celular.search_count([('codigo', '=', codigos[4])])
)
actividad(9, 'buscar ventas de un celular')
for v in Venta.search([('celular_id', '=', celular_demo.id)]):
    print(v.name, v.cliente, v.precio)
actividad(10, 'consultar el One2many')
for v in celular_demo.venta_ids:
    print(v.name, v.cliente, v.precio)
actividad(11, 'usar dominios &, | y !')
for nombre, dominio in [
    ('AND', ['&', ('precio', '>=', 400), ('estado', '=', 'disponible')]),
    ('OR', ['|', ('gama', '=', 'alta'), ('gama', '=', 'baja')]),
    ('NOT', ['!', ('estado', '=', 'vendido')]),
]:
    print(nombre, Celular.search_count(dominio))
actividad(12, 'ordenar y limitar')
for c in Celular.search([], order='precio desc', limit=3):
    print(c.name, c.precio)
actividad(13, 'paginar con limit y offset')
for c in Celular.search([], order='codigo', limit=3, offset=2):
    print(c.codigo, c.name)
actividad(14, 'consultar campos relacionados')
for v in Venta.search([], order='name', limit=5):
    print(v.name, v.celular_id.name, v.celular_id.marca_id.name)
actividad(15, 'contar ventas'); print(Venta.search_count([]))
actividad(16, 'contar ventas por celular')
for c, cantidad in Venta._read_group([], ['celular_id'], ['id:count']):
    print(c.display_name, cantidad)
totales = Venta._read_group([], [], ['precio:sum', 'precio:avg', 'precio:min', 'precio:max'])[0]
actividad(17, 'sumar precios'); print(totales[0])
actividad(18, 'calcular promedio'); print(totales[1])
actividad(19, 'consultar mínimo y máximo'); print('Mínimo:', totales[2], 'Máximo:', totales[3])
actividad(20, 'resumir ventas por celular')
for c, cantidad, total, promedio in Venta._read_group(
    [], ['celular_id'], ['id:count', 'precio:sum', 'precio:avg']):
    print(c.display_name, cantidad, total, promedio)
env.cr.commit()
print('Cambios guardados.')
