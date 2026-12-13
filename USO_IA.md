Herramientas utilizada:

- Github Copilot Chat
- Claude

Para que fueron utilizadas:

- Solicité recomendaciones para agrupar las funcionalidades de la aplicaciones solicitadas en las instrucciones, para un desarrollo ordenado y entendible.

- Solicité recomendaciones de estructuras de HTML para el diseño de la pagina web y la ubicación de formularios, imagenes, tarjetas etc.

- Se utilizó como copiloto para la realización de formularios.

- Se utilizó como copiloto para la realización del catalogo y la conexion con la pagina de detalle, y de comprobante.

- Se utilizó como copiloto para la validacion de Stock.

- Solicité recomendaciones para la generacion de codigo unico de cada pedido.

- Solicité una estructura para la vista en pesos Chilenos de los productos.

- Consultas y explicacion de logica de codigo.


En que parte se utilizó:

Templates: detalle.html, comprobante.html, base.html, catalogo.html
forms.py: estructura de formularios y ayuda en validaciones.
views.py: Ayuda con las validaciones de stock.


## Taller final ES4 — Cuentas, API REST y despliegue

### Herramientas utilizadas

- ChatGPT.

### ¿Para qué se utilizó?

Se utilizó como apoyo durante el desarrollo del taller para organizar las tareas y comprender los requerimientos de la pauta.

También se consultó para:

- Implementar y comprender el registro de usuarios, inicio y cierre de sesión y asociación de pedidos a las cuentas.
- Desarrollar la API REST pública y privada utilizando Django REST Framework.
- Comprender la serialización de datos, autenticación JWT y permisos de usuarios.
- Revisar las validaciones de pedidos y el descuento automático de stock.
- Resolver errores durante las pruebas de los endpoints y la integración con Django.
- Configurar variables de entorno, archivos estáticos y almacenamiento persistente.
- Apoyar el despliegue de la aplicación en Railway.

### Partes del proyecto en las que se utilizó

- `forms.py`: revisión de formularios y validaciones.
- `views.py`: revisión de la lógica de usuarios y pedidos.
- `serializers.py`: apoyo en la transformación y validación de datos.
- `api_views.py`: implementación y revisión de endpoints y permisos.
- `api_urls.py`: configuración de rutas de la API.
- `settings.py`: configuración de seguridad, JWT y despliegue.
- `urls.py`: configuración de rutas y archivos multimedia.
- `start.sh`: preparación del inicio de la aplicación en Railway.

Las sugerencias de IA fueron revisadas, adaptadas y probadas durante el desarrollo para comprobar su funcionamiento en el proyecto.
