Marca = env['venta.celulares.marca']
Celular = env['venta.celulares.celular']
Venta = env['venta.celulares.venta']


def upsert(modelo, dominio, valores):
    registro = modelo.search(dominio, limit=1)
    if registro:
        registro.write(valores)
    else:
        registro = modelo.create(valores)
    return registro


datos_marcas = [
    ('Samsung', 'DEMO-SAM'),
    ('Apple', 'DEMO-APP'),
    ('Xiaomi', 'DEMO-XIA'),
    ('Motorola', 'DEMO-MOT'),
    ('Honor', 'DEMO-HON'),
]

marcas = {}
for nombre, codigo in datos_marcas:
    marcas[codigo] = upsert(
        Marca,
        [('codigo', '=', codigo)],
        {
            'name': nombre,
            'codigo': codigo,
            'description': 'Marca creada por 01_datos_demo.py.',
        },
    )

datos_celulares = [
    ('DEMO-CEL-001', 'Galaxy A55', 'DEMO-SAM', 480.00, 'alta', 'disponible'),
    ('DEMO-CEL-002', 'iPhone 15', 'DEMO-APP', 999.00, 'alta', 'disponible'),
    ('DEMO-CEL-003', 'Redmi Note 13', 'DEMO-XIA', 280.00, 'media', 'disponible'),
    ('DEMO-CEL-004', 'Moto G84', 'DEMO-MOT', 320.00, 'media', 'disponible'),
    ('DEMO-CEL-005', 'Honor X8b', 'DEMO-HON', 250.00, 'baja', 'disponible'),
    ('DEMO-CEL-006', 'Galaxy A15', 'DEMO-SAM', 190.00, 'baja', 'disponible'),
    ('DEMO-CEL-007', 'iPhone SE', 'DEMO-APP', 429.00, 'media', 'disponible'),
    ('DEMO-CEL-008', 'Poco X6', 'DEMO-XIA', 350.00, 'media', 'disponible'),
]

celulares = {}
for codigo, nombre, marca_codigo, precio, gama, estado in datos_celulares:
    celulares[codigo] = upsert(
        Celular,
        [('codigo', '=', codigo)],
        {
            'codigo': codigo,
            'name': nombre,
            'marca_id': marcas[marca_codigo].id,
            'precio': precio,
            'gama': gama,
            'estado': estado,
        },
    )

datos_ventas = [
    ('DEMO-VTA-001', 'Ana Torres', 'DEMO-CEL-001', 480.00, '2026-01-10'),
    ('DEMO-VTA-002', 'Luis Pérez', 'DEMO-CEL-002', 999.00, '2026-01-12'),
    ('DEMO-VTA-003', 'María López', 'DEMO-CEL-001', 470.00, '2026-01-15'),
    ('DEMO-VTA-004', 'Juan Ruiz', 'DEMO-CEL-003', 280.00, '2026-01-18'),
    ('DEMO-VTA-005', 'Elena Mora', 'DEMO-CEL-004', 310.00, '2026-01-20'),
    ('DEMO-VTA-006', 'Pedro Díaz', 'DEMO-CEL-005', 250.00, '2026-01-23'),
    ('DEMO-VTA-007', 'Rosa Vega', 'DEMO-CEL-002', 980.00, '2026-02-02'),
    ('DEMO-VTA-008', 'Mario León', 'DEMO-CEL-006', 190.00, '2026-02-05'),
    ('DEMO-VTA-009', 'Sofía Cruz', 'DEMO-CEL-007', 429.00, '2026-02-08'),
    ('DEMO-VTA-010', 'Diego Solís', 'DEMO-CEL-008', 350.00, '2026-02-11'),
]

for folio, cliente, codigo_celular, precio, fecha in datos_ventas:
    upsert(
        Venta,
        [('name', '=', folio)],
        {
            'name': folio,
            'cliente': cliente,
            'celular_id': celulares[codigo_celular].id,
            'precio': precio,
            'fecha': fecha,
        },
    )

env.cr.commit()
print('Datos de demostración guardados.')
print('Marcas:', len(marcas))
print('Celulares:', len(celulares))
print('Ventas:', len(datos_ventas))
