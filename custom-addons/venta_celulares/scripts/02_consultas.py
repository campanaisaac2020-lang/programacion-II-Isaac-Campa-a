Marca = env['venta.celulares.marca']
Celular = env['venta.celulares.celular']
Venta = env['venta.celulares.venta']

print('\\nACTIVIDAD 1: crear cinco celulares con create()')
marca_auxiliar = Marca.search([], order='id asc', limit=1)
celulares_practica = []
for numero in range(1, 6):
    codigo = 'ACT-CEL-%03d' % numero
    celular = Celular.search([('codigo', '=', codigo)], limit=1)
    valores = {
        'codigo': codigo,
        'name': 'Celular práctica %02d' % numero,
        'marca_id': marca_auxiliar.id,
        'precio': 200.0 + numero * 50,
        'gama': 'media',
        'estado': 'disponible',
    }
    if celular:
        celular.write(valores)
    else:
        celular = Celular.create(valores)
    celulares_practica.append(celular)
    print('Creado/encontrado:', celular.codigo, celular.name)

print('\\nACTIVIDAD 2: crear cinco ventas relacionadas con create()')
ventas_practica = [
    ('ACT-VTA-001', celulares_practica[0], 'Cliente práctica 1', 250.0),
    ('ACT-VTA-002', celulares_practica[1], 'Cliente práctica 2', 300.0),
    ('ACT-VTA-003', celulares_practica[2], 'Cliente práctica 3', 350.0),
    ('ACT-VTA-004', celulares_practica[3], 'Cliente práctica 4', 400.0),
    ('ACT-VTA-005', celulares_practica[0], 'Cliente práctica 5', 250.0),
]
for folio, celular, cliente, precio in ventas_practica:
    venta = Venta.search([('name', '=', folio)], limit=1)
    valores = {
        'name': folio,
        'cliente': cliente,
        'celular_id': celular.id,
        'precio': precio,
    }
    if venta:
        venta.write(valores)
    else:
        venta = Venta.create(valores)
    print('Creada/encontrada:', venta.name,
          'celular=', venta.celular_id.name, 'precio=', venta.precio)

print('\\nACTIVIDAD 3: consultar todos los celulares con search()')
todos = Celular.search([], order='codigo asc')
for celular in todos:
    print(celular.codigo, celular.name, celular.precio, celular.estado)

print('\\nACTIVIDAD 4: consultar un registro con browse()')
encontrado = Celular.search([('codigo', '=', 'CEL-001')], limit=1)
celular_browse = Celular.browse(encontrado.id)
print('browse:', celular_browse.id, celular_browse.codigo,
      celular_browse.name, celular_browse.precio)

print('\\nACTIVIDAD 5: search() con condiciones')
filtrados = Celular.search([
    ('precio', '>=', 400),
    ('estado', '=', 'disponible'),
], order='precio desc')
for celular in filtrados:
    print(celular.name, 'precio=', celular.precio,
          'estado=', celular.estado)

print('\\nACTIVIDAD 6: write() modifica dos campos')
celular = Celular.search([('codigo', '=', 'CEL-001')], limit=1)
print('Antes:', celular.name, celular.precio, celular.estado)
celular.write({'precio': 910.0, 'estado': 'vendido'})
print('Después:', celular.name, celular.precio, celular.estado)

print('\\nACTIVIDAD 7: buscar varios y modificarlos con write()')
gama_media = Celular.search([('gama', '=', 'media')])
print('Coincidencias:', len(gama_media))
gama_media.write({'estado': 'vendido'})
for celular in gama_media:
    print('Modificado:', celular.name, celular.gama, celular.estado)

print('\\nACTIVIDAD 8: comprobar existencia y eliminar con unlink()')
para_eliminar = Celular.search([('codigo', '=', 'ACT-CEL-005')], limit=1)
print('Existe antes:', bool(para_eliminar),
      para_eliminar.name if para_eliminar else 'no existe')
if para_eliminar:
    para_eliminar.unlink()
cantidad_restante = Celular.search_count([
    ('codigo', '=', 'ACT-CEL-005'),
])
print('Registros con ese código después de unlink():', cantidad_restante)

print('\\nACTIVIDAD 9: ventas de un celular específico')
samsung = Celular.search([('codigo', '=', 'CEL-001')], limit=1)
ventas_samsung = Venta.search([
    ('celular_id', '=', samsung.id),
], order='name')
for venta in ventas_samsung:
    print(venta.name, venta.cliente, venta.celular_id.name, venta.precio)

print('\\nACTIVIDAD 10: ventas desde el One2many del celular')
samsung = Celular.search([('codigo', '=', 'CEL-001')], limit=1)
print('Celular:', samsung.name)
for venta in samsung.venta_ids:
    print(venta.name, venta.cliente, venta.precio)

print('\\nACTIVIDAD 11: dominios con &, | y !')
dominio_and = ['&', ('precio', '>=', 400), ('estado', '=', 'disponible')]
dominio_or = ['|', ('gama', '=', 'alta'), ('gama', '=', 'baja')]
dominio_not = ['!', ('estado', '=', 'vendido')]
for etiqueta, dominio in [
    ('&: precio >= 400 Y disponible', dominio_and),
    ('|: gama alta O gama baja', dominio_or),
    ('!: NO vendido', dominio_not),
]:
    print(etiqueta)
    for celular in Celular.search(dominio):
        print(' ', celular.name, celular.gama,
              celular.estado, celular.precio)

print('\\nACTIVIDAD 12: order y limit')
mas_caros = Celular.search([], order='precio desc, name asc', limit=3)
for celular in mas_caros:
    print(celular.name, celular.precio)

print('\\nACTIVIDAD 13: paginación con limit y offset')
pagina = Celular.search([], order='codigo asc', limit=3, offset=2)
for celular in pagina:
    print(celular.codigo, celular.name)

print('\\nACTIVIDAD 14: acceder a campos relacionados')
ventas_relacionadas = Venta.search([], order='name asc', limit=5)
for venta in ventas_relacionadas:
    print('Venta=', venta.name,
          '| celular=', venta.celular_id.name,
          '| marca=', venta.celular_id.marca_id.name,
          '| código=', venta.celular_id.codigo,
          '| precio vendido=', venta.precio)

print('\\nACTIVIDAD 15: contar ventas con search_count()')
cantidad_ventas = Venta.search_count([])
print('Cantidad total de ventas:', cantidad_ventas)

print('\\nACTIVIDAD 16: agrupar ventas con id:count')
grupos = Venta._read_group([], ['celular_id'], ['id:count'])
for celular, cantidad in grupos:
    print('Celular=', celular.display_name,
          '| número de ventas=', cantidad)

print('\\nACTIVIDAD 17: sumar precio con sum')
suma = Venta._read_group([], [], ['precio:sum'])
print('Suma de precios de venta:', suma[0][0])

print('\\nACTIVIDAD 18: promedio de precio con avg')
promedio = Venta._read_group([], [], ['precio:avg'])
print('Precio promedio por venta:', promedio[0][0])

print('\\nACTIVIDAD 19: mínimo y máximo con min y max')
extremos = Venta._read_group(
    [],
    [],
    ['precio:min', 'precio:max'],
)
print('Precio mínimo:', extremos[0][0])
print('Precio máximo:', extremos[0][1])

print('\\nACTIVIDAD 20: agrupación con conteo y sumatoria')
resumen = Venta._read_group(
    [],
    ['celular_id'],
    ['id:count', 'precio:sum', 'precio:avg'],
)
for celular, cantidad, total, media in resumen:
    print('Celular=', celular.display_name,
          '| ventas=', cantidad,
          '| importe acumulado=', total,
          '| precio promedio=', media)
print('Interpretación: cada fila corresponde a un celular. Muestra '
      'cuántas ventas tiene, cuánto suman sus precios de venta y cuál '
      'es el precio promedio. Este modelo no registra cantidad de '
      'unidades por venta; cada registro representa una venta.')

env.cr.commit()
print('\\nFin de las 20 actividades. Cambios guardados.')
