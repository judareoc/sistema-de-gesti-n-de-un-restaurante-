-- CLIENTES
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono TEXT UNIQUE,
    email TEXT
);

-- MESAS
CREATE TABLE IF NOT EXISTS mesas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    numero INTEGER,
    capacidad INTEGER,
    estado TEXT CHECK (estado IN ('libre','reservada','ocupada')) DEFAULT 'libre'
);

-- RESERVAS
CREATE TABLE IF NOT EXISTS reservas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    mesa_id INTEGER,
    fecha TEXT,
    estado TEXT CHECK (estado IN ('pendiente','confirmada','cancelada','finalizada')),
    FOREIGN KEY(cliente_id) REFERENCES clientes(id),
    FOREIGN KEY(mesa_id) REFERENCES mesas(id)
);

-- PRODUCTOS
CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT,
    precio REAL,
    disponible INTEGER DEFAULT 1
);

-- PEDIDOS
CREATE TABLE IF NOT EXISTS pedidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    mesa_id INTEGER,
    total REAL DEFAULT 0,
    estado TEXT CHECK (estado IN ('pendiente','en_proceso','servido','cancelado','revertido')),
    es_reversion INTEGER DEFAULT 0,
    pedido_original_id INTEGER,
    FOREIGN KEY(cliente_id) REFERENCES clientes(id),
    FOREIGN KEY(mesa_id) REFERENCES mesas(id)
);

-- DETALLE PEDIDO
CREATE TABLE IF NOT EXISTS detalle_pedido (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido_id INTEGER,
    producto_id INTEGER,
    cantidad INTEGER,
    precio_unitario REAL,
    FOREIGN KEY(pedido_id) REFERENCES pedidos(id),
    FOREIGN KEY(producto_id) REFERENCES productos(id)
);

-- FACTURAS
CREATE TABLE IF NOT EXISTS facturas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido_id INTEGER,
    total REAL,
    fecha TEXT,
    FOREIGN KEY(pedido_id) REFERENCES pedidos(id)
);

-- PAGOS
CREATE TABLE IF NOT EXISTS pagos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    factura_id INTEGER,
    monto REAL,
    metodo TEXT,
    estado TEXT CHECK (estado IN ('pendiente','pagado','fallido')),
    FOREIGN KEY(factura_id) REFERENCES facturas(id)
);

-- HISTORIAL (para undo/redo)
CREATE TABLE IF NOT EXISTS historial_operaciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    entidad TEXT,
    entidad_id INTEGER,
    accion TEXT,
    datos_antes TEXT,
    datos_despues TEXT,
    fecha TEXT
);

CREATE TABLE IF NOT EXISTS cargos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT
);

CREATE TABLE IF NOT EXISTS empleados (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    apellido TEXT NOT NULL,
    telefono TEXT,
    salario REAL,
    fecha_contrato TEXT,
    activo INTEGER DEFAULT 1,
    cargo_id INTEGER,
    FOREIGN KEY(cargo_id) REFERENCES cargos(id)
);