# Ejercicio: Herencia de Plantillas en Django

Crea una nueva página "Acerca de" que herede de `base.html` usando los tags `{% extends %}`, `{% block %}` y `{% url %}`.

## Requisitos

1. La página debe mostrar un **título propio** en la pestaña del navegador
2. Debe tener un **encabezado** (h1) con el texto "Acerca de"
3. Debe incluir un **párrafo** describiendo el proyecto
4. Debe tener un **enlace** "Volver al inicio" que use `{% url %}`
5. Debe aparecer en el **navbar** (menú de navegación)

## Paso a paso

### 1. Crear el template

Archivo: `mi_app/templates/mi_app/acerca.html`

```html
{% extends "base.html" %}

{% block title %}Acerca de - Mi Proyecto Django{% endblock %}

{% block content %}
<div class="row">
    <div class="col-md-8 mx-auto">
        <h2>Acerca de</h2>
        <p>Este es un proyecto Django de ejemplo creado para aprender 
        sobre herencia de plantillas, el patrón MTV y formularios 
        con validación backend.</p>
        <p>Tecnologías utilizadas:</p>
        <ul>
            <li>Django 6</li>
            <li>SQLite3</li>
            <li>Bootstrap 5</li>
        </ul>
        <a href="{% url 'index' %}" class="btn btn-primary">
            Volver al inicio
        </a>
    </div>
</div>
{% endblock %}
```

### 2. Agregar la vista

Añadir al archivo `mi_app/views.py`:

```python
def acerca(request):
    return render(request, "mi_app/acerca.html")
```

### 3. Agregar la URL

Añadir al archivo `mi_app/urls.py`:

```python
path("acerca/", views.acerca, name="acerca"),
```

### 4. Agregar al navbar

En `mi_app/templates/base.html`, dentro del `<ul class="navbar-nav">`, agrega:

```html
<li class="nav-item">
    <a class="nav-link" href="{% url 'acerca' %}">Acerca de</a>
</li>
```

### 5. Verificar

```bash
source .venv/bin/activate
python manage.py runserver
```

Abrir `http://127.0.0.1:8000/acerca/`

---

## Pistas si te trabas

| Problema | Solución |
|---|---|
| `TemplateDoesNotExist` | Revisa que el archivo esté en `mi_app/templates/mi_app/acerca.html` |
| NameError: name 'acerca' is not defined | Importaste la función en `urls.py` con `from . import views`? |
| NoReverseMatch | El `name='acerca'` en `urls.py` coincide con el `{% url 'acerca' %}`? |
| La página no se ve | Olvidaste `{% extends "base.html" %}` al inicio del template |

---

## Tags usados en este ejercicio

| Tag | Propósito |
|---|---|
| `{% extends "base.html" %}` | Heredar de la plantilla base |
| `{% block title %}...{% endblock %}` | Sobrescribir el título |
| `{% block content %}...{% endblock %}` | Sobrescribir el contenido |
| `{% url 'index' %}` | Generar URL dinámica por su nombre |
| `{% url 'acerca' %}` | Generar URL para el nuevo enlace |
