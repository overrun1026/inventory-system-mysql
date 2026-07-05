# Inventory System - MySQL

Sistema de inventario desarrollado en Python utilizando **Programación Orientada a Objetos (POO)** y **MySQL** como sistema de almacenamiento de datos.

Este proyecto forma parte de mi portafolio de Backend y DevOps, donde muestro la evolución de una misma aplicación utilizando diferentes tecnologías.

---

# Tecnologías utilizadas

- Python 3.14
- MySQL Server
- MySQL Workbench
- mysql-connector-python
- python-dotenv
- Git
- GitHub

---

# Características

Actualmente el sistema permite:

- Agregar productos
- Listar productos
- Buscar productos por código
- Editar productos
- Eliminar productos

Toda la información se almacena en una base de datos MySQL.

---

# Estructura del proyecto

```text
inventory-system-mysql/
│
├── app/
│   ├── database/
│   │   ├── __init__.py
│   │   └── db.py
│   │
│   └── products/
│       ├── __init__.py
│       └── product_manager.py
│
├── .env.example
├── .gitignore
├── database.sql
├── README.md
├── requirements.txt
└── main.py
```

---

# Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/overrun1026/inventory-system-mysql.git
```

## 2. Entrar al proyecto

```bash
cd inventory-system-mysql
```

## 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

---

# Crear la base de datos

Abrir **MySQL Workbench** y ejecutar el siguiente script SQL:

```sql
CREATE DATABASE inventory_system;

USE inventory_system;

CREATE TABLE products (
    codigo INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    descripcion TEXT,
    categoria VARCHAR(50),
    proveedor VARCHAR(100),
    precio_compra DECIMAL(10,2),
    precio_venta DECIMAL(10,2),
    stock INT,
    stock_minimo INT,
    estado BOOLEAN
);
```

---

# Variables de entorno

Este proyecto utiliza un archivo `.env` para almacenar las credenciales de conexión a MySQL.

Crear un archivo llamado:

```text
.env
```

en la raíz del proyecto utilizando como referencia el archivo:

```text
.env.example
```

Contenido del archivo:

```text
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_NAME=inventory_system
```

---

# Ejecutar el proyecto

```bash
python main.py
```

---

# Verificar los datos en MySQL (Opcional)

Para comprobar los registros almacenados en la base de datos puedes ejecutar:

```sql
SELECT * FROM products;
```

---

# Próximas mejoras

- Manejo de excepciones de MySQL.
- Validación de datos.
- Refactorización utilizando una capa de acceso a datos.
- Migración a PostgreSQL.
- Docker.
- Docker Compose.
- API REST.
- Pruebas automatizadas.

---

# Evolución del proyecto

Este proyecto hace parte de una serie donde la misma aplicación evoluciona utilizando diferentes tecnologías.

- ✅ Inventory System (JSON)
- ✅ Inventory System (MySQL)
- ⏳ Inventory System (PostgreSQL)
- ⏳ Inventory System (Docker)

---

# Autor

**Leonardo Gracia**

Proyecto desarrollado como parte de mi proceso de aprendizaje en Python, Backend y DevOps.