# Tienda de Juegos de Mesa — DjangoBoard

**Asignatura:** TI3041 — Programación Back End  
**Integrante:** Yamil Nayen  
**Repositorio:** https://github.com/yamill22/Tienda_Juegos_De_Mesa_S3  
**Aplicación publicada:** https://tiendajuegosdemesas3-production.up.railway.app/

## Ejecución local

1. Clonar el repositorio y entrar a la carpeta:

```powershell
git clone https://github.com/yamill22/Tienda_Juegos_De_Mesa_S3.git
cd Tienda_Juegos_De_Mesa_S3
```

2. Crear y activar el entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Instalar las dependencias:

```powershell
pip install -r requirements.txt
```

4. Crear el archivo local `.env` a partir de la plantilla:

```powershell
Copy-Item .env.example .env
```

Generar una clave secreta local:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiar el resultado en `DJANGO_SECRET_KEY` dentro de `.env`. Para desarrollo local, configurar `DJANGO_DEBUG=True`, `DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost` y dejar `DJANGO_CSRF_TRUSTED_ORIGINS` vacío. No utilizar la clave secreta de producción.

5. Aplicar migraciones e iniciar el servidor:

```powershell
python manage.py migrate
python manage.py runserver
```

La aplicación queda disponible en http://127.0.0.1:8000/.

## Usuarios de prueba

Contraseña de las cuentas de demostración: `Inacap.2026`.

| Usuario | Grupo | Permisos |
|---|---|---|
| `admin` | Ninguno | Staff y superusuario |
| `bodega` | Bodega | Staff |
| `cliente1` | Ninguno | Usuario normal |
| `cliente2` | Ninguno | Usuario normal |

En la aplicación publicada, `cliente1` y `cliente2` tienen al menos dos pedidos cada uno.

## API REST

**URL base:** `https://tiendajuegosdemesas3-production.up.railway.app`

Todas las rutas se encuentran bajo `/api/`.

| Método | Ruta | ¿Requiere token? | Descripción |
|---|---|---|---|
| GET | `/api/categorias/` | No | Lista las categorías. |
| GET | `/api/juegos/` | No | Lista los juegos disponibles. Permite filtrar con `categoria` y buscar con `buscar`. |
| GET | `/api/juegos/<id>/` | No | Obtiene el detalle de un juego disponible. |
| POST | `/api/token/` | No | Obtiene los tokens JWT de acceso y renovación. |
| POST | `/api/token/refresh/` | No | Renueva el token de acceso. |
| GET | `/api/pedidos/` | Sí | Lista los pedidos del usuario autenticado. |
| GET | `/api/pedidos/<id>/` | Sí | Obtiene un pedido propio. |
| POST | `/api/pedidos/` | Sí | Crea un pedido asociado al usuario autenticado. |
| PATCH | `/api/juegos/<id>/` | Sí, solo staff | Modifica precio, stock o disponibilidad de un juego. |

### Ejemplos de peticiones

Obtener categorías y juegos:

```bash
curl https://tiendajuegosdemesas3-production.up.railway.app/api/categorias/
curl https://tiendajuegosdemesas3-production.up.railway.app/api/juegos/
```

Buscar juegos por nombre y categoría:

```bash
curl "https://tiendajuegosdemesas3-production.up.railway.app/api/juegos/?categoria=2&buscar=catan"
```

Obtener tokens JWT:

```bash
curl -X POST https://tiendajuegosdemesas3-production.up.railway.app/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"cliente1","password":"Inacap.2026"}'
```

Consultar pedidos propios (reemplazar `TOKEN_DE_ACCESO` por el token recibido):

```bash
curl https://tiendajuegosdemesas3-production.up.railway.app/api/pedidos/ \
  -H "Authorization: Bearer TOKEN_DE_ACCESO"
```

Crear un pedido (reemplazar `ID_JUEGO_DISPONIBLE` por el ID numérico de un juego con stock; esta petición registra una compra y descuenta stock):

```bash
curl -X POST https://tiendajuegosdemesas3-production.up.railway.app/api/pedidos/ \
  -H "Authorization: Bearer TOKEN_DE_ACCESO" \
  -H "Content-Type: application/json" \
  -d '{"juego":4,"telefono":"+56988776655","cantidad":1}'
```

Modificar el stock (reemplazar el token por uno de un usuario staff):

```bash
curl -X PATCH https://tiendajuegosdemesas3-production.up.railway.app/api/juegos/4/ \
  -H "Authorization: Bearer TOKEN_STAFF" \
  -H "Content-Type: application/json" \
  -d '{"stock":7}'
```

Las rutas privadas utilizan `Authorization: Bearer <token>`. Los pedidos solo pueden consultarse por su propietario y la modificación de juegos está reservada a usuarios staff.
