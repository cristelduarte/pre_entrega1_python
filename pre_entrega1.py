import os

productos = [
    ['mesa','mueble', 500999],
    ['cocina','electrodomestico',900999],
    ['aspiradora','electrodomestico',345000],
]

campos = ('NOMBRES','CATEGORIA','PRECIO')

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print('''
    Sistema CRUD Pre-entrega
    1. Agregar producto
    2. Mostrar producto
    3. Buscar producto
    4. Eliminar producto
    0. Salir
    ''')
    opcion = input('Ingrese la opción deseada y presione Enter: ')
    if opcion == '1' :
        producto = []
        while True:
            nombre = input('Ingrese nombre del producto: ')
            if nombre.isalpha():
                if len(nombre) <= 20:
                    producto.append(nombre)
                    break
                else:
                    print("El nombre no puede contener mas de 20 caracteres")
            else:
                print('El nombre solo debe contener letras no numeros, u otro caracter')
        while True:
            categoria = input('Ingrese la categoria del producto: ')
            if categoria.isalpha():
                if len(nombre) <= 20:
                    producto.append(categoria)
                    break
                else:
                    print("La categoria no puede contener mas de 20 caracteres")
            else:
                print('La categoria solo debe contener letras no números, u otro caracter')
        while True:
            precio = input('Ingrese el precio del producto: ')
            if precio.isdecimal():
                precio = int(precio)
                if precio > 0:
                    producto.append(precio)
                    break
                else:
                    print('El precio debe ser mayor a 0')
            else:
                print('El precio debe ser numeros enteros')
        productos.append(producto)
    elif opcion == '2' :
        for campo in campos:
            print(f'{campo:^20}|', end='')
        print('\n')
        for producto in productos:
            print(f'{producto[0]:^20}|{producto[1]:^20}|       ${producto[2]:<12}|')
            print()
    elif opcion == '3' :
        print('Elegiste la opcion 3.')
        print('Escribe el nombre del producto que deseas buscar. Escribí "fin" para finalizar')
        while True:
            producto_buscar = input('Nombre del producto: ').lower()
            if producto_buscar == 'fin':
                break
            encontrado = False
            for producto in productos:
                if producto[0].lower() == producto_buscar:
                    print(f'Producto encontrado: Nombre: {producto[0]}, Categoria: {producto[1]}, precio: ${producto[2]}.')
                    encontrado = True
                    break
            if encontrado:
                break
            else:
                print('Producto no encontrado.')
                break
    elif opcion == '4' :
        print('Elegiste la opcion 4')
        print('Podes eliminar un producto de la lista. Escribí "fin" para finalizar')
        while True:
            eliminar = input('Producto a eliminar: ').lower()
            if eliminar == "fin":
                break
            encontrado = False
            for producto in productos:
                if producto[0].lower() == eliminar:
                        productos.remove(producto)
                        print(f'El producto "{eliminar}" fue eliminado del inventario. La lista actualizada es: ')
                        for campo in campos:
                            print(f'{campo:^20}|', end='')
                        print('\n')
                        for producto in productos:
                            print(f'{producto[0]:^20}|{producto[1]:^20}|       ${producto[2]:<12}|')
                            print()
                        encontrado = True
                        break
            if encontrado:
                break
            else:
                print(f'El producto {eliminar} no esta en el listado del inventario')
                break
    elif opcion == '0' :
        print('Gracias por usar el programa, saliendo...')
        break
    else:
        print('Opcion incorrecta, intentelo nuevamente... ')
    input('Persione Enter para continuar: ')