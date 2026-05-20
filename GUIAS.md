# Guía de Django: Plantillas, Herencia, Formularios y MTV

## Índice

1. [Principio DRY](#1-principio-dry)
2. [Herencia de Plantillas](#2-herencia-de-plantillas)
3. [Estructura de base.html](#3-estructura-de-basehtml)
4. [Patrón MTV](#4-patrón-mtv)
5. [Formularios con Validación Backend](#5-formularios-con-validación-backend)
6. [Paso a Paso del Levantamiento](#6-paso-a-paso-del-levantamiento)

---

## 1. Principio DRY

**DRY** significa **Don't Repeat Yourself** (No te repitas). Es un principio fundamental de la ingeniería de software que busca reducir la duplicación de código.

### ¿Cómo aplica DRY en Django?

Django aplica DRY de varias formas:

- **Herencia de plantillas**: en lugar de repetir header, navbar y footer en cada página, los defines una vez en `base.html` y los reutilizas.
- **ORM (Object-Relational Mapping)**: defines los modelos una vez y Django genera automáticamente las consultas SQL.
- **Formularios**: defines los campos y validaciones en una sola clase `Form` y Django renderiza el HTML y valida los datos automáticamente.
- **Admin interface**: registras el modelo en `admin.py` y Django genera automáticamente un panel de administración.

### Ejemplo práctico

**Sin DRY** (copiar y pegar en cada template):

```html
<!-- pagina1.html -->
<!DOCTYPE html>
<html>
<head><title>Página 1</title></head>
<body>
    <header>Mi Sitio</header>
    <nav>Menú</nav>
    <main>Contenido de página 1</main>
    <footer>Footer 2026</footer>
</body>
</html>

<!-- pagina2.html -->
<!DOCTYPE html>
<html>
<head><title>Página 2</title></head>
<body>
    <header>Mi Sitio</header>
    <nav>Menú</nav>
    <main>Contenido de página 2</main>
    <footer>Footer 2026</footer>
</body>
</html>
```

**Con DRY** (usando herencia):

```html
<!-- base.html -->
<!DOCTYPE html>
<html>
<head><title>{% block title %}Mi Sitio{% endblock %}</title></head>
<body>
    <header>Mi Sitio</header>
    <nav>Menú</nav>
    <main>{% block content %}{% endblock %}</main>
    <footer>Footer 2026</footer>
</body>
</html>

<!-- pagina1.html -->
{% extends "base.html" %}
{% block title %}Página 1{% endblock %}
{% block content %}Contenido de página 1{% endblock %}

<!-- pagina2.html -->
{% extends "base.html" %}
{% block title %}Página 2{% endblock %}
{% block content %}Contenido de página 2{% endblock %}
```

---

## 2. Herencia de Plantillas

La herencia de plantillas es el mecanismo de Django para reutilizar HTML. Permite definir una plantilla "base" con la estructura común del sitio y luego "extenderla" en plantillas hijas que solo definen el contenido específico.

### Bloques (`{% block %}`)

Los bloques son secciones de la plantilla base que las hijas pueden **sobrescribir**:

```html
{% block nombre_del_bloque %}
    Contenido por defecto (opcional)
{% endblock %}
```

### Extender (`{% extends %}`)

Las plantillas hijas usan `{% extends %}` para indicar qué plantilla base están heredando:

```html
{% extends "base.html" %}
```

Una plantilla que extiende a otra solo puede contener bloques `{% block %}`. Cualquier contenido fuera de los bloques es ignorado.

### Include (`{% include %}`)

Además de herencia, Django permite **incluir** plantillas dentro de otras:

```html
{% include "navbar.html" %}
```

Esto es útil para componentes muy específicos (ej: un widget, un modal) que se reutilizan en distintas partes del sitio pero no pertenecen a la estructura base.

### Ejemplo completo del proyecto

**base.html** (plantilla base):
```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Mi Proyecto{% endblock %}</title>
    <link href="bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <header>...</header>
    <nav>...</nav>
    <main>{% block content %}{% endblock %}</main>
    <footer>...</footer>
</body>
</html>
```

**index.html** (plantilla hija):
```html
{% extends "base.html" %}
{% block title %}Inicio{% endblock %}
{% block content %}
    <h2>Bienvenido</h2>
    <p>Contenido del inicio</p>
{% endblock %}
```

---

## 3. Estructura de base.html

La plantilla `base.html` es el **esqueleto** del sitio web. Contiene los elementos comunes a todas las páginas:

### Header (Encabezado)

```html
<header class="bg-primary text-white text-center py-3">
    <h1>Mi Proyecto Django</h1>
    <p>Aprendiendo Django con plantillas y formularios</p>
</header>
```

Función: mostrar el título del sitio y una breve descripción. Es la identidad visual que aparece en todas las páginas.

### Navbar (Barra de navegación)

```html
<nav class="navbar navbar-expand-lg navbar-dark bg-dark">
    <div class="container">
        <a class="navbar-brand" href="{% url 'index' %}">Inicio</a>
        <div class="collapse navbar-collapse" id="navbarNav">
            <ul class="navbar-nav ms-auto">
                <li class="nav-item">
                    <a class="nav-link" href="{% url 'index' %}">Inicio</a>
                </li>
                <li class="nav-item">
                    <a class="nav-link" href="{% url 'contacto' %}">Contacto</a>
                </li>
            </ul>
        </div>
    </div>
</nav>
```

Función: permitir la navegación entre las distintas secciones del sitio. Usa el tag `{% url %}` para generar las rutas dinámicamente (si cambias la URL en `urls.py`, se actualiza automáticamente).

### Main (Contenido principal)

```html
<main class="container my-4">
    {% block content %}
    {% endblock %}
</main>
```

Función: aquí es donde cada plantilla hija inyecta su contenido específico. El bloque `{% block content %}` actúa como un "hueco" que se llena desde cada página.

### Footer (Pie de página)

```html
<footer class="bg-dark text-white text-center py-3 mt-5">
    <p>&copy; 2026 Mi Proyecto Django. Todos los derechos reservados.</p>
</footer>
```

Función: contiene información del copyright, enlaces legales, etc. Aparece en todas las páginas automáticamente.

---

## 4. Patrón MTV

Django sigue el patrón **MTV** (Model-Template-View), una variación del clásico MVC (Model-View-Controller):

### Model (Modelo)

Representa los datos y la lógica de negocio. Se definen como clases de Python que heredan de `models.Model`:

```python
# mi_app/models.py
from django.db import models

class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
```

Cada clase se convierte en una tabla en la base de datos. Cada atributo es una columna.

### Template (Plantilla)

Es la capa de presentación. Archivos HTML con sintaxis especial de Django (tags `{% %}` y variables `{{ }}`):

```html
<!-- contacto.html -->
{% extends "base.html" %}
{% block content %}
    <form method="post">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit">Enviar</button>
    </form>
{% endblock %}
```

### View (Vista)

Contiene la lógica de negocio que conecta el Modelo con la Plantilla. Recibe una petición HTTP, procesa datos y devuelve una respuesta:

```python
# mi_app/views.py
def contacto(request):
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contacto_exitoso")
    else:
        form = ContactoForm()
    return render(request, "mi_app/contacto.html", {"form": form})
```

### Comparativa MVC vs MTV

| MVC (clásico) | MTV (Django) | Función |
|:---:|:---:|---|
| Model | **Model** | Datos y lógica de negocio |
| View | **Template** | Presentación (HTML) |
| Controller | **View** | Lógica que conecta Model y Template |

### Flujo de una petición en Django

```
Usuario → URL → View → Model (si necesita datos)
                → Template (renderiza HTML)
                → Respuesta HTTP al usuario
```

---

## 5. Formularios con Validación Backend

Los formularios de Django permiten capturar datos del usuario y validarlos **del lado del servidor**.

### Crear un Formulario

Se define una clase que hereda de `forms.Form` o `forms.ModelForm`:

```python
# mi_app/forms.py
from django import forms
from .models import Contacto

class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = ["nombre", "email", "mensaje"]
```

### Validación personalizada (`clean_<campo>`)

Django ejecuta la validación de cada campo automáticamente, pero puedes agregar reglas personalizadas:

```python
def clean_nombre(self):
    nombre = self.cleaned_data.get("nombre")
    if len(nombre.strip()) < 2:
        raise forms.ValidationError(
            "El nombre debe tener al menos 2 caracteres."
        )
    return nombre.strip()

def clean_mensaje(self):
    mensaje = self.cleaned_data.get("mensaje")
    if len(mensaje.strip()) < 10:
        raise forms.ValidationError(
            "El mensaje debe tener al menos 10 caracteres."
        )
    return mensaje.strip()
```

### Procesar el formulario en la vista

```python
def contacto(request):
    if request.method == "POST":
        form = ContactoForm(request.POST)      # Datos del usuario
        if form.is_valid():                    # Validación backend
            form.save()                        # Guarda en BD
            return redirect("contacto_exitoso")
    else:
        form = ContactoForm()                  # Formulario vacío
    return render(request, "contacto.html", {"form": form})
```

### Mostrar errores en la plantilla

```html
{% if form.errors %}
<div class="alert alert-danger">
    <strong>Errores:</strong>
    <ul>
        {% for field in form %}
            {% for error in field.errors %}
                <li>{{ error }}</li>
            {% endfor %}
        {% endfor %}
    </ul>
</div>
{% endif %}
```

La validación **backend** es obligatoria por seguridad. Nunca confíes solo en la validación del lado del cliente (JavaScript/HTML5).

---

## 6. Paso a Paso del Levantamiento

### Requisitos
- Python 3.12+
- pip (gestor de paquetes)

### Paso 1: Clonar o crear el proyecto

```bash
# Si ya existe el repositorio
cd /workspaces/Leccion-3-modulo-6-
```

### Paso 2: Crear el entorno virtual

```bash
python3 -m venv .venv
```

Esto crea una carpeta `.venv` con un Python aislado del sistema.

### Paso 3: Activar el entorno virtual

```bash
source .venv/bin/activate
```

Tu prompt cambiará para mostrar `(.venv)`.

### Paso 4: Instalar Django

```bash
pip install django
```

Verifica la instalación:

```bash
python -m django --version
# Debería mostrar: 6.0.5
```

### Paso 5: Crear el proyecto Django

```bash
django-admin startproject django_project .
```

El `.` al final indica que se cree en el directorio actual. Esto genera:

```
django_project/
├── __init__.py
├── settings.py     → Configuración del proyecto
├── urls.py         → Rutas principales
├── wsgi.py
└── asgi.py
```

### Paso 6: Crear la aplicación

```bash
python manage.py startapp mi_app
```

Esto genera:

```
mi_app/
├── __init__.py
├── admin.py        → Registro de modelos para el admin
├── apps.py
├── models.py       → Definición de modelos (tablas BD)
├── tests.py
├── urls.py         → (creado manualmente)
├── forms.py        → (creado manualmente)
└── views.py        → Lógica de las vistas
```

### Paso 7: Configurar settings.py

Agregar `mi_app` a `INSTALLED_APPS`:

```python
INSTALLED_APPS = [
    ...
    "mi_app",
]
```

### Paso 8: Crear los archivos del proyecto

Crear la estructura de templates:

```bash
mkdir -p mi_app/templates/mi_app/
```

Archivos a crear:

| Archivo | Propósito |
|---|---|
| `mi_app/templates/base.html` | Plantilla base con header, navbar, footer |
| `mi_app/templates/mi_app/index.html` | Página de inicio |
| `mi_app/templates/mi_app/contacto.html` | Formulario de contacto |
| `mi_app/templates/mi_app/contacto_exitoso.html` | Confirmación de envío |
| `mi_app/urls.py` | Rutas de la app |
| `mi_app/forms.py` | Formulario con validación |
| `django_project/urls.py` | Incluir rutas de la app |

### Paso 9: Crear y aplicar migraciones

```bash
python manage.py makemigrations
python manage.py migrate
```

`makemigrations` genera los archivos de migración (cambios a la BD).  
`migrate` aplica esos cambios a la base de datos SQLite.

### Paso 10: Verificar el proyecto

```bash
python manage.py check
# Debería mostrar: System check identified no issues (0 silenced).
```

### Paso 11: Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

Abrir en el navegador: `http://127.0.0.1:8000/`

### Paso 12: Probar el formulario

1. Ir a `http://127.0.0.1:8000/contacto/`
2. Probar enviar el formulario vacío (deben mostrarse errores de validación)
3. Probar con datos válidos (debe redirigir a la página de éxito)

### Resumen de comandos

```bash
python3 -m venv .venv                    # Crear entorno virtual
source .venv/bin/activate                # Activar entorno
pip install django                       # Instalar Django
django-admin startproject django_project .  # Crear proyecto
python manage.py startapp mi_app         # Crear app
python manage.py makemigrations          # Generar migraciones
python manage.py migrate                 # Aplicar migraciones
python manage.py runserver               # Iniciar servidor
```

---

## Resumen

| Concepto | Descripción |
|---|---|
| **DRY** | No repetir código. Usar herencia para reutilizar estructura. |
| **base.html** | Plantilla con header, navbar, footer + bloques para contenido. |
| **{% extends %}** | Hereda de una plantilla base. |
| **{% block %}** | Define secciones que las hijas pueden sobrescribir. |
| **{% include %}** | Incluye otra plantilla dentro de la actual. |
| **MTV** | Model (datos) → Template (presentación) → View (lógica). |
| **ModelForm** | Genera formulario automáticamente desde un modelo. |
| **clean_<campo>** | Valida un campo específico en el backend. |
| **SQLite3** | BD por defecto de Django, sin configuración adicional. |

---

*Documentación generada para la Lección 3 - Módulo 6*
