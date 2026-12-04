# Documentación técnica — Plantilla WebApp

- Código de documento: `DOC-TEC-PW-001`
- Versión del documento: `1.1.0`
- Versión del software: `0.1.0`
- Fecha de emisión: `2026-12-01`
- Última actualización: `2026-12-01`
- Estado: `Línea base verificada`

---

## Índice

1. [Identificación del documento y datos del proyecto](#1-identificación-del-documento-y-datos-del-proyecto)
2. [Resumen ejecutivo](#2-resumen-ejecutivo)
3. [Función principal, alcance y exclusiones](#3-función-principal-alcance-y-exclusiones)
4. [Arquitectura con diagrama Mermaid y flujo principal](#4-arquitectura-con-diagrama-mermaid-y-flujo-principal)
5. [Estructura real del repositorio](#5-estructura-real-del-repositorio)
6. [Tecnologías, lenguajes, frameworks y dependencias con su función](#6-tecnologías-lenguajes-frameworks-y-dependencias-con-su-función)
7. [Bases de datos, integraciones y configuración por entorno, sin credenciales](#7-bases-de-datos-integraciones-y-configuración-por-entorno-sin-credenciales)
8. [Instalación, ejecución, pruebas y despliegue](#8-instalación-ejecución-pruebas-y-despliegue)
9. [API/endpoints y comportamiento funcional relevante](#9-apiendpoints-y-comportamiento-funcional-relevante)
10. [Operación, seguridad, privacidad, respaldo y recuperación](#10-operación-seguridad-privacidad-respaldo-y-recuperación)
11. [Soporte técnico y procedimiento de reporte](#11-soporte-técnico-y-procedimiento-de-reporte)
12. [Versión, fecha de actualización e historial de cambios](#12-versión-fecha-de-actualización-e-historial-de-cambios)

[Anexo A. Evidencias de verificación](#anexo-a-evidencias-de-verificación)

> Documento generado siguiendo el estándar [`STD-DOC-TEC-001`](PLANTILLA-DOCUMENTACION-TECNICA.md).
> Toda afirmación se respalda con ruta y línea de código, o con una salida de consola.

---

## 1. Identificación del documento y datos del proyecto

| Campo | Valor | Evidencia |
| --- | --- | --- |
| Título | Documentación técnica — Plantilla WebApp | Este documento |
| Código de documento | `DOC-TEC-PW-001` | Este documento |
| Nombre del proyecto | `plantilla-webapp` | `pyproject.toml:6` |
| Descripción del proyecto | Plantilla base para aplicaciones web con Flask | `pyproject.toml:8` |
| Versión del software | `0.1.0` | `pyproject.toml:7` |
| Versión del documento | `1.1.0` | Este documento |
| Fecha de emisión | `2026-12-01` | Fecha de auditoría |
| Última actualización | `2026-12-01` | Fecha de auditoría |
| Estado | Línea base verificada | Este documento |
| Responsable técnico | `ceqm2007-sys` | `git config user.name` |
| Correo de contacto | `ceqm.2007@gmail.com` | `git config user.email` |
| Repositorio | Local, rama `main`, sin commits | `git status` |
| Ruta auditada | `C:\Users\Estudiante\Documents\Proyectos\Repositorios\Plantilla-webapp` | Entorno de trabajo |
| Idioma del proyecto | Español | Comentarios, plantillas y README |
| Audiencia | Desarrollo, operaciones, soporte y auditoría | Este documento |
| Método de revisión | Inspección estática del código y verificación del entorno local | Anexo A |

**Alcance de la revisión:** árbol de trabajo actual, sin historial de commits
(`git log` responde `your current branch 'main' does not have any commits yet`).
Todas las versiones instaladas se obtuvieron del entorno virtual `.venv`.

---

## 2. Resumen ejecutivo

`plantilla-webapp` es una base mínima para iniciar aplicaciones web con Flask. Provee una
fábrica de aplicación, configuración por variables de entorno, un *blueprint* con una única
ruta HTML, plantillas Jinja2, archivos estáticos y una suite de dos pruebas de humo.

**Estado verificado del entorno:**

- Python `3.11.1` disponible en `.venv`; las dependencias del proyecto **no están instaladas**
  (solo `pip 22.3.1` y `setuptools 65.5.0`).
- La suite de pruebas **no puede ejecutarse todavía**: `pytest` no está instalado
  (`No module named pytest`).
- No existe base de datos, API JSON, autenticación, contenedores ni configuración de CI/CD.
- El repositorio Git no tiene commits y el archivo `.env` local está vacío.

**Riesgos principales:** clave secreta por defecto en el código, `FLASK_DEBUG=true` en el
ejemplo de entorno, ausencia de servidor de producción y falta de *lockfile* de dependencias.

**Conclusión:** la plantilla es coherente y pequeña, apta como punto de partida, pero requiere
instalar dependencias y endurecer la configuración antes de cualquier uso fuera de desarrollo.

---

## 3. Función principal, alcance y exclusiones

**Función principal:** ofrecer un esqueleto funcional de aplicación web Flask con separación
de configuración, rutas, vistas y pruebas, listo para extenderse.

### 3.1 Incluye

| Elemento | Evidencia |
| --- | --- |
| Fábrica de aplicación `create_app()` | `app/__init__.py:7-14` |
| Registro de *blueprints* | `app/__init__.py:12` |
| Configuración por entorno con clases | `app/config.py:10-35` |
| Carga de `.env` con `python-dotenv` | `app/config.py:6-7` |
| Ruta HTML de inicio | `app/routes/home.py:6-9` |
| Plantilla base con bloques Jinja2 | `app/templates/base.html:6,17,26` |
| Página de inicio | `app/templates/index.html:1-14` |
| Hoja de estilos base | `app/static/css/style.css:1-76` |
| Punto de entrada JavaScript | `app/static/js/main.js:1-4` |
| Pruebas de humo de la ruta principal | `tests/test_home.py:1-8` |
| *Fixtures* de aplicación y cliente de pruebas | `tests/conftest.py:7-15` |
| Documentación de comandos | `docs/comandos.md:1-35` |
| Entorno virtual y exclusiones de Git | `.gitignore:1-25` |

### 3.2 Excluye

| Elemento excluido | Evidencia de ausencia |
| --- | --- |
| Base de datos y modelos | No existe carpeta `models/`, migraciones ni ORM en dependencias (`pyproject.toml:11-14`) |
| Autenticación y autorización | No hay módulos de *login*, sesiones ni *middlewares* de seguridad |
| API REST/JSON | La única ruta devuelve HTML (`app/routes/home.py:9`) |
| Lógica de negocio | Solo existe la ruta de inicio |
| Contenedores y orquestación | No existe `Dockerfile`, `docker-compose.yml` ni `k8s/` |
| CI/CD | No existe `.github/`, `.gitlab-ci.yml` ni equivalente |
| Servidor WSGI de producción | No hay `gunicorn`, `waitress` ni `uwsgi` en dependencias |
| Internacionalización | Textos fijos en español, sin catálogos de traducción |
| Observabilidad | Sin *logging* estructurado, métricas ni trazas |

### 3.3 Límites y supuestos

- El proyecto se ejecuta con el servidor de desarrollo de Flask (`run.py:10`).
- `docs/examples/` contiene ejercicios de consola conservados como referencia; **no forman
  parte de la aplicación** (`docs/examples/app.py`, `docs/examples/modulo_clear.py`).
- Se asume despliegue local o en un entorno controlado; no hay configuración de producción.

---

## 4. Arquitectura con diagrama Mermaid y flujo principal

### 4.1 Diagrama de componentes

```mermaid
flowchart LR
  U["Navegador del usuario"] -->|"HTTP GET /"| W["Flask WSGI<br/>run.py"]
  W --> F["create_app()<br/>app/__init__.py"]
  F --> C["Config<br/>app/config.py<br/>dotenv + variables de entorno"]
  F --> R["Blueprint home<br/>app/routes/home.py"]
  R --> T["Jinja2<br/>templates/index.html"]
  T --> B["templates/base.html"]
  T --> S["Estáticos<br/>css/style.css<br/>js/main.js"]
```

### 4.2 Diagrama de secuencia del flujo principal

```mermaid
sequenceDiagram
  participant U as Usuario
  participant R as run.py
  participant A as create_app()
  participant C as Config
  participant H as home_bp
  U->>R: python run.py
  R->>A: create_app()
  A->>C: from_object(Config)
  A->>H: register_blueprint(home_bp)
  R-->>U: Servidor en 127.0.0.1:5000
  U->>H: GET /
  H-->>U: 200 text/html (index.html)
```

### 4.3 Pasos del flujo

| # | Entrada | Componente | Salida |
| --- | --- | --- | --- |
| 1 | `python run.py` | `run.py:6` | Instancia de aplicación |
| 2 | Creación | `app/__init__.py:7-10` | `Flask(__name__)` con `Config` cargada |
| 3 | Registro | `app/__init__.py:12` | *Blueprint* `home` disponible |
| 4 | Arranque | `run.py:9-10` | Servidor de desarrollo en el puerto 5000 |
| 5 | `GET /` | `app/routes/home.py:6-9` | Renderiza `index.html` |
| 6 | Render | `app/templates/index.html:1` | Hereda `base.html` y aplica bloques |
| 7 | Respuesta | Flask | `200 OK`, `text/html` |

### 4.4 Decisiones de diseño

- **Patrón aplicación-fábrica** (`app/__init__.py:7`): permite crear instancias con distinta
  configuración, lo que facilita las pruebas (`tests/conftest.py:9`).
- **Blueprints** (`app/routes/home.py:3`): prepara la modularización por dominio.
- **Configuración por clases** (`app/config.py:10-35`): separa desarrollo, pruebas y producción.
- **Plantilla base con herencia Jinja2** (`app/templates/base.html`): centraliza estructura,
  estilos y scripts.

---

## 5. Estructura real del repositorio

Árbol verificado, excluyendo `.git/`, `.venv/` y `__pycache__/`:

```text
Plantilla-webapp/
├── app/
│   ├── __init__.py              # create_app(): fábrica y registro de blueprints
│   ├── config.py                # Config, Development/Testing/Production y carga de .env
│   ├── routes/
│   │   ├── __init__.py          # exporta home_bp
│   │   └── home.py              # ruta GET /
│   ├── static/
│   │   ├── css/style.css        # estilos base con variables CSS
│   │   ├── js/main.js           # inicialización de JavaScript del cliente
│   │   └── images/.gitkeep      # conserva la carpeta de imágenes vacía
│   └── templates/
│       ├── base.html            # esqueleto HTML, bloques title y content
│       └── index.html           # página de inicio
├── tests/
│   ├── conftest.py              # fixtures app y client con TestingConfig
│   └── test_home.py             # pruebas de humo (200 y texto del título)
├── docs/
│   ├── comandos.md              # recetario de comandos
│   ├── DOCUMENTACION-TECNICA.md # este documento
│   ├── PLANTILLA-DOCUMENTACION-TECNICA.md # estándar reutilizable
│   └── examples/
│       ├── app.py               # ejercicios de consola (referencia, no ejecutable por la app)
│       └── modulo_clear.py      # utilidad de limpieza de pantalla
├── .env                         # local, vacío en la auditoría; ignorado por Git
├── .env.example                 # variables de ejemplo sin secretos reales
├── .gitignore                   # exclusiones de secretos, bytecode, entornos y caché
├── pyproject.toml               # metadatos, dependencias, extras dev, pytest y ruff
├── requirements.txt             # dependencias de ejecución (incluye pytest)
├── run.py                       # entrada para ejecución local
└── README.md                    # presentación, índices y enlaces a la documentación
```

**Carpetas presentes pero no versionables:**

| Carpeta | Motivo | Evidencia |
| --- | --- | --- |
| `.git/` | Metadatos del repositorio | Gestión de Git |
| `.venv/` | Entorno virtual local | `.gitignore:3` |
| `__pycache__/` | Bytecode de Python | `.gitignore:7` |
| `.pytest_cache/`, `.ruff_cache/` | Cachés de herramientas | `.gitignore:10-11` |

**Observación:** `docs/examples/app.py` es un archivo de ejercicios con `input()` y una llamada
final a `clear()` no definida (`docs/examples/app.py:73`). No se importa desde la aplicación.

---

## 6. Tecnologías, lenguajes, frameworks y dependencias con su función

### 6.1 Stack principal

| Componente | Versión declarada | Versión instalada | Función | Evidencia |
| --- | --- | --- | --- | --- |
| Python | `>=3.11` | `3.11.1` | Lenguaje y runtime | `pyproject.toml:10`; `python --version` |
| Flask | `>=3.0,<4.0` | No instalada | Framework web y enrutamiento | `pyproject.toml:12` |
| python-dotenv | `>=1.0,<2.0` | No instalada | Carga de variables desde `.env` | `pyproject.toml:13` |
| Jinja2 | Transitiva de Flask | No instalada | Motor de plantillas HTML | Uso en `app/templates/` |
| Werkzeug | Transitiva de Flask | No instalada | Servidor de desarrollo y utilidades WSGI | `run.py:10` |
| pytest | `>=8.0,<9.0` | No instalada | Ejecución de pruebas | `pyproject.toml:18` |
| Ruff | `>=0.6,<1.0` | No instalada | Lint y análisis estático | `pyproject.toml:19` |
| pip | No declarada | `22.3.1` | Gestión de paquetes | `pip list` |
| setuptools | `>=68` (build) | `65.5.0` | Empaquetado | `pyproject.toml:2`; `pip list` |

> Las versiones instaladas se verificaron con `.venv\Scripts\python.exe -m pip list`.
> El entorno solo contiene `pip` y `setuptools`; las dependencias del proyecto están pendientes.

### 6.2 Lenguajes y tecnologías de presentación

| Tecnología | Uso | Evidencia |
| --- | --- | --- |
| Python 3.11 | Backend, configuración, rutas y pruebas | Todo `app/`, `tests/`, `run.py` |
| HTML5 | Plantillas de la interfaz | `app/templates/base.html`, `index.html` |
| Jinja2 | Herencia y bloques de plantilla | `{% extends %}`, `{% block %}` |
| CSS3 | Estilos, variables y diseño base | `app/static/css/style.css:1-76` |
| JavaScript (ES6+) | Inicialización del cliente | `app/static/js/main.js:2-4` |
| Markdown | Documentación | `README.md`, `docs/` |
| TOML | Metadatos y configuración de herramientas | `pyproject.toml` |

### 6.3 Herramientas de desarrollo

| Herramienta | Configuración | Evidencia |
| --- | --- | --- |
| pytest | `testpaths = ["tests"]` | `pyproject.toml:22-23` |
| Ruff | `line-length = 100`, `target-version = "py311"` | `pyproject.toml:25-27` |
| setuptools | Backend de build `setuptools.build_meta` | `pyproject.toml:1-3` |

### 6.4 Observaciones de dependencias

- `requirements.txt` incluye `pytest` (`requirements.txt:3`), pero `pyproject.toml` lo ubica
  en el extra `dev` (`pyproject.toml:16-20`). Hay dos fuentes de verdad.
- Los rangos de versión son abiertos y no existe `requirements.lock` ni `poetry.lock`.
- `setuptools>=68` declarado en build no coincide con `65.5.0` instalado.

---

## 7. Bases de datos, integraciones y configuración por entorno, sin credenciales

### 7.1 Base de datos

**No aplica.** El proyecto no define motor, esquema, modelos ni migraciones. No hay
dependencias de base de datos en `pyproject.toml:11-14` ni cadenas de conexión en el código.

### 7.2 Integraciones

**No aplica.** No existen clientes HTTP, colas, servicios externos ni SDK de terceros.
La única integración es la lectura de variables de entorno mediante `python-dotenv`
(`app/config.py:4-7`).

### 7.3 Variables de entorno

| Variable | Propósito | Valor por defecto | Obligatoria | Evidencia |
| --- | --- | --- | --- | --- |
| `FLASK_APP` | Indica el módulo de arranque a la CLI de Flask | No definido | No | `.env.example:2` |
| `FLASK_ENV` | Selecciona el entorno | `development` | No | `.env.example:3`; `run.py:5` |
| `FLASK_DEBUG` | Activa el modo depuración | `false` | No | `app/config.py:14` |
| `SECRET_KEY` | Firma de sesiones y mensajes de Flask | `change-me-in-production` | Sí en producción | `app/config.py:13` |

> `SECRET_KEY` no se documenta con valor real. El archivo `.env` local está vacío y está
> excluido de Git (`.gitignore:2`). `.env.example` contiene únicamente valores ficticios.

### 7.4 Configuración por entorno

| Clase | `DEBUG` | `TESTING` | `SECRET_KEY` | Uso |
| --- | --- | --- | --- | --- |
| `Config` | Según `FLASK_DEBUG` | `False` | Variable de entorno o valor por defecto | Base |
| `DevelopmentConfig` | `True` | `False` | Heredada | Desarrollo |
| `TestingConfig` | Heredada | `True` | `test-secret-key` | Pruebas (`tests/conftest.py:9`) |
| `ProductionConfig` | `False` | `False` | Heredada | Producción |

Evidencia: `app/config.py:10-35`; mapa `config_by_name` en `app/config.py:31-35`.

**Hallazgo:** `run.py:5` lee `FLASK_ENV` en la variable `config_name`, pero no la utiliza;
`create_app()` se invoca sin argumento (`run.py:6`) y siempre aplica `Config`. En la práctica,
el modo de ejecución depende de `FLASK_DEBUG` y no de `FLASK_ENV`.

---

## 8. Instalación, ejecución, pruebas y despliegue

### 8.1 Requisitos previos

| Requisito | Versión | Evidencia |
| --- | --- | --- |
| Python | `3.11+` | `pyproject.toml:10` |
| pip | Incluido con Python | `.venv` |
| Sistema operativo | Windows (comandos del README) | `README.md` §Inicio rápido |

### 8.2 Instalación

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Alternativa para desarrollo con herramientas:

```powershell
pip install -e ".[dev]"
```

Evidencia: `README.md` §Inicio rápido, `docs/comandos.md:3-16`.

### 8.3 Ejecución

```powershell
python run.py
```

URL esperada: `http://127.0.0.1:5000/` (`README.md` §Inicio rápido).
El arranque usa `app.run(debug=app.config.get("DEBUG", False))` (`run.py:9-10`).

### 8.4 Pruebas

```powershell
pytest
```

Pruebas definidas:

| Prueba | Aserción | Evidencia |
| --- | --- | --- |
| `test_home_page_returns_200` | `GET /` responde `200` | `tests/test_home.py:1-3` |
| `test_home_page_contains_title` | La respuesta contiene `Plantilla lista para iniciar tu WebApp` | `tests/test_home.py:6-8` |

**Estado actual:** no ejecutables. La salida fue
`No module named pytest` porque el entorno virtual no tiene las dependencias instaladas.

### 8.5 Lint y formato

```powershell
ruff check .
```

Configurado en `pyproject.toml:25-27` y documentado en `docs/comandos.md:31-34`.

### 8.6 Despliegue

**No definido.** No hay `Dockerfile`, pipeline de CI/CD, servidor WSGI de producción ni
variables de despliegue. Para producción se recomienda:

1. Servidor WSGI (por ejemplo `waitress` en Windows o `gunicorn` en Linux).
2. `FLASK_DEBUG=false` y `SECRET_KEY` generada y almacenada fuera del repositorio.
3. Proxy inverso con HTTPS.
4. Pipeline que ejecute pruebas y `ruff` antes de publicar.

### 8.7 Verificación del entorno

| Comprobación | Comando | Resultado |
| --- | --- | --- |
| Versión de Python | `.venv\Scripts\python.exe --version` | `Python 3.11.1` |
| Paquetes instalados | `.venv\Scripts\python.exe -m pip list` | Solo `pip 22.3.1` y `setuptools 65.5.0` |
| Pruebas | `.venv\Scripts\python.exe -m pytest -q` | Error: `No module named pytest` |
| Estado de Git | `git status` | Rama `main` sin commits |
| Contenido de `.env` | Lectura local | Archivo vacío; secreto no expuesto |

---

## 9. API/endpoints y comportamiento funcional relevante

### 9.1 Endpoints

| Método | Ruta | Controlador | Respuesta | Código | Evidencia |
| --- | --- | --- | --- | --- | --- |
| `GET` | `/` | `home.index` | HTML (`index.html`) | `200` | `app/routes/home.py:6-9` |
| Cualquiera | Ruta inexistente | Flask por defecto | HTML de error | `404` | Comportamiento estándar de Flask |

### 9.2 Contrato de `GET /`

- **Entrada:** sin parámetros, cuerpo ni cabeceras especiales.
- **Procesamiento:** renderiza `index.html`, que hereda de `base.html`.
- **Salida:** documento HTML con título `Inicio · Plantilla WebApp`
  (`app/templates/index.html:3`) y encabezado
  `Plantilla lista para iniciar tu WebApp` (`app/templates/index.html:8`).
- **Recursos asociados:** `css/style.css` y `js/main.js` servidos por el endpoint estático
  de Flask (`app/templates/base.html:7,26`).
- **Efectos secundarios:** ninguno. No escribe en disco ni en base de datos.

### 9.3 Autenticación y autorización

**No aplica.** No hay autenticación, sesiones, roles ni protección CSRF. El endpoint es público.

### 9.4 Reglas de negocio y validaciones

**No aplica.** No hay formularios, parámetros ni validaciones. La plantilla es estática.

### 9.5 Ausencia de API

No existe API JSON ni versión `/api`. Cualquier consumo programático debería implementarse
como un nuevo *blueprint*.

---

## 10. Operación, seguridad, privacidad, respaldo y recuperación

### 10.1 Operación

| Aspecto | Estado | Evidencia |
| --- | --- | --- |
| Proceso | Servidor de desarrollo de Flask | `run.py:10` |
| Puerto | `5000` por defecto de Flask | `README.md` §Inicio rápido |
| Logs | Consola estándar de Flask | Sin configuración de logging |
| Monitoreo | No definido | Sin métricas ni *health checks* |
| Estado | Sin estado persistente | No hay base de datos ni archivos de datos |
| Dependencias de ejecución | `.env` y paquetes de Python | `app/config.py:7` |

### 10.2 Seguridad

| Riesgo | Impacto | Evidencia | Recomendación |
| --- | --- | --- | --- |
| `SECRET_KEY` con valor por defecto | Sesiones y firmas predecibles | `app/config.py:13` | Exigir la variable y fallar si falta en producción |
| `FLASK_DEBUG=true` en el ejemplo | Exposición de trazas si se copia a producción | `.env.example:4` | Usar `false` por defecto y documentar el cambio |
| Sin HTTPS | Interceptación de tráfico | Sin proxy ni TLS | Terminar TLS en proxy inverso |
| Sin cabeceras de seguridad | XSS, *clickjacking*, MIME *sniffing* | No hay *middlewares* | Añadir CSP, `X-Frame-Options`, `X-Content-Type-Options` |
| Sin autenticación | Acceso público total | No hay módulos de *login* | Añadir autenticación si el contenido lo requiere |
| Dependencias sin *lockfile* | Builds no reproducibles | `requirements.txt`, `pyproject.toml` | Fijar versiones y generar *lockfile* |
| Sin CI | Regresiones no detectadas | No existe `.github/` | Pipeline con `pytest` y `ruff` |
| `setuptools` desactualizado | Builds inconsistentes | `65.5.0` instalado vs `>=68` | Actualizar `pip` y `setuptools` |

### 10.3 Privacidad

- **Datos personales:** no se recopilan. No hay formularios ni almacenamiento.
- **Cookies y sesiones:** no se utilizan; `SECRET_KEY` existe pero no hay sesiones activas.
- **Analítica y terceros:** no hay scripts de analítica ni llamadas externas.
- **Registros:** Flask puede registrar la IP del cliente en consola en modo desarrollo.

### 10.4 Respaldo

**No aplica respaldo de datos** porque el sistema no persiste información. El único activo a
resguardar es el código fuente:

- Versionar el repositorio en un remoto (actualmente no hay `remote` configurado ni commits).
- Respaldar `.env` por separado y fuera del repositorio, ya que está ignorado por Git.

### 10.5 Recuperación

| Escenario | Procedimiento | Verificación |
| --- | --- | --- |
| Entorno perdido | Recrear `.venv`, instalar dependencias y copiar `.env` | `pytest` en verde |
| Dependencias corruptas | Borrar `.venv` y reinstalar | `python run.py` responde en `5000` |
| Configuración perdida | Restaurar `.env` desde el respaldo seguro | `GET /` responde `200` |
| Código perdido | Restaurar desde el remoto (pendiente de configurar) | `git status` limpio |

**RTO/RPO:** al no existir datos persistente, el RTO depende solo del tiempo de reinstalación
y el RPO de datos es cero. No se definen valores formales por ausencia de producción.

### 10.6 Prioridad de recomendaciones

1. Instalar dependencias y ejecutar la suite de pruebas.
2. Eliminar el `SECRET_KEY` por defecto y validar su presencia en producción.
3. Corregir `run.py` para aplicar `config_by_name` según `FLASK_ENV`.
4. Añadir servidor WSGI, HTTPS y cabeceras de seguridad.
5. Crear *lockfile* y pipeline de CI.
6. Inicializar el repositorio con un primer commit y un remoto.

---

## 11. Soporte técnico y procedimiento de reporte

### 11.1 Contacto

| Rol | Responsable | Canal |
| --- | --- | --- |
| Mantenedor técnico | `ceqm2007-sys` | `ceqm.2007@gmail.com` |
| Repositorio | Local (sin remoto configurado) | Pendiente de publicar |

### 11.2 Procedimiento de reporte

1. **Verificar** que el problema ocurre en la versión actual (`pyproject.toml:7`).
2. **Reproducir** con el entorno virtual activo y dependencias instaladas.
3. **Recolectar** la información obligatoria de la tabla 11.3.
4. **Registrar** el reporte con la plantilla de la sección 11.5.
5. **Clasificar** la severidad según la tabla 11.4.
6. **Adjuntar** evidencia: capturas, trazas y salida de comandos.
7. **Confirmar** la recepción y hacer seguimiento hasta el cierre.

### 11.3 Información obligatoria

| Dato | Cómo obtenerlo |
| --- | --- |
| Versión del software | `pyproject.toml:7` |
| Versión de Python | `python --version` |
| Dependencias instaladas | `pip list` |
| Sistema operativo | Propiedades del sistema |
| Pasos para reproducir | Descripción secuencial |
| Resultado esperado vs. obtenido | Descripción y capturas |
| Traza de error | Copia de la consola |
| Estado de Git | `git status` y `git log` |

### 11.4 Severidades

| Severidad | Descripción | Tiempo objetivo de respuesta |
| --- | --- | --- |
| Crítica | La aplicación no arranca o hay exposición de datos | 24 horas |
| Alta | Una función principal falla sin alternativa | 48 horas |
| Media | Error con solución temporal disponible | 5 días hábiles |
| Baja | Mejora, documentación o detalle visual | 10 días hábiles |

> Los tiempos son objetivos de referencia; no existe un Acuerdo de Nivel de Servicio formal.

### 11.5 Plantilla de reporte

```text
Título: <resumen corto del problema>
Versión del software:
Versión de Python:
Sistema operativo:
Entorno: <desarrollo | pruebas | producción>
Severidad: <crítica | alta | media | baja>

Pasos para reproducir:
1.
2.
3.

Resultado esperado:

Resultado obtenido:

Evidencia (trazas, capturas, salida de comandos):

¿Ocurre de forma intermitente?
¿Se modificó configuración o dependencias recientemente?
```

---

## 12. Versión, fecha de actualización e historial de cambios

### 12.1 Versiones

| Elemento | Versión | Fecha |
| --- | --- | --- |
| Software | `0.1.0` (`pyproject.toml:7`) | `2026-12-01` |
| Documento | `1.1.0` | `2026-12-01` |

### 12.2 Historial de cambios

| Fecha | Versión | Autor | Descripción |
| --- | --- | --- | --- |
| 2026-12-01 | 1.0.0 | `ceqm2007-sys` | Emisión inicial de la documentación técnica aplicada al proyecto, con las 12 secciones, diagramas Mermaid y evidencias de código y entorno. |
| 2026-12-01 | 1.1.0 | `ceqm2007-sys` | Se añaden al `README.md` los índices de las 12 secciones, el índice del estándar y el estado verificado del entorno; se sincroniza el árbol del repositorio. |

### 12.3 Política de actualización

- Revisar este documento ante cualquier cambio en dependencias, configuración, rutas o despliegue.
- Actualizar como mínimo las secciones 6, 7, 8, 9 y 12.
- Incrementar la versión según SemVer: mayor por reestructuración, menor por nueva funcionalidad,
  parche por correcciones.
- Registrar siempre la fecha en formato `AAAA-MM-DD`.

---

## Anexo A. Evidencias de verificación

Comandos ejecutados durante la auditoría y su resultado:

| Comando | Resultado |
| --- | --- |
| `Get-ChildItem -Recurse -File` (excluyendo `.git`, `.venv`, `__pycache__`) | Inventario de 23 archivos versionables |
| `.venv\Scripts\python.exe --version` | `Python 3.11.1` |
| `.venv\Scripts\python.exe -m pip list --format=freeze` | `pip==22.3.1`, `setuptools==65.5.0` |
| `.venv\Scripts\python.exe -m pytest -q` | `No module named pytest` |
| `git status --porcelain=v1 -b` | `## No commits yet on main` |
| `git log --oneline` | Sin commits |
| `git remote -v` | Sin remotos |
| `git config user.name` / `user.email` | `ceqm2007-sys` / `ceqm.2007@gmail.com` |
| Lectura de `.env` | Archivo vacío; sin exposición de secretos |

**Limitaciones de la auditoría:** no se ejecutó la aplicación ni las pruebas porque las
dependencias no están instaladas; las conclusiones de ejecución se basan en el código y en la
documentación del repositorio.
