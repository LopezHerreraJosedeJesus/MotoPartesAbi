# MotoPartesAbi

Sistema de escritorio en Python y SQLite para gestionar una refaccionaria de motos. Proyecto personal en desarrollo, versión 1.0.

## Funciones actuales

- Panel de control con resumen de ventas, stock y alertas
- Inventario con SKU, imágenes de producto y alertas de stock bajo y agotado
- Punto de venta con pago en efectivo, tarjeta o transferencia
- Apartados
- Clientes, proveedores y sucursales
- Reportes: resumen, más vendido, ganancias, stock bajo, clientes e inventario
- Exportación a Excel (XLSX) de ventas, clientes, proveedores y reportes
- Respaldos manuales de la base de datos y restauración desde un respaldo
- Configuración: nombre del negocio, moneda, stock mínimo, idioma (español e inglés) y tema claro u oscuro

## Próximas funciones

- Lector de código de barras
- Exportación a CSV y PDF
- Respaldos automáticos programados
- Descuentos en ventas

## Capturas

![Panel de control](capturas/Panel.png)
![Inventario](capturas/Inventario.png)
![Ventas](capturas/Ventas.png)
![Apartados](capturas/Apartados.png)
![Clientes](capturas/Clientes.png)
![Proveedores](capturas/Proveedores.png)
![Sucursales](capturas/Sucursales.png)
![Reportes](capturas/Reportes.png)
![Configuracion](capturas/Configuracion.png)

## Tecnologías

Python, SQLite, CustomTkinter, openpyxl y matplotlib

## Requisitos

- Windows 10 u 11
- Python 3.8 o superior

## Instalación

1. Instala Python desde python.org y marca la casilla "Add Python to PATH".
2. Descarga o clona este repositorio.
3. En una terminal, dentro de la carpeta del proyecto, ejecuta: pip install -r requirements.txt
4. Ejecuta: python main.py