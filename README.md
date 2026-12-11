# Plantilla WebApp — Documentación técnica

Documento aplicado según el estándar reutilizable
[`STD-DOC-TEC-001`](docs/PLANTILLA-DOCUMENTACION-TECNICA.md). Cada dato técnico de este
documento se respalda con evidencia de código (`archivo:línea`) o de entorno (comando
ejecutado). Donde no existe evidencia se indica **No definido** o **No aplica**.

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
- [Modelo estándar para futuros proyectos](#13-modelo-estándar-para-futuros-proyectos)
- [Cierre y entrega final](#14-cierre-y-entrega-final)
- [Anexo A. Evidencias de verificación](#anexo-a-evidencias-de-verificación)
- [Anexo B. Documentos relacionados](#anexo-b-documentos-relacionados)

---

## 1. Identificación del documento y datos del proyecto

| Campo | Valor | Evidencia |
| --- | --- | --- |
| Título del documento | Documentación técnica — Plantilla WebApp | Este archivo |
| Código del documento | `DOC-TEC-PLANTILLA-WEBAPP-001` | Convención `docs/PLANTILLA-DOCUMENTACION-TECNICA.md:355` |
| Nombre del proyecto | `plantilla-webapp` | `pyproject.toml:6` |
| Versión del software | `0.1.0` | `pyproject.toml:7` |
| Versión del documento | `1.2.0` | Este archivo |
| Fecha de emisión | `2026-12-01` | Este archivo |
| Última actualización | `2026-12-10` | Este archivo |
| Estado del documento | Borrador | Pruebas no ejecutadas y repositorio sin commits (ver §8 y Anexo A) |
| Responsable técnico | `ceqm2007-sys` (declarado en el estándar); contacto directo **No definido** | `docs/PLANTILLA-DOCUMENTACION-TECNICA.md:371` |
| Canal de contacto | **No definido** (el repositorio no tiene remoto configurado) | `git remote -v` sin salida |
| Rama actual | `main` | `git branch --show-current` |
| Último commit | **No existe**: la rama `main` no tiene commits | `git log` → `does not have any commits yet` |
| Repositorio remoto | **No definido** | `git remote -v` sin salida |
| Audiencia | Desarrolladores que inician un proyecto web desde esta plantilla; responsables de mantenimiento | Alcance del repositorio |
| Alcance de la revisión | Código de `app/`, `tests/`, `run.py`, configuración, dependencias y documentación | Inventario del Anexo A |

> Todas las rutas son relativas a la raíz del repositorio. El entorno virtual `.venv/` y
> `.env` existen localmente pero están excluidos de Git (`.gitignore:2-4`).

---

## 2. Resumen ejecutivo

**Plantilla WebApp** es una base mínima de aplicación web con Flask que incluye fábrica de
aplicación (`create_app`), configuración por entorno, un blueprint de inicio, plantillas
Jinja2 con herencia, archivos estáticos y pruebas de humo. Sirve como punto de partida para
nuevos proyectos web en Python y su público son desarrolladores que necesitan una estructura
ordenada y convenciones claras.

**Estado verificado:** el código fuente está completo y es coherente, pero el entorno local
**aún no es ejecutable**: el entorno virtual `.venv/` solo contiene `pip 22.3.1` y
`setuptools 65.5.0`; `Flask`, `python-dotenv`, `pytest` y `ruff` no están instalados
(Anexo A). Por lo tanto las pruebas **no se ejecutaron** en esta revisión. Además, el
repositorio no tiene commits ni remoto configurado.

**Riesgos principales:** `SECRET_KEY` tiene un valor por defecto inseguro
(`app/config.py:13`); `FLASK_ENV` se lee pero no se usa para seleccionar la configuración
(`run.py:5-6`); no existen artefactos de despliegue ni CI/CD; no hay lockfile de
dependencias.

**Conclusión:** plantilla apta como base de código, en estado **Borrador** hasta instalar
dependencias, ejecutar `pytest` y registrar el primer commit.

---

## 3. Función principal, alcance y exclusiones

**Función principal:** entregar una estructura Flask mínima, configurable por entorno y
verificable con pruebas, para iniciar aplicaciones web.

### 3.1 Incluye

| Capacidad | Evidencia |
| --- | --- |
| Fábrica de aplicación con registro de blueprints | `app/__init__.py:7-14` |
| Configuración por clases y variables de entorno | `app/config.py:10-35` |
| Carga automática de `.env` con `python-dotenv` | `app/config.py:4-7` |
| Blueprint de inicio (`home`) y ruta `GET /` | `app/routes/home.py:3-9`, `app/routes/__init__.py:1-3` |
| Plantilla base con bloques Jinja2 y herencia | `app/templates/base.html:1-28`, `app/templates/index.html:1-14` |
| Hoja de estilos y punto de entrada JavaScript | `app/static/css/style.css:1-76`, `app/static/js/main.js:1-4` |
| Pruebas de humo de la página principal | `tests/test_home.py:1-8` |
| Fixtures de aplicación y cliente de pruebas | `tests/conftest.py:7-15` |
| Estándar de documentación y recetario de comandos | `docs/PLANTILLA-DOCUMENTACION-TECNICA.md`, `docs/comandos.md` |

### 3.2 Excluye explícitamente

| Exclusión | Evidencia |
| --- | --- |
| Base de datos, ORM o migraciones | No existen modelos, `SQLAlchemy`, `alembic` ni carpeta de migraciones |
| Autenticación y autorización | No hay login, sesiones de usuario, roles ni middleware de auth |
| API JSON / endpoints REST | Solo existe la vista HTML `GET /` (`app/routes/home.py:6-9`) |
| Formularios, CSRF o validación de entrada | No hay formularios ni extensiones asociadas |
| Contenedores y CI/CD | No existe `Dockerfile`, `docker-compose.yml` ni `.github/workflows/` |
| Tareas asíncronas, colas o caché | No hay workers, brokers ni clientes de caché |
| Internacionalización | Plantillas y textos fijos en español, sin catálogos de traducción |
| Observabilidad (logs estructurados, métricas, trazas) | Solo logging por defecto de Flask |
| Lockfile de dependencias | No existe `requirements.lock`, `poetry.lock` ni `uv.lock` |

### 3.3 Límites y supuestos conocidos

- La configuración efectiva es `Config` por defecto: `run.py:5` calcula `config_name` pero
  `run.py:6` llama `create_app()` sin argumento, por lo que `config_by_name`
  (`app/config.py:31-35`) **no se utiliza**.
- `DEBUG` depende de `FLASK_DEBUG` (`app/config.py:14`) y `DevelopmentConfig` lo fuerza a
  `True` (`app/config.py:18-19`), pero esa clase no se selecciona desde `run.py`.
- `docs/examples/app.py` y `docs/examples/modulo_clear.py` son ejercicios de consola
  conservados como referencia; **no forman parte** de la aplicación web ni se importan desde
  `app/`.

---

## 4. Arquitectura con diagrama Mermaid y flujo principal

### 4.1 Diagrama de componentes

```mermaid
flowchart LR
    U["Usuario / Navegador"] -->|"HTTP GET /"| RUN["run.py<br/>punto de entrada"]
    RUN -->|"create_app()"| FACT["app/__init__.py<br/>fábrica de aplicación"]
    FACT -->|"from_object"| CFG["app/config.py<br/>Config"]
    CFG -->|"load_dotenv"| ENV[".env<br/>(no versionado)"]
    FACT -->|"register_blueprint"| BP["app/routes/home.py<br/>home_bp"]
    BP -->|"render_template"| TPL["base.html + index.html"]
    TPL -->|"url_for static"| STAT["app/static/<br/>css / js / images"]
    BP -->|"200 text/html"| U
```

### 4.2 Diagrama de secuencia del flujo principal

```mermaid
sequenceDiagram
    autonumber
    participant U as Usuario
    participant R as run.py
    participant F as create_app()
    participant C as Config
    participant B as home_bp
    participant T as Jinja2

    U->>R: GET /
    R->>F: create_app()
    F->>C: config.from_object(Config)
    C-->>F: SECRET_KEY, DEBUG, TESTING
    F->>B: register_blueprint(home_bp)
    R->>B: despacha GET / (Flask)
    B->>T: render_template("index.html")
    T-->>B: HTML con base.html + index.html
    B-->>U: 200 text/html
    U->>B: GET /static/css/style.css
    B-->>U: 200 text/css (ruta static por defecto)
```

### 4.3 Pasos del flujo

| # | Entrada | Componente | Salida |
| --- | --- | --- | --- |
| 1 | Proceso iniciado con `python run.py` | `run.py:5-6` | Instancia Flask creada |
| 2 | `config_class=Config` | `app/__init__.py:7-10` | Configuración cargada |
| 3 | `.env` en la raíz (si existe) | `app/config.py:6-7` | Variables de entorno aplicadas |
| 4 | `home_bp` | `app/__init__.py:12` | Blueprint registrado |
| 5 | `GET /` | `app/routes/home.py:6-9` | Plantilla `index.html` renderizada |
| 6 | Herencia `base.html` | `app/templates/index.html:1` | HTML final con CSS/JS enlazados |
| 7 | Respuesta | Flask | `200 OK`, `text/html` |

### 4.4 Decisiones de diseño

| Decisión | Implementación | Motivo / efecto |
| --- | --- | --- |
| Patrón *application factory* | `create_app()` en `app/__init__.py:7` | Permite instanciar la app con distinta configuración (por ejemplo, pruebas) |
| Blueprints | `home_bp` en `app/routes/home.py:3` | Organiza rutas por dominio y facilita escalar |
| Configuración por clases | `Config`, `DevelopmentConfig`, `TestingConfig`, `ProductionConfig` (`app/config.py:10-28`) | Separa entornos; las pruebas usan `TestingConfig` (`tests/conftest.py:9`) |
| Carga temprana de `.env` | `load_dotenv()` al importar `config.py` (`app/config.py:7`) | Las variables están disponibles antes de instanciar la app |
| Herencia de plantillas | `{% extends "base.html" %}` (`app/templates/index.html:1`) | Evita duplicar cabecera, pie y enlaces a estáticos |
| Estáticos servidos por Flask | `url_for('static', ...)` (`base.html:7`, `base.html:26`) | Ruta `/static/<path>` provista por Flask por defecto |

---

## 5. Estructura real del repositorio

Árbol obtenido del listado real, excluyendo `.git/`, `.venv/` y `__pycache__/`.

```text
Plantilla-webapp/
├── app/                          # Código fuente de la aplicación
│   ├── __init__.py               # create_app(): fábrica y registro de blueprints
│   ├── config.py                 # Configuración por entorno + carga de .env
│   ├── routes/
│   │   ├── __init__.py           # Exporta home_bp
│   │   └── home.py               # Blueprint y ruta GET /
│   ├── templates/
│   │   ├── base.html             # Layout base con bloques Jinja2
│   │   └── index.html            # Página de inicio
│   └── static/
│       ├── css/style.css         # Estilos base
│       ├── js/main.js            # Punto de entrada JavaScript
│       └── images/.gitkeep       # Conserva la carpeta de imágenes vacía
├── tests/                        # Pruebas automatizadas
│   ├── conftest.py               # Fixtures app y client
│   └── test_home.py              # Pruebas de humo de GET /
├── docs/                         # Documentación
│   ├── PLANTILLA-DOCUMENTACION-TECNICA.md  # Estándar reutilizable
│   ├── comandos.md               # Recetario de comandos
│   └── examples/                 # Ejercicios de consola (no son la app)
│       ├── app.py
│       └── modulo_clear.py
├── .env                          # Local, vacío; NO versionado
├── .env.example                  # Plantilla de variables sin secretos
├── .gitignore                    # Exclusiones de secretos, cachés y build
├── pyproject.toml                # Metadatos, dependencias y herramientas
├── requirements.txt              # Dependencias de ejecución + pytest
├── run.py                        # Entrada local
└── README.md                     # Este documento
```

### 5.1 Clasificación de archivos

| Tipo | Rutas | Versionado |
| --- | --- | --- |
| Código fuente | `app/`, `run.py` | Sí |
| Pruebas | `tests/` | Sí |
| Documentación | `docs/`, `README.md` | Sí |
| Configuración | `.env.example`, `pyproject.toml`, `requirements.txt`, `.gitignore` | Sí |
| Artefactos/entorno | `.venv/`, `__pycache__/`, `.env`, `.pytest_cache/` | No (`.gitignore:2-12`) |

### 5.2 Carpetas ignoradas por Git

| Patrón | Motivo | Evidencia |
| --- | --- | --- |
| `.env`, `.venv/`, `venv/` | Evitar secretos y entornos locales | `.gitignore:2-4` |
| `__pycache__/`, `*.py[cod]` | Bytecode generado | `.gitignore:7-9` |
| `.pytest_cache/`, `.ruff_cache/`, `.mypy_cache/` | Cachés de herramientas | `.gitignore:10-12` |
| `.coverage`, `htmlcov/`, `dist/`, `build/`, `*.egg-info/` | Cobertura y artefactos de build | `.gitignore:14-19` |
| `.vscode/`, `.idea/`, `.DS_Store`, `Thumbs.db` | Configuración de IDE y sistema operativo | `.gitignore:21-25` |

---

## 6. Tecnologías, lenguajes, frameworks y dependencias con su función

### 6.1 Stack principal

| Componente | Versión declarada | Versión instalada | Función | Evidencia |
| --- | --- | --- | --- | --- |
| Python | `>=3.11` | `3.11.1` | Lenguaje de ejecución | `pyproject.toml:10`; `python --version` |
| Flask | `>=3.0,<4.0` | **No instalada** en `.venv/` | Framework web: enrutamiento, plantillas, estáticos | `pyproject.toml:12`, `requirements.txt:1`; Anexo A |
| python-dotenv | `>=1.0,<2.0` | **No instalada** en `.venv/` | Carga de `.env` | `pyproject.toml:13`, `requirements.txt:2` |
| Jinja2 | Transitiva de Flask (no fijada) | `3.1.2` (global) | Motor de plantillas | `app/templates/*`; `pip list` global |
| Click | Transitiva de Flask (no fijada) | `8.1.8` (global) | CLI de Flask | `pip list` global |
| MarkupSafe | Transitiva de Jinja2 (no fijada) | `2.1.2` (global) | Escape seguro en plantillas | `pip list` global |
| HTML5 | No aplica versión | No aplica | Estructura de las vistas | `app/templates/base.html:1-28` |
| CSS3 | No aplica versión | No aplica | Estilos visuales | `app/static/css/style.css:1-76` |
| JavaScript (ES6+) | No aplica versión | No aplica | Comportamiento de cliente | `app/static/js/main.js:1-4` |

### 6.2 Herramientas de desarrollo

| Herramienta | Versión declarada | Instalada | Función | Evidencia |
| --- | --- | --- | --- | --- |
| pytest | `>=8.0,<9.0` | **No instalada** | Ejecución de pruebas | `pyproject.toml:18`, `requirements.txt:3` |
| ruff | `>=0.6,<1.0` | **No instalada** | Lint y formato | `pyproject.toml:19`, `pyproject.toml:25-27` |
| pip | No declarada | `22.3.1` | Instalación de paquetes | `pip list` en `.venv/` |
| setuptools | `>=68` (build) | `65.5.0` | Build del paquete | `pyproject.toml:2`; `pip list` |

### 6.3 Diferencias entre archivos de dependencias

| Archivo | Contenido | Observación |
| --- | --- | --- |
| `pyproject.toml` | `Flask`, `python-dotenv`; extras `dev`: `pytest`, `ruff` | Fuente canónica de metadatos y herramientas |
| `requirements.txt` | `Flask`, `python-dotenv`, `pytest` | Incluye `pytest` como dependencia de ejecución y **omite `ruff`** |

### 6.4 Riesgos de versionado

- Todos los rangos son abiertos dentro de la misma mayor (`>=X,<Y`), sin lockfile: dos
  instalaciones en fechas distintas pueden resolver versiones diferentes.
- `setuptools` instalado (`65.5.0`) es **inferior** al mínimo de build declarado
  (`>=68`, `pyproject.toml:2`), lo que puede impedir `pip install -e .` en este entorno.
- Las versiones instaladas de Flask y dotenv no se pudieron verificar porque no están
  instaladas en el entorno virtual.

---

## 7. Bases de datos, integraciones y configuración por entorno, sin credenciales

### 7.1 Bases de datos

**No aplica.** El proyecto no define motor de base de datos, modelos, esquema ni migraciones.
No hay dependencias de persistencia en `pyproject.toml:11-14` ni cadenas de conexión en
`app/config.py`.

### 7.2 Integraciones

| Integración | Propósito | Estado | Evidencia |
| --- | --- | --- | --- |
| Archivo `.env` local | Inyectar variables de entorno | Implementada | `app/config.py:6-7` |
| Servicios externos (APIs, colas, almacenamiento) | — | **No aplica** | No hay clientes ni URLs en el código |

### 7.3 Variables de entorno

| Variable | Propósito | Valor por defecto | Obligatoria | Entorno | Evidencia |
| --- | --- | --- | --- | --- | --- |
| `FLASK_APP` | Indica el módulo de arranque a la CLI de Flask | No definido en código | Solo para CLI | Local | `.env.example:2` |
| `FLASK_ENV` | Pretende seleccionar el entorno | `development` (en `run.py`) | No | Local | `run.py:5`; **no se usa para elegir configuración** |
| `FLASK_DEBUG` | Activa el modo depuración | `false` | No | Local | `app/config.py:14`, `.env.example:4` |
| `SECRET_KEY` | Firma de sesiones y mensajes de Flask | `change-me-in-production` | Sí en producción | Todos | `app/config.py:13`, `.env.example:5` |

> `.env.example:5` usa el valor ficticio `replace-with-a-secure-random-secret`. No se
> documentan ni copian secretos reales.

### 7.4 Configuración por entorno

| Clase | `DEBUG` | `TESTING` | `SECRET_KEY` | Evidencia |
| --- | --- | --- | --- | --- |
| `Config` (base) | Según `FLASK_DEBUG` | `False` | Desde `SECRET_KEY` o valor por defecto | `app/config.py:10-15` |
| `DevelopmentConfig` | `True` | Hereda `False` | Hereda | `app/config.py:18-19` |
| `TestingConfig` | Hereda | `True` | `test-secret-key` | `app/config.py:22-24` |
| `ProductionConfig` | `False` | Hereda `False` | Hereda | `app/config.py:27-28` |

**Brecha detectada:** `run.py:5-6` calcula `config_name` pero invoca `create_app()` sin
argumento; por tanto, en ejecución local siempre se usa `Config` y no la clase del entorno.

### 7.5 Secretos

- `.env` está ignorado por Git (`.gitignore:2`).
- En el entorno revisado `.env` existe pero está **vacío** (0 bytes), por lo que se aplican
  los valores por defecto del código.
- No hay credenciales, tokens ni cadenas de conexión versionadas.

---

## 8. Instalación, ejecución, pruebas y despliegue

### 8.1 Requisitos previos

| Requisito | Versión | Evidencia |
| --- | --- | --- |
| Python | `>=3.11` (entorno revisado: `3.11.1`) | `pyproject.toml:10`; `python --version` |
| pip | Incluido con Python | `.venv/Scripts/pip.exe` |
| Navegador | Cualquiera actual | Interfaz HTML |

### 8.2 Instalación (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
# Alternativa de desarrollo (incluye ruff):
pip install -e ".[dev]"
Copy-Item .env.example .env
```

### 8.3 Ejecución local

```powershell
python run.py
```

- URL esperada: `http://127.0.0.1:5000/` (host y puerto por defecto de Flask; `run.py:10`).
- El modo depuración depende de `DEBUG`, que a su vez depende de `FLASK_DEBUG`
  (`app/config.py:14`).

### 8.4 Pruebas

```powershell
pytest
```

Resultado esperado: **2 pruebas aprobadas** (`tests/test_home.py:1-8`).

### 8.5 Lint y formato

```powershell
ruff check .
ruff format --check .
```

Configuración: línea máxima `100`, objetivo `py311` (`pyproject.toml:25-27`).

### 8.6 Despliegue

**No definido.** No existen `Dockerfile`, `docker-compose.yml`, configuración de servidor de
aplicaciones (Gunicorn/uWSGI/Waitress), manifiestos de infraestructura ni pipelines de CI/CD.
Brecha registrada en §10 con recomendación.

### 8.7 Verificación ejecutada en esta revisión

| Comando | Resultado | Estado |
| --- | --- | --- |
| `python --version` | `Python 3.11.1` | Ejecutado |
| `.\.venv\Scripts\python.exe --version` | `Python 3.11.1` | Ejecutado |
| `.\.venv\Scripts\python.exe -m pip list` | Solo `pip 22.3.1` y `setuptools 65.5.0` | Ejecutado |
| `.\.venv\Scripts\python.exe -m pytest -q` | `No module named pytest` | Ejecutado, **pruebas no ejecutadas** |
| `git log` | La rama `main` no tiene commits | Ejecutado |

---

## 9. API/endpoints y comportamiento funcional relevante

### 9.1 Endpoints

| Método | Ruta | Controlador | Respuesta | Código HTTP | Evidencia |
| --- | --- | --- | --- | --- | --- |
| `GET` | `/` | `home.index` | HTML renderizado de `index.html` | `200` | `app/routes/home.py:6-9`, `tests/test_home.py:1-3` |
| `GET` (HEAD) | `/static/<path:filename>` | Ruta estática de Flask | Archivo CSS/JS/imagen | `200` / `404` | `app/templates/base.html:7,26` |
| Cualquiera | Ruta inexistente | Manejador por defecto de Flask | Página de error HTML | `404` | Comportamiento por defecto de Flask |
| Método no permitido | `/` con `POST`, etc. | Manejador por defecto de Flask | Página de error HTML | `405` | Ruta declarada con `@home_bp.get` (`home.py:6`) |

### 9.2 Contrato de `GET /`

- **Parámetros:** ninguno.
- **Cuerpo de solicitud:** no aplica.
- **Respuesta:** `text/html; charset=utf-8`.
- **Contenido verificable:** incluye el texto `Plantilla lista para iniciar tu WebApp`
  (`app/templates/index.html:8`, `tests/test_home.py:8`).
- **Autenticación/autorización:** no aplica; la ruta es pública.
- **Efectos secundarios:** ninguno; no escribe datos ni modifica estado.

### 9.3 Comportamiento relevante

- No existe API JSON: todas las respuestas son HTML.
- No hay validación de entrada porque no hay parámetros ni formularios.
- No hay manejo de errores personalizado; se usan las páginas por defecto de Flask.
- Los archivos estáticos se sirven con cacheo por defecto del navegador; no se define
  `SEND_FILE_MAX_AGE_DEFAULT` ni cabeceras de caché propias.

---

## 10. Operación, seguridad, privacidad, respaldo y recuperación

### 10.1 Operación

| Aspecto | Estado | Evidencia |
| --- | --- | --- |
| Proceso | `python run.py` (servidor de desarrollo de Flask) | `run.py:9-10` |
| Host/puerto | `127.0.0.1:5000` por defecto | `run.py:10` (sin argumentos) |
| Logs | Salida estándar/error por defecto de Flask | No hay configuración de logging |
| Monitoreo y alertas | **No definido** | No hay integraciones |
| Health check | **No definido** | No existe endpoint de salud |
| Dependencias de ejecución | Python 3.11+, Flask, python-dotenv | `pyproject.toml:10-14` |

### 10.2 Seguridad — riesgos y recomendaciones

| # | Riesgo | Impacto | Severidad | Recomendación |
| --- | --- | --- | --- | --- |
| 1 | `SECRET_KEY` con valor por defecto `change-me-in-production` | Falsificación de sesiones/firmas si se despliega sin configurar | Alta | Abortar el arranque en producción si `SECRET_KEY` no está definida (`app/config.py:13`) |
| 2 | `FLASK_ENV` no selecciona la configuración | Se puede ejecutar con `Config` en lugar de `ProductionConfig` | Media | Usar `create_app(config_by_name[config_name])` en `run.py:6` |
| 3 | `DEBUG` activable por variable de entorno | Exposición del depurador interactivo | Media | Forzar `DEBUG=False` en producción y validar en arranque |
| 4 | Servidor de desarrollo en producción | Bajo rendimiento y poca robustez | Media | Usar Gunicorn/Waitress detrás de proxy y HTTPS |
| 5 | Sin cabeceras de seguridad (CSP, HSTS, X-Frame-Options) | Mayor superficie de ataque en navegador | Media | Añadir `flask-talisman` o middleware de cabeceras |
| 6 | Sin lockfile ni auditoría de dependencias | Reproducibilidad y vulnerabilidades no controladas | Media | Fijar versiones y ejecutar `pip-audit` en CI |
| 7 | Sin autenticación ni limitación de tasa | Aplicable solo si se añaden rutas sensibles | Baja (para la plantilla) | Incorporar auth y rate limiting al extender la app |
| 8 | Sin CI/CD ni pruebas ejecutadas | Regresiones no detectadas | Media | Pipeline que instale dependencias y ejecute `pytest` y `ruff` |

### 10.3 Privacidad

- **Datos personales tratados:** ninguno. No hay formularios, cuentas ni almacenamiento.
- **Cookies y sesiones:** Flask habilita sesiones firmadas con `SECRET_KEY`, pero la
  aplicación no crea ni lee datos de sesión.
- **Analítica y terceros:** no aplica; no hay scripts de analítica ni llamadas externas.
- **Datos en logs:** solo la traza de peticiones por defecto de Flask.

### 10.4 Respaldo

**No aplica** para datos de aplicación, porque no hay persistencia. Sí aplica al código y la
configuración:

| Elemento | Respaldo recomendado | Frecuencia |
| --- | --- | --- |
| Código fuente | Repositorio Git con remoto (hoy **no configurado**) | Cada cambio |
| `.env` | Cofre de secretos fuera del repositorio | Al cambiar |
| Dependencias | Lockfile versionado (hoy inexistente) | Cada actualización |

### 10.5 Recuperación

| Escenario | Pasos | Verificación |
| --- | --- | --- |
| Entorno corrupto | Recrear `.venv`, `pip install -r requirements.txt`, copiar `.env` | `pytest` en verde y `GET /` responde `200` |
| Pérdida de código local | Restaurar desde el remoto Git (**pendiente de configurar**) o copia de seguridad | `git status` limpio y pruebas en verde |
| Secreto comprometido | Rotar `SECRET_KEY`, reiniciar el proceso | Nuevas sesiones válidas; las anteriores se invalidan |

**RTO/RPO:** **No definidos** (no hay servicio desplegado ni datos persistidos).

### 10.6 Priorización de acciones

1. **Alta:** definir `SECRET_KEY` robusta y eliminar el valor por defecto en producción.
2. **Alta:** registrar el primer commit y configurar remoto (respaldo real del código).
3. **Media:** corregir la selección de configuración en `run.py`.
4. **Media:** añadir lockfile, pipeline CI y despliegue con servidor de producción.
5. **Baja:** cabeceras de seguridad, health check y observabilidad.

---

## 11. Soporte técnico y procedimiento de reporte

### 11.1 Responsable y canal

| Campo | Valor |
| --- | --- |
| Responsable técnico | `ceqm2007-sys` (según el estándar) |
| Canal de soporte | **No definido**: el repositorio no tiene remoto ni sistema de issues configurado |
| Horario de atención | **No definido** |

### 11.2 Procedimiento para reportar un incidente

1. Verificar que el problema se reproduce en la rama `main` actual.
2. Recoger la información obligatoria de la tabla 11.3.
3. Ejecutar `pytest -q` y conservar la salida completa.
4. Registrar el reporte en el canal definido por el equipo (o abrir issue cuando exista
   remoto), con título `[Componente] Descripción breve`.
5. Adjuntar evidencia sin secretos: capturas, trazas y versiones.
6. Confirmar recepción y esperar la clasificación de severidad.

### 11.3 Información obligatoria

| Dato | Ejemplo |
| --- | --- |
| Versión del software | `0.1.0` (`pyproject.toml:7`) |
| Versión de Python | `3.11.1` |
| Sistema operativo | Windows 11 / PowerShell 7 |
| Entorno | Local, pruebas o producción |
| Pasos para reproducir | Numerados y mínimos |
| Resultado esperado vs. obtenido | Incluir código HTTP o traza |
| Salida de `pytest -q` | Completa |
| Archivos afectados | Rutas relativas |

### 11.4 Severidades y tiempos de respuesta

| Severidad | Criterio | Tiempo objetivo de respuesta |
| --- | --- | --- |
| Crítica | Aplicación caída o secreto expuesto | **No definido** |
| Alta | Funcionalidad principal inoperante | **No definido** |
| Media | Defecto con solución temporal | **No definido** |
| Baja | Mejora o detalle cosmético | **No definido** |

> Los tiempos objetivo no están acordados en el repositorio; se registran como brecha.

### 11.5 Plantilla de reporte

```text
Título: [Componente] Descripción breve
Versión del software:
Versión de Python:
Entorno:
Pasos para reproducir:
  1.
  2.
Resultado esperado:
Resultado obtenido:
Evidencia (logs, capturas, código HTTP):
Archivos relacionados:
```

---

## 12. Versión, fecha de actualización e historial de cambios

### 12.1 Versiones

| Elemento | Versión | Fecha |
| --- | --- | --- |
| Documento | `1.2.0` | `2026-12-10` |
| Software | `0.1.0` | `pyproject.toml:7` |
| Estándar aplicado | `1.0.0` (`STD-DOC-TEC-001`) | `docs/PLANTILLA-DOCUMENTACION-TECNICA.md:8` |

### 12.2 Historial de cambios

| Fecha | Versión | Autor | Descripción |
| --- | --- | --- | --- |
| `2026-12-10` | `1.2.0` | `ceqm2007-sys` | Se añadió la sección 14 de cierre y entrega final: datos de entrega, checklist, pendientes bloqueantes y acta reutilizable. |
| `2026-12-03` | `1.1.0` | `ceqm2007-sys` | Se añadió el modelo estándar de inicialización y documentación para futuros proyectos. |
| `2026-12-01` | `1.0.0` | `ceqm2007-sys` | Emisión inicial del documento aplicado con las 12 secciones, índice, diagramas Mermaid y evidencias de código y entorno. |

### 12.3 Política de actualización

- Todo cambio en código, dependencias, configuración o despliegue obliga a revisar las
  secciones 6, 7, 8, 9 y 12.
- Cambio **mayor**: reestructuración de secciones o cambio de alcance.
- Cambio **menor**: nueva sección, funcionalidad, endpoint, integración o riesgo.
- **Parche**: correcciones de redacción o actualización de evidencias.
- El documento se considera vigente mientras no cambie `pyproject.toml:7` ni la estructura
  de `app/`.

---

## 13. Modelo estándar para futuros proyectos

Los nuevos proyectos creados a partir de esta plantilla deben conservar una estructura
predecible y completar la documentación antes de considerarse listos para entrega.

### 13.1 Estructura base obligatoria

```text
<nombre-proyecto>/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── routes/
│   ├── static/
│   └── templates/
├── tests/
│   ├── conftest.py
│   └── test_*.py
├── docs/
│   ├── DOCUMENTACION-TECNICA.md
│   ├── PLANTILLA-DOCUMENTACION-TECNICA.md
│   └── comandos.md
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── run.py
└── README.md
```

Adaptar las rutas a la tecnología seleccionada únicamente cuando exista una razón técnica
verificable. Si se utiliza otra arquitectura o framework, documentar la decisión y conservar
la separación entre configuración, código de aplicación, pruebas y documentación.

### 13.2 Flujo de creación

| Paso | Acción requerida | Resultado verificable |
| --- | --- | --- |
| 1 | Copiar o usar esta plantilla | Repositorio con la estructura base |
| 2 | Reemplazar nombre, descripción y metadatos | Nombre y versión actualizados en `pyproject.toml` |
| 3 | Crear y activar el entorno virtual | `.venv/` disponible y excluido por `.gitignore` |
| 4 | Instalar dependencias y ejecutar las pruebas iniciales | `pytest` finaliza sin errores |
| 5 | Ejecutar lint y revisión de formato | `ruff check .` y `ruff format --check .` finalizan sin errores |
| 6 | Configurar `.env` desde `.env.example` | Variables locales definidas sin secretos versionados |
| 7 | Implementar la funcionalidad sobre `app/` | Rutas y módulos separados por responsabilidad |
| 8 | Añadir pruebas para comportamiento nuevo | Cada cambio relevante tiene una prueba reproducible |
| 9 | Actualizar documentación técnica | Las 12 secciones reflejan el estado real del proyecto |
| 10 | Registrar el primer commit y configurar el remoto | Cambios respaldados y trazables |

### 13.3 Archivos mínimos de configuración

| Archivo | Regla |
| --- | --- |
| `pyproject.toml` | Definir metadatos, Python mínimo y dependencias de ejecución y desarrollo |
| `requirements.txt` | Mantenerlo sincronizado con las dependencias reales del proyecto |
| `.env.example` | Conservar únicamente nombres de variables y valores ficticios |
| `.gitignore` | Excluir `.env`, entornos virtuales, cachés, cobertura y artefactos de build |
| `README.md` | Aplicar el estándar técnico y describir instalación, ejecución y estado real |
| `tests/` | Cubrir rutas públicas y casos críticos; la suite debe ser ejecutable desde una instalación limpia |

### 13.4 Convenciones de documentación

- Usar el estándar [`STD-DOC-TEC-001`](docs/PLANTILLA-DOCUMENTACION-TECNICA.md).
- Mantener las 12 secciones técnicas obligatorias, incluso cuando una sección no aplique.
- Sustentar datos con ruta y línea de código o con la salida exacta de un comando.
- Escribir `No definido` o `No aplica` cuando no exista evidencia; nunca inventar datos.
- No versionar secretos, credenciales, cookies, tokens ni cadenas de conexión reales.
- Actualizar versiones, fechas y historial cuando cambien el código, las dependencias,
  la configuración o el despliegue.

### 13.5 Criterio de aceptación para un proyecto nuevo

Un proyecto basado en esta plantilla se considera preparado únicamente cuando:

- las dependencias se instalan desde una configuración reproducible;
- el entorno local arranca con el procedimiento documentado;
- las pruebas pasan y el lint no reporta errores;
- existe `.env.example` y ningún secreto está versionado;
- el README refleja la arquitectura, el alcance y las brechas reales;
- la documentación técnica tiene evidencia verificable;
- el repositorio tiene commits y un remoto definido cuando corresponda;
- las acciones pendientes críticas o altas están identificadas y tienen responsable;
- el cierre y la entrega se registran con el formato de la sección 14 al dar por terminado el
  proyecto.

---

## 14. Cierre y entrega final

Esta sección establece el formato estándar para cerrar y entregar un proyecto basado en la
plantilla. Se aplica **al finalizar** el trabajo, después de las secciones 1–13, y deja un
registro verificable de la entrega (versión, commit, responsable, checklist y aceptación).
En el estado actual del repositorio la entrega **no está lista**: el formato se documenta y
los campos de estado real se completan con la evidencia disponible (§8, §12 y Anexo A).

### 14.1 Momento de aplicación y alcance

| Aspecto | Regla | Evidencia |
| --- | --- | --- |
| Cuándo se aplica | Tras instalar dependencias, ejecutar pruebas y lint, y registrar commits y remoto | §13.2, pasos 4, 5 y 10 |
| Transición de estado | De **Borrador** a **Línea base** solo cuando el checklist de 14.3 esté completo | §1, §12.1 |
| Responsable de la entrega | `ceqm2007-sys` (declarado en el estándar); nombre y contacto reales **No definido** | `docs/PLANTILLA-DOCUMENTACION-TECNICA.md:371` |
| Destinatario | Equipo o cliente que recibe el proyecto; **No definido** en el repositorio | `git remote -v` sin salida (Anexo A, #8) |
| Canal de notificación | **No definido**: sin remoto ni sistema de Issues configurado | §11.1 |

### 14.2 Datos de la entrega

| Campo | Valor real | Evidencia |
| --- | --- | --- |
| Nombre del proyecto | `plantilla-webapp` | `pyproject.toml:6` |
| Versión del software entregado | `0.1.0` | `pyproject.toml:7` |
| Versión del documento de entrega | `1.2.0` | §12.1 |
| Fecha de cierre | **No definida**: el proyecto continúa en estado Borrador | §1 |
| Commit / tag de entrega | **No existe**: la rama `main` no tiene commits | `git log` (Anexo A, #7) |
| Repositorio remoto | **No definido** | `git remote -v` (Anexo A, #8) |
| Entorno de entrega | **No aplica**: no existe despliegue | §8.6, §10.1 |
| Resultado de la entrega | **Condicionada**: hay pendientes de prioridad alta (§14.4) | §10.6 |

### 14.3 Checklist de cierre

Los criterios proceden de la aceptación de un proyecto nuevo (§13.5) y del checklist del
estándar (`docs/PLANTILLA-DOCUMENTACION-TECNICA.md:333-345`). Estado válido: `Cumplido`,
`Parcial`, `Pendiente` o `No aplica` con justificación.

| # | Criterio | Estado actual | Evidencia |
| --- | --- | --- | --- |
| 1 | Dependencias instaladas desde configuración reproducible (con lockfile) | **Pendiente**: `.venv/` solo tiene `pip` y `setuptools`; no hay lockfile | Anexo A, #3; §6.4 |
| 2 | Entorno local arranca con el procedimiento documentado | **Parcial**: procedimiento documentado, arranque no verificado | §8.2-8.3; §7.4 |
| 3 | `pytest` finaliza en verde | **Pendiente**: `No module named pytest` | Anexo A, #4 |
| 4 | `ruff check .` y `ruff format --check .` sin errores | **Pendiente**: herramienta no instalada | §6.2, §8.5 |
| 5 | `.env.example` sin secretos reales versionados | **Cumplido** | `.env.example:1-5`; §7.5 |
| 6 | README y documentación técnica con evidencia verificable | **Cumplido** | §1-§13, Anexo A |
| 7 | Diagramas Mermaid y estructura real coinciden con el código | **Cumplido** | §4, §5 |
| 8 | Primer commit registrado y remoto definido | **Pendiente**: sin commits ni remoto | Anexo A, #7-#8 |
| 9 | Despliegue, operación y métricas acordados | **No aplica** por ahora: plantilla sin servicio desplegado | §8.6, §10.1 |
| 10 | Riesgos y pendientes críticos/altos con responsable y fecha | **Parcial**: priorizados en §10.6, sin responsable asignado | §10.6, §14.4 |

**Resultado del checklist:** no apto para entrega como línea base; aplica entrega
**Condicionada** mientras persistan los criterios 1, 3, 4 y 8 en `Pendiente`.

### 14.4 Pendientes que bloquean el cierre

| Prioridad | Pendiente | Origen | Responsable | Fecha objetivo |
| --- | --- | --- | --- | --- |
| Alta | Definir `SECRET_KEY` robusta y eliminar el valor por defecto en producción | §10.6-1 | **No asignado** | **No definida** |
| Alta | Registrar el primer commit y configurar el remoto | §10.6-2; checklist 8 | **No asignado** | **No definida** |
| Media | Corregir la selección de configuración en `run.py:6` | §10.6-3; §7.4 | **No asignado** | **No definida** |
| Media | Añadir lockfile, pipeline CI y despliegue con servidor de producción | §10.6-4; checklist 1 y 4 | **No asignado** | **No definida** |
| Baja | Cabeceras de seguridad, health check y observabilidad | §10.6-5 | **No asignado** | **No definida** |

### 14.5 Acta de entrega (formato reutilizable)

Copiar este bloque al cerrar cualquier proyecto derivado de la plantilla, completar los
campos vacíos y marcar el checklist con `[x]`. Los campos sin evidencia se dejan como
`No definido`.

```text
ACTA DE CIERRE / ENTREGA FINAL
Proyecto:
Versión del software:
Versión del documento de entrega:
Fecha de cierre:
Commit / tag de entrega:
Repositorio remoto:
Responsable de la entrega:
Destinatario:
Entorno de entrega (local / pruebas / producción):

Checklist (§14.3):
[ ] Dependencias instaladas desde configuración reproducible
[ ] Arranque verificado con el procedimiento documentado
[ ] pytest en verde
[ ] ruff check . y ruff format --check . sin errores
[ ] .env.example sin secretos versionados
[ ] README y documentación técnica con evidencia verificable
[ ] Primer commit registrado y remoto configurado
[ ] Pendientes críticos/altos cerrados o con responsable y fecha

Resultado: <Aceptada | Condicionada | Rechazada>
Pendientes condicionantes:
Observaciones:
Firma del responsable:
Firma del receptor:
```

### 14.6 Regla de cierre

- La entrega se acepta como **Línea base** solo si todos los criterios de 14.3 están
  `Cumplido` o `No aplica` con justificación.
- Si permanece algún pendiente de prioridad alta, el resultado es **Condicionada** y el acta
  debe indicar responsable y fecha para cada uno.
- Todo cambio posterior al cierre obliga a revisar §6, §7, §8, §9 y §12, y a emitir una nueva
  versión del documento según la política de actualización (§12.3).

---

## Anexo A. Evidencias de verificación

Comandos ejecutados en la revisión del `2026-12-01`:

| # | Comando | Salida resumida |
| --- | --- | --- |
| 1 | `python --version` | `Python 3.11.1` |
| 2 | `.\.venv\Scripts\python.exe --version` | `Python 3.11.1` |
| 3 | `.\.venv\Scripts\python.exe -m pip list` | `pip 22.3.1`, `setuptools 65.5.0` |
| 4 | `.\.venv\Scripts\python.exe -m pytest -q` | `No module named pytest` |
| 5 | `python -m pip list` (global) | Sin `Flask`; presentes `Jinja2 3.1.2`, `click 8.1.8`, `MarkupSafe 2.1.2` |
| 6 | `git status --short` | Archivos sin seguimiento (`??`) |
| 7 | `git log` | `your current branch 'main' does not have any commits yet` |
| 8 | `git remote -v` | Sin salida |
| 9 | Listado recursivo de archivos | 19 archivos versionables + `.env` local vacío |

**Conclusión de evidencias:** el código está íntegro y es coherente, pero el entorno no tiene
las dependencias instaladas y no se ejecutaron las pruebas. El estado del documento es
**Borrador** hasta completar §8.

---

## Anexo B. Documentos relacionados

| Documento | Ruta | Uso |
| --- | --- | --- |
| Estándar de documentación técnica | [`docs/PLANTILLA-DOCUMENTACION-TECNICA.md`](docs/PLANTILLA-DOCUMENTACION-TECNICA.md) | Formato obligatorio para este y futuros proyectos |
| Recetario de comandos | [`docs/comandos.md`](docs/comandos.md) | Entorno virtual, dependencias, ejecución, pruebas y lint |
| Ejercicios de referencia | `docs/examples/` | Material de consola; no forma parte de la aplicación |

Para documentar otro sistema, copiar la estructura de las 12 secciones de este `README.md` y
actualizar cada dato con evidencia del código y del entorno, siguiendo
[`STD-DOC-TEC-001`](docs/PLANTILLA-DOCUMENTACION-TECNICA.md).
