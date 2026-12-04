# Plantilla estándar de documentación técnica

Formato reutilizable para documentar este proyecto y cualquier proyecto futuro.
El objetivo es que toda la documentación sea **verificable**: cada dato técnico debe
poder rastrearse hasta el código, la configuración o una salida de consola.

- Código del estándar: `STD-DOC-TEC-001`
- Versión: `1.0.0`
- Fecha de emisión: `2026-12-01`
- Aplica a: aplicaciones, servicios, librerías y scripts de este repositorio y de repositorios nuevos.

---

## Índice

1. [Reglas de evidencia](#reglas-de-evidencia)
2. [Orden obligatorio de secciones](#orden-obligatorio-de-secciones)
3. [Detalle de cada sección](#detalle-de-cada-sección)
4. [Esqueleto reutilizable](#esqueleto-reutilizable)
5. [Checklist de aceptación](#checklist-de-aceptación)
6. [Convenciones de nombres y versionado](#convenciones-de-nombres-y-versionado)
7. [Historial de cambios del estándar](#historial-de-cambios-del-estándar)

---

## Reglas de evidencia

1. **Trazabilidad**: todo dato va acompañado de su fuente, por ejemplo `app/config.py:13`,
   `pyproject.toml:7` o el comando ejecutado.
2. **Sin invención**: si un dato no existe en el repositorio, se escribe `No definido` y se
   registra como brecha en la sección 10. Nunca se completa con supuestos.
3. **Sin credenciales**: nunca se copian secretos, tokens, contraseñas ni cadenas de conexión
   reales. Se documenta el nombre de la variable y un valor de ejemplo ficticio.
4. **Versiones reales**: distinguir entre *versión declarada* (archivo de dependencias) y
   *versión instalada* (salida de `pip list`, `node -v`, etc.).
5. **Estado del entorno**: indicar si los comandos se ejecutaron o solo se declararon.
6. **Estructura real**: el árbol de archivos debe provenir del repositorio, excluyendo
   `.git/`, entornos virtuales, cachés y artefactos de build.
7. **Fecha y versión**: cada documento lleva versión propia, fecha de actualización e historial.

---

## Orden obligatorio de secciones

El orden no se altera. Si una sección no aplica, se conserva el título y se indica
`No aplica` con la justificación.

1. Identificación del documento y datos del proyecto.
2. Resumen ejecutivo.
3. Función principal, alcance y exclusiones.
4. Arquitectura con diagrama Mermaid y flujo principal.
5. Estructura real del repositorio.
6. Tecnologías, lenguajes, frameworks y dependencias con su función.
7. Bases de datos, integraciones y configuración por entorno, sin credenciales.
8. Instalación, ejecución, pruebas y despliegue.
9. API/endpoints y comportamiento funcional relevante.
10. Operación, seguridad, privacidad, respaldo y recuperación.
11. Soporte técnico y procedimiento de reporte.
12. Versión, fecha de actualización e historial de cambios.

---

## Detalle de cada sección

### 1. Identificación del documento y datos del proyecto

**Qué incluir**

- Título del documento y código único.
- Nombre del proyecto, versión del software y versión del documento.
- Fecha de emisión y fecha de última actualización.
- Estado del documento (borrador, revisado, línea base).
- Responsable técnico y canal de contacto.
- Ubicación del repositorio, rama y último commit o ausencia de commits.
- Audiencia y alcance de la revisión.

**Evidencia mínima**: manifiesto del proyecto (`pyproject.toml`, `package.json`), `git status`,
`git log`, configuración local de autor.

**Criterio de aceptación**: cualquier lector identifica qué sistema documenta el documento,
en qué versión y con qué vigencia.

---

### 2. Resumen ejecutivo

**Qué incluir**

- Qué es el sistema en 3 a 5 líneas.
- Para qué sirve y quién lo usa.
- Estado real verificado (funciona, parcial, no ejecutable).
- Riesgos o brechas principales, sin detalles técnicos profundos.
- Conclusión en una línea.

**Evidencia mínima**: resultado de pruebas, inventario de dependencias, hallazgos de las secciones 8 y 10.

**Criterio de aceptación**: una persona no técnica entiende el estado del proyecto en menos de un minuto.

---

### 3. Función principal, alcance y exclusiones

**Qué incluir**

- Función principal en una frase.
- Lista de lo que el sistema **incluye** (con evidencia).
- Lista de lo que el sistema **excluye** explícitamente (con evidencia de su ausencia).
- Límites conocidos y supuestos.

**Evidencia mínima**: rutas, módulos y archivos existentes; búsqueda de funcionalidades ausentes.

**Criterio de aceptación**: no hay ambigüedad sobre lo que el sistema hace y no hace.

---

### 4. Arquitectura con diagrama Mermaid y flujo principal

**Qué incluir**

- Diagrama de componentes en Mermaid (`flowchart` o `graph`).
- Diagrama de secuencia del flujo principal (`sequenceDiagram`).
- Tabla de pasos del flujo: entrada, componente, salida.
- Decisiones de diseño relevantes (patrón de fábrica, capas, blueprints, etc.).

**Evidencia mínima**: archivos de arranque, enrutadores, controladores y plantillas.

**Criterio de aceptación**: el diagrama coincide con el código y el flujo se puede seguir paso a paso.

Ejemplo mínimo de bloque:

```mermaid
flowchart LR
  U["Usuario"] -->|"HTTP"| A["Aplicación"]
  A --> C["Configuración"]
  A --> R["Rutas"]
  R --> V["Vistas"]
```

---

### 5. Estructura real del repositorio

**Qué incluir**

- Árbol de archivos real, comentado por carpeta.
- Distinción entre código fuente, pruebas, documentación, configuración y artefactos.
- Carpetas ignoradas por Git y su motivo.
- Archivos generados que no deben versionarse.

**Evidencia mínima**: listado recursivo del repositorio y `.gitignore`.

**Criterio de aceptación**: el árbol permite ubicar cualquier archivo sin abrir el explorador.

---

### 6. Tecnologías, lenguajes, frameworks y dependencias con su función

**Qué incluir**

- Tabla con: componente, versión declarada, versión instalada, función, evidencia.
- Lenguajes, frameworks, librerías directas y transitivas relevantes.
- Herramientas de desarrollo (pruebas, lint, formato, build).
- Diferencias entre archivos de dependencias.
- Riesgos de versionado (rangos abiertos, falta de lockfile).

**Evidencia mínima**: manifiesto de dependencias, `requirements.txt`, salida de `pip list` o equivalente.

**Criterio de aceptación**: se conoce el stack completo y su estado real de instalación.

---

### 7. Bases de datos, integraciones y configuración por entorno, sin credenciales

**Qué incluir**

- Motor de base de datos, esquema o migraciones (o `No aplica`).
- Integraciones externas y su propósito.
- Tabla de variables de entorno: nombre, propósito, valor por defecto, obligatoriedad, entorno.
- Archivos de configuración por entorno y clases de configuración.
- Ubicación de secretos y confirmación de que no están versionados.

**Evidencia mínima**: módulo de configuración, `.env.example`, `.gitignore`, ausencia o presencia de migraciones.

**Criterio de aceptación**: un tercero puede configurar el sistema sin acceso a secretos reales.

---

### 8. Instalación, ejecución, pruebas y despliegue

**Qué incluir**

- Requisitos previos con versiones.
- Comandos de instalación por sistema operativo cuando aplique.
- Comando de ejecución y URL resultante.
- Comandos de prueba y resultado esperado.
- Lint, formato y build.
- Estrategia de despliegue (servidor de aplicaciones, contenedores, CI/CD) o brecha declarada.
- Tabla de verificación con comandos ejecutados y su resultado.

**Evidencia mínima**: README, scripts de arranque, configuración de pruebas y despliegue.

**Criterio de aceptación**: los pasos reproducen el entorno desde cero y el resultado es verificable.

---

### 9. API/endpoints y comportamiento funcional relevante

**Qué incluir**

- Tabla de endpoints: método, ruta, controlador, respuesta, código HTTP.
- Parámetros, cuerpos de solicitud y formatos.
- Comportamiento de errores y códigos de estado.
- Autenticación y autorización (o su ausencia).
- Reglas de negocio, validaciones y efectos secundarios.
- Si no hay API, indicarlo y documentar las rutas HTML.

**Evidencia mínima**: definición de rutas, controladores y pruebas.

**Criterio de aceptación**: el contrato de cada endpoint es inequívoco.

---

### 10. Operación, seguridad, privacidad, respaldo y recuperación

**Qué incluir**

- Operación: proceso, puerto, logs, monitoreo, dependencias de ejecución.
- Seguridad: tabla de riesgos con impacto y recomendación.
- Privacidad: datos personales tratados, cookies, sesiones, analítica.
- Respaldo: qué se respalda, frecuencia, ubicación y retención.
- Recuperación: pasos, tiempos objetivo (RTO/RPO) y verificación.
- Priorización de recomendaciones.

**Evidencia mínima**: configuración, middlewares, manejo de secretos, ausencia de persistencia.

**Criterio de aceptación**: los riesgos están identificados y las acciones de recuperación son ejecutables.

---

### 11. Soporte técnico y procedimiento de reporte

**Qué incluir**

- Responsable y canal de soporte.
- Procedimiento paso a paso para reportar un incidente.
- Información obligatoria a recolectar (versión, entorno, pasos, evidencia, logs).
- Tabla de severidades y tiempos de respuesta.
- Plantilla de reporte.

**Evidencia mínima**: datos de contacto del proyecto, herramientas de diagnóstico disponibles.

**Criterio de aceptación**: un usuario puede abrir un reporte completo sin asistencia.

---

### 12. Versión, fecha de actualización e historial de cambios

**Qué incluir**

- Versión del documento y del software.
- Fecha de emisión y última actualización.
- Historial de cambios con fecha, versión, autor y descripción.
- Política de actualización (cuándo y quién actualiza).

**Evidencia mínima**: metadatos del documento y del manifiesto del proyecto.

**Criterio de aceptación**: se puede reconstruir la evolución del documento.

---

## Esqueleto reutilizable

Copiar este bloque en un archivo nuevo y reemplazar los valores entre `<>`.
Eliminar las notas entre corchetes al completar.

```markdown
# Documentación técnica — <Nombre del proyecto>

- Código de documento: <DOC-TEC-XXX-001>
- Versión del documento: <1.0.0>
- Versión del software: <0.1.0>
- Fecha de emisión: <AAAA-MM-DD>
- Última actualización: <AAAA-MM-DD>
- Estado: <Borrador | Revisado | Línea base>

## Índice
<!-- Enlazar las 12 secciones -->

## 1. Identificación del documento y datos del proyecto
[Tabla de datos del proyecto y de la revisión]

## 2. Resumen ejecutivo
[Qué es, para qué sirve, estado verificado, riesgos, conclusión]

## 3. Función principal, alcance y exclusiones
[Función, incluye, excluye, límites]

## 4. Arquitectura con diagrama Mermaid y flujo principal
[Diagrama de componentes, diagrama de secuencia, tabla de flujo, decisiones]

## 5. Estructura real del repositorio
[Árbol comentado y carpetas ignoradas]

## 6. Tecnologías, lenguajes, frameworks y dependencias con su función
[Tabla componente / declarada / instalada / función / evidencia]

## 7. Bases de datos, integraciones y configuración por entorno, sin credenciales
[Motores, integraciones, tabla de variables, secretos]

## 8. Instalación, ejecución, pruebas y despliegue
[Requisitos, comandos, verificación, despliegue o brecha]

## 9. API/endpoints y comportamiento funcional relevante
[Tabla de endpoints, errores, reglas, autenticación]

## 10. Operación, seguridad, privacidad, respaldo y recuperación
[Operación, riesgos, privacidad, backup, recuperación]

## 11. Soporte técnico y procedimiento de reporte
[Responsable, pasos, datos requeridos, severidades, plantilla]

## 12. Versión, fecha de actualización e historial de cambios
[Versiones, historial, política de actualización]

## Anexo A. Evidencias de verificación
[Comandos ejecutados y resultados]
```

---

## Checklist de aceptación

Antes de publicar un documento, confirmar:

- [ ] Las 12 secciones están presentes y en el orden definido.
- [ ] Cada dato técnico tiene evidencia (`archivo:línea` o comando).
- [ ] Las versiones declaradas e instaladas están diferenciadas.
- [ ] El árbol de archivos coincide con el repositorio real.
- [ ] Los diagramas Mermaid renderizan sin errores.
- [ ] No hay credenciales, tokens ni secretos reales.
- [ ] Los comandos de instalación y prueba fueron ejecutados o marcados como no ejecutados.
- [ ] Los riesgos y brechas están en la sección 10 con recomendación.
- [ ] El procedimiento de soporte es accionable.
- [ ] El historial de cambios está actualizado.
- [ ] El `README.md` enlaza este documento y su índice.

---

## Convenciones de nombres y versionado

| Elemento | Convención |
| --- | --- |
| Documento aplicado a un proyecto | `docs/DOCUMENTACION-TECNICA.md` |
| Estándar reutilizable | `docs/PLANTILLA-DOCUMENTACION-TECNICA.md` |
| Código de documento | `DOC-TEC-<PROYECTO>-<NNN>` |
| Versión del documento | SemVer: `MAYOR.MENOR.PARCHE` |
| Cambio mayor | Reestructuración de secciones o cambio de alcance |
| Cambio menor | Nueva sección, endpoint, integración o riesgo |
| Parche | Correcciones de redacción o evidencias |
| Fecha | `AAAA-MM-DD` |

Regla de actualización: todo cambio en código, dependencias, configuración o despliegue
obliga a revisar las secciones 6, 7, 8, 9 y 12 del documento aplicado.

---

## Historial de cambios del estándar

| Fecha | Versión | Autor | Descripción |
| --- | --- | --- | --- |
| 2026-12-01 | 1.0.0 | ceqm2007-sys | Emisión inicial del estándar con 12 secciones, reglas de evidencia, esqueleto y checklist. |
