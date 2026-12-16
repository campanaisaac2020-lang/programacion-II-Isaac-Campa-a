
Marca = env['venta.celulares.marca']
Celular = env['venta.celulares.celular']
Venta = env['venta.celulares.venta']

marcas = [
    ('Samsung', 'MAR-SAM'),
    ('Apple', 'MAR-APP'),
    ('Xiaomi', 'MAR-XIA'),
    ('Motorola', 'MAR-MOT'),
    ('Honor', 'MAR-HON'),
]

marcas_por_nombre = {}
for nombre, codigo in marcas:
    valores = {
        'name': nombre,
        'codigo': codigo,
        'description': 'Marca de celulares para datos de demostración.',
    }
    registro = Marca.search([('name', '=', nombre)], limit=1)
    if registro:
        registro.write(valores)
    else:
        registro = Marca.create(valores)
    marcas_por_nombre[nombre] = registro
    print('Marca lista:', registro.name)

celulares = [
    ('CEL-001', 'Galaxy S24', 'Samsung', 899.00, 'alta'),
    ('CEL-002', 'iPhone 15', 'Apple', 999.00, 'alta'),
    ('CEL-003', 'Redmi Note 13', 'Xiaomi', 299.00, 'media'),
    ('CEL-004', 'Edge 50', 'Motorola', 449.00, 'media'),
    ('CEL-005', 'Magic 6', 'Honor', 699.00, 'alta'),
]

celulares_por_codigo = {}
for codigo, nombre, marca, precio, gama in celulares:
    valores = {
        'codigo': codigo,
        'name': nombre,
        'marca_id': marcas_por_nombre[marca].id,
        'precio': precio,
        'gama': gama,
        'estado': 'disponible',
    }
    registro = Celular.search([('codigo', '=', codigo)], limit=1)
    if registro:
        registro.write(valores)
    else:
        registro = Celular.create(valores)
    celulares_por_codigo[codigo] = registro
    print('Celular listo:', registro.codigo, registro.name,
          registro.marca_id.name, registro.precio)

ventas = [
    ('V-001', 'Ana Torres', 'CEL-001', 899.00),
    ('V-002', 'Luis Pérez', 'CEL-002', 999.00),
    ('V-003', 'María López', 'CEL-001', 899.00),
    ('V-004', 'Juan Ruiz', 'CEL-003', 299.00),
    ('V-005', 'Elena Mora', 'CEL-004', 449.00),
    ('V-006', 'Pedro Díaz', 'CEL-005', 699.00),
    ('V-007', 'Ana Torres', 'CEL-002', 999.00),
    ('V-008', 'Luis Pérez', 'CEL-003', 299.00),
    ('V-009', 'Rosa Vega', 'CEL-004', 449.00),
    ('V-010', 'Mario León', 'CEL-001', 899.00),
]

for folio, cliente, codigo, precio in ventas:
    valores = {
        'name': folio,
        'cliente': cliente,
        'celular_id': celulares_por_codigo[codigo].id,
        'precio': precio,
    }
    registro = Venta.search([('name', '=', folio)], limit=1)
    if registro:
        registro.write(valores)
    else:
        registro = Venta.create(valores)
    print('Venta lista:', registro.name, registro.celular_id.name,
          'precio=', registro.precio)

env.cr.commit()
print('Total de celulares:', Celular.search_count([]))
print('Total de ventas:', Venta.search_count([]))
print('Datos de demostración guardados.')
