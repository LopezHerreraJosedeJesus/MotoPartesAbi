# MotoPartesAbi

Sistema de escritorio en Python y MySQL para gestionar una refaccionaria de motos. Proyecto personal en desarrollo, versión 1.0.

Estado: en migración de SQLite a MySQL.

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

Python, MySQL, CustomTkinter, openpyxl y matplotlib

## Requisitos

- Windows 10 u 11
- Python 3.8 o superior
- MySQL Server 8.0 o superior

## Instalación

1. Instala Python desde python.org y marca la casilla "Add to PATH".
2. Instala MySQL Server y abre MySQL Workbench o la línea de comandos de MySQL.
3. Crea la base de datos y el usuario:

        CREATE DATABASE motopartes CHARACTER SET utf8mb4;
        CREATE USER 'motopartes'@'localhost' IDENTIFIED BY 'tu_contraseña';
        GRANT ALL PRIVILEGES ON motopartes.* TO 'motopartes'@'localhost';

4. Descarga o clona este repositorio.
5. Copia `config/db_config.example.json` como `config/db_config.json` y escribe ahí tu contraseña.
6. En una terminal, dentro de la carpeta del proyecto, ejecuta: pip install -r requirements.txt
7. Ejecuta: python main.py