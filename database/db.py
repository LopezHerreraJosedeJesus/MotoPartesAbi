import os
import json
import mysql.connector

CONFIG_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "db_config.json")


def conectar():
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = json.load(f)
    return mysql.connector.connect(**cfg)

def crear_tablas():
    conn = conectar()
    cursor = conn.cursor()

    def agregar_columna_si_no_existe(tabla, columna_sql):

        nombre_columna = columna_sql.split()[0]
        cursor.execute(
"SELECT COUNT(*) FROM information_schema.COLUMNS WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = %s AND COLUMN_NAME = %s",
(tabla, nombre_columna))
        if cursor.fetchone()[0] == 0:
            cursor.execute(f"ALTER TABLE {tabla} ADD COLUMN {columna_sql}")

    def crear_indice_si_no_existe(nombre_indice, tabla, columnas):
        # MySQL no soporta CREATE INDEX IF NOT EXISTS
        cursor.execute(
"SELECT COUNT(*) FROM information_schema.STATISTICS WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = %s AND INDEX_NAME = %s",
(tabla, nombre_indice))
        if cursor.fetchone()[0] == 0:
            cursor.execute(f"CREATE INDEX {nombre_indice} ON {tabla}({columnas})")

    # =========================
    # PRODUCTOS
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            nombre TEXT NOT NULL,
            marca TEXT,
            sku VARCHAR(100) UNIQUE,
            cantidad INTEGER DEFAULT 0 CHECK(cantidad >= 0),
            precio_costo DECIMAL(10,2) DEFAULT 0 CHECK(precio_costo >= 0),
            precio_menudeo DECIMAL(10,2) DEFAULT 0 CHECK(precio_menudeo >= 0),
            precio_mayoreo DECIMAL(10,2) DEFAULT 0 CHECK(precio_mayoreo >= 0),
            stock_minimo INTEGER DEFAULT 5 CHECK(stock_minimo >= 0),
            descripcion TEXT
        )
    """)

    agregar_columna_si_no_existe(
        "productos",
        "categoria TEXT"
    )

    agregar_columna_si_no_existe(
        "productos",
        "imagen TEXT"
    )

    # =========================
    # CLIENTES
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT,
            email TEXT,
            direccion TEXT,
            notas TEXT
        )
    """)

    agregar_columna_si_no_existe(
        "clientes",
        "whatsapp TEXT"
    )

    agregar_columna_si_no_existe(
        "clientes",
        "credito REAL DEFAULT 0"
    )

    agregar_columna_si_no_existe(
        "clientes",
        "limite_credito REAL DEFAULT 0"
    )

    # =========================
    # PROVEEDORES
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS proveedores (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT,
            email TEXT,
            direccion TEXT,
            notas TEXT
        )
    """)

    agregar_columna_si_no_existe(
        "proveedores",
        "whatsapp TEXT"
    )

    agregar_columna_si_no_existe(
        "proveedores",
        "categoria TEXT"
    )

    # =========================
    # SUCURSALES
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sucursales (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            nombre TEXT NOT NULL,
            direccion TEXT,
            telefono TEXT,
            gerente TEXT,
            activa INTEGER DEFAULT 1 CHECK(activa IN (0, 1))
        )
    """)

    # =========================
    # VENTAS
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            fecha TEXT NOT NULL,
            total DECIMAL(10,2) DEFAULT 0 CHECK(total >= 0),
            notas TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS venta_detalle (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            venta_id INTEGER,
            producto_id INTEGER,
            cantidad INTEGER NOT NULL CHECK(cantidad > 0),
            precio DECIMAL(10,2) NOT NULL CHECK(precio >= 0),
            FOREIGN KEY (venta_id) REFERENCES ventas(id) ON DELETE CASCADE,
            FOREIGN KEY (producto_id) REFERENCES productos(id) ON DELETE SET NULL
        )
    """)

    # =========================
    # APARTADOS
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS apartados (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            cliente TEXT NOT NULL,
            producto_id INTEGER,
            cantidad INTEGER DEFAULT 1 CHECK(cantidad > 0),
            fecha TEXT NOT NULL,
            fecha_entrega TEXT,
            notas TEXT,
            estado VARCHAR(20) DEFAULT 'pendiente',
            FOREIGN KEY (producto_id) REFERENCES productos(id) ON DELETE SET NULL
        )
    """)

    agregar_columna_si_no_existe(
        "apartados",
        "anticipo REAL DEFAULT 0"
    )

    agregar_columna_si_no_existe(
        "apartados",
        "total REAL DEFAULT 0"
    )

    # =========================
    # MOVIMIENTOS INVENTARIO
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movimientos_inventario (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            producto_id INTEGER,
            tipo TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            notas TEXT,
            FOREIGN KEY (producto_id) REFERENCES productos(id) ON DELETE SET NULL
        )
    """)

    # =========================
    # COMPATIBILIDADES
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS compatibilidades (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            producto_id INTEGER NOT NULL,
            vehiculo TEXT NOT NULL,
            FOREIGN KEY(producto_id)
            REFERENCES productos(id)
            ON DELETE CASCADE
        )
    """)

    # =========================
    # COMPRAS
    # =========================

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS compras (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            proveedor_id INTEGER,
            fecha TEXT NOT NULL,
            subtotal REAL DEFAULT 0,
            iva REAL DEFAULT 0,
            total REAL DEFAULT 0,
            referencia TEXT,
            notas TEXT,
            FOREIGN KEY(proveedor_id)
            REFERENCES proveedores(id)
            ON DELETE SET NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS compra_detalle (
            id INTEGER PRIMARY KEY AUTO_INCREMENT,
            compra_id INTEGER,
            producto_id INTEGER,
            cantidad INTEGER,
            costo REAL,
            subtotal REAL,
            FOREIGN KEY(compra_id)
            REFERENCES compras(id)
            ON DELETE CASCADE,
            FOREIGN KEY(producto_id)
            REFERENCES productos(id)
            ON DELETE SET NULL
        )
    """)

    # =========================
    # ÍNDICES
    # (en columnas TEXT, MySQL exige longitud de prefijo)
    # =========================

    crear_indice_si_no_existe("idx_productos_nombre", "productos", "nombre(100)")
    crear_indice_si_no_existe("idx_productos_sku", "productos", "sku")
    crear_indice_si_no_existe("idx_ventas_fecha", "ventas", "fecha(30)")
    crear_indice_si_no_existe("idx_apartados_estado", "apartados", "estado")
    crear_indice_si_no_existe("idx_apartados_producto", "apartados", "producto_id")
    crear_indice_si_no_existe("idx_venta_detalle_producto", "venta_detalle", "producto_id")
    crear_indice_si_no_existe("idx_movimientos_producto", "movimientos_inventario", "producto_id")
    crear_indice_si_no_existe("idx_compat_producto", "compatibilidades", "producto_id")
    crear_indice_si_no_existe("idx_compras_fecha", "compras", "fecha(30)")
    crear_indice_si_no_existe("idx_compra_detalle_producto", "compra_detalle", "producto_id")

    conn.commit()
    conn.close()