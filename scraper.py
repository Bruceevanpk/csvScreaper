import requests  # import; sirve para traer librerías externas
                 # requests; librería para hacer solicitudes (descargar páginas web)

from bs4 import BeautifulSoup  # from/import; traer solo una parte específica de una librería
                               # bs4; nombre de la librería que analiza HTML y XML
                               # BeautifulSoup; convierte HTML en un objeto que Python puede entender

import csv  # csv; librería que permite leer y escribir archivos CSV


# 1Descargar la página web
url = "https://www.ejemplo.com"  # url; variable donde guardamos la dirección de la página web
response = requests.get(url)     # response; variable donde guardamos la respuesta de la página
                                 # requests.get(url); función que pide al servidor el contenido de la URL

# erificar que la descarga fue exitosa
if response.status_code == 200:  # response.status_code; nos dice el estado del pedido
                                 # 200 = OK, 404 = página no encontrada, 500 = error en servidor
    html = response.text         # html; variable que guarda el contenido de la página como texto
                                 # response.text; contiene todo el HTML descargado

    print("Página descargada correctamente")  # mensaje para confirmar que todo salió bien


    # Analizar el HTML
    soup = BeautifulSoup(html, "html.parser")  # soup; convierte el HTML en un objeto manipulable
                                               # "html.parser"; analizador integrado de Python

    tabla = soup.find("table")  # tabla; busca la primera etiqueta <table> en el HTML
    filas = tabla.find_all("tr")  # filas; lista con todas las filas (<tr>) de la tabla

    print(f"Se encontraron {len(filas)} filas en la tabla")  # mostramos cuántas filas hay


    # Extraer datos de cada fila
    datos = []  # lista vacía donde guardaremos todas las filas de la tabla

    for fila in filas:  # for; bucle que recorre cada elemento de la lista 'filas'
        # fila; representa una fila de la tabla en cada vuelta

        celdas = fila.find_all(["td", "th"])  # celdas; busca todas las etiquetas <td> y <th> dentro de la fila

        # fila_datos; lista que guarda el texto de cada celda en la fila
        fila_datos = [celda.text.strip() for celda in celdas]
        # celda.text → obtiene solo el texto de la celda
        # .strip() → elimina espacios en blanco al inicio y final
        # for celda in celdas → recorre todas las celdas de la fila

        datos.append(fila_datos)  # agregamos esta fila a la lista 'datos'

    print("Datos extraídos correctamente")  # mensaje de confirmación


    # Guardar los datos en un archivo CSV
    with open("datos.csv", "w", newline="", encoding="utf-8") as archivo_csv:
        # open → abre (o crea) un archivo
        # "w" → modo escritura (sobrescribe si ya existe)
        # newline="" → evita líneas en blanco extras
        # encoding="utf-8" → asegura que los acentos y caracteres especiales se guarden bien

        escritor = csv.writer(archivo_csv)  # escritor; objeto que permite escribir filas en el archivo CSV

        for fila in datos:  # recorremos cada fila que guardamos en 'datos'
            escritor.writerow(fila)  # escribimos esa fila en el archivo CSV

    print("Datos guardados en 'datos.csv'")  # mensaje final de éxito

else:
    # Si la página no se descargó correctamente mostramos el error
    print("Error al obtener la página:", response.status_code)
