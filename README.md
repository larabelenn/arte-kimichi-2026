# Arte Kimichi 🎨

## Descripción del proyecto

Arte Kimichi es una aplicación web orientada a artistas y emprendedores creativos que realizan trabajos personalizados por encargo.

Su objetivo es centralizar la gestión de pedidos, clientes y avances de producción en un espacio digital organizado, intuitivo y visual.

Cada artista dispone de su propio taller virtual, mientras que los clientes pueden consultar el estado de sus encargos mediante un código único de seguimiento, sin necesidad de registrarse.

## Funcionalidades principales

- Registro e inicio de sesión de artistas.
- Dashboard con estadísticas y pedidos recientes.
- Gestión de pedidos personalizados.
- Gestión de clientes.
- Gestión de estados y etiquetas personalizadas.
- Registro de avances con imágenes y descripciones.
- Historial de cambios de estado.
- Seguimiento público mediante código único.
- Búsqueda y filtrado de información.
- Panel de administración.
- Separación de información entre artistas.

## Tecnologías utilizadas

- Python
- Django
- SQLite
- HTML5
- CSS3
- JavaScript
- Django Template Language
- Pillow

## Arquitectura

El proyecto utiliza una arquitectura monolítica basada en Django y su patrón MVT (Model-View-Template).

La aplicación se encuentra organizada en cuatro módulos principales:

| Módulo | Responsabilidad |
| --- | --- |
| usuarios | Autenticación, registro, dashboard y clientes |
| pedidos | Gestión de pedidos personalizados |
| catalogos | Administración de estados y etiquetas |
| seguimiento | Consulta pública, historial y avances visuales |

## Instalación

Se requiere Python instalado en el equipo.

### 1. Crear un entorno virtual

```powershell
python -m venv .venv
```

### 2. Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instalar las dependencias

```powershell
pip install -r requirements.txt
```

### 4. Aplicar las migraciones

```powershell
python manage.py migrate
```

### 5. Crear un administrador

```powershell
python manage.py createsuperuser
```

### 6. Iniciar la aplicación

```powershell
python manage.py runserver
```

Acceder desde el navegador a:

http://127.0.0.1:8000/

## Uso de la aplicación

### Artistas

El artista puede crear una cuenta, acceder a su taller virtual, configurar sus estados y etiquetas, registrar clientes, crear pedidos y publicar avances de sus trabajos.

### Clientes

Los clientes pueden ingresar a la sección de seguimiento e introducir el código único proporcionado por el artista para consultar el estado y los avances de su pedido.

No necesitan crear una cuenta.

### Administradores

El administrador puede acceder al panel de administración de Django mediante:

http://127.0.0.1:8000/admin/

## Requerimientos académicos

- Arquitectura monolítica con Django y templates.
- Base de datos relacional.
- Más de diez vistas distintas.
- Vistas basadas en clases (CBV).
- Operaciones CRUD en múltiples entidades.
- Programación orientada a objetos.
- Validaciones de formularios en frontend y backend.
- Herencia de templates.
- Uso de archivos estáticos CSS y JavaScript.
- Búsquedas y filtros visuales.
- Autenticación y protección de vistas.
- Panel de administración con búsquedas, filtros y ordenamientos.

## Diseño visual

La identidad visual de Arte Kimichi está inspirada en el universo artesanal, utilizando colores pastel, formas orgánicas, elementos florales y una estética editorial.

## Contexto académico

Proyecto desarrollado como trabajo práctico integrador.

## Integrantes del Equipo

* Lara Bittola
[Github](https://github.com/larabelenn)
[Linkedin](https://www.linkedin.com/in/lara-bittola/)

* Mateo Porchedda 
[Github](https://github.com/mateoporchedda)
[Linkedin](https://www.linkedin.com/in/mateo-porchedda-979606245/)

Arte Kimichi - 2026.
