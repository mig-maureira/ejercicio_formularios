
# 📬 Módulo de Contacto - Proyecto Django

Este proyecto incluye un módulo para la gestión de mensajes de contacto utilizando **Django**. Permite a los usuarios enviar mensajes a través de un formulario, validando los datos ingresados y almacenándolos de forma segura en la base de datos.

---

## 🚀 Características Principales

- **Almacenamiento en Base de Datos:**  
  Utiliza un modelo de Django (`Contacto`) para guardar el nombre, correo y mensaje de cada solicitud.

- **Validaciones Personalizadas:**
  - Exige que el usuario ingrese al menos un nombre y un apellido (mínimo dos palabras).
  - Bloquea el uso de correos electrónicos temporales o falsos (específicamente del dominio `@mailinator.com`).
  - Verifica que el mensaje tenga una longitud mínima de 10 caracteres.

- **Diseño Integrado:**  
  El formulario utiliza widgets preconfigurados con clases de Bootstrap (`form-control`) y *placeholders* para facilitar la integración con el Frontend.

- **Doble Modalidad de Vista:**
  - **Vista Dedicada (`contacto`):**  
    Carga una página exclusiva para el contacto y redirige a una vista de éxito (`enviado.html`).
  - **Vista de Inicio / Single Page (`inicio`):**  
    Procesa el formulario directamente en la página principal (`index.html`) y está preparada para disparar un modal de éxito dinámico en el Frontend sin recargar o cambiar de vista de forma intrusiva.

---

## 📂 Estructura del Código

El módulo se compone de los siguientes archivos clave:

- **`models.py`:**  
  Define la tabla `Contacto` en la base de datos con los campos `nombre` (máximo 80 caracteres), `correo` y `mensaje`.

- **`forms.py`:**  
  Define `ContactoForm`, el cual se encarga de renderizar los campos y ejecutar la lógica de validación de datos limpios (`clean_nombre` y `clean`).

- **`views.py`:**  
  Contiene la lógica del controlador. Gestiona tanto las peticiones **GET** (para mostrar los formularios vacíos) como las peticiones **POST** (para validar datos, crear los registros en la BD e indicar qué plantillas o modales se deben mostrar).

---

## 🛠️ Requisitos Previos

Para que este módulo funcione correctamente en tu proyecto Django, asegúrate de tener:

- Django instalado y configurado en tu entorno virtual.
- La aplicación registrada en la lista `INSTALLED_APPS` de tu archivo `settings.py`.
- Las plantillas HTML correspondientes creadas en tu directorio `templates/`:
  - `index.html`
  - `contacto/contacto.html`
  - `contacto/enviado.html`

---

## ⚙️ Instalación y Uso

### 1️⃣ Ejecutar las migraciones

Dado que hay un modelo nuevo, debes aplicar los cambios en la base de datos ejecutando:

```bash
python manage.py makemigrations
python manage.py migrate
```
## 🔗 Configurar las URLs

Asegúrate de importar las vistas en tu archivo `urls.py` y enlazarlas a sus respectivas rutas:

```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('contacto/', views.contacto, name='contacto'),
]
```
## 🪟 Configurar el Modal en el Template (`index.html`)

Aprovecha la variable `modal` que envía la vista `inicio` para desplegar el modal con JavaScript o etiquetas condicionales de Django, por ejemplo:

```html
{% if modal == 'contacto_ok' %}
    <script>
        // Lógica para abrir el modal automáticamente
    </script>
{% endif %}
```