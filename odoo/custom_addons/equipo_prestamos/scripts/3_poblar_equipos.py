#-*- codigo: utf-8 -*-

Equipo = env['equipo.prestamos.equipo']
EQUIPOS = [
    {'codigo': 'EQ-0101', 'name': 'Laptop Dell Latitude 5440', 'categoria': 'laptop'},
    {'codigo': 'EQ-0102', 'name': 'Laptop HP ProBooki 450', 'categoria': 'laptop'},
    {'codigo': 'EQ-0103', 'name': 'Proyector Epson EB-X51', 'categoria': 'proyector'},
    {'codigo': 'EQ-0101', 'name': 'Camara Canon EQ7', 'categoria': 'camara'},
    {'codigo': 'EQ-0104', 'name': 'Tripode Manfrotto', 'categoria': 'otro'},
]

creados=0

for equipo in EQUIPOS:
   
   
    if Equipo.search_count([('codigo', '=', equipo['codigo'])]):
        print(f'{equipo["codigo"]} ya existe, se omite')
        continue
    Equipo.create(equipo)
    creados += 1
    print(f'{equipo["codigo"]} creado')


env.cr.commit()
total=Equipo.search_count([])
print(f'\n{creados} equipos creados. Total en la base de datos {total}')
