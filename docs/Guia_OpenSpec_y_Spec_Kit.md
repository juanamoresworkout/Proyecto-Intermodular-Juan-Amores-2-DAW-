# Guía de OpenSpec y GitHub Spec Kit en el Proyecto Intermodular

**Proyecto:** aplicación Django de reservas para una peluquería.  
**Objetivo:** poder repetir lo que hemos hecho, entender qué hace cada comando y saber qué falta antes de entregar.

---

## 1. Dónde estamos

En el repositorio conviven Django, una API Laravel y un frontend Vue. Las cuatro especificaciones de esta guía se refieren a **Django**. No hemos cambiado las aplicaciones independientes de despliegue.

| Herramienta | Funcionalidad | Qué quedó hecho | Qué no damos por hecho |
|---|---|---|---|
| OpenSpec | Validar una reserva | Cuatro documentos creados; validación estricta correcta; estado 4/4. | Pruebas funcionales del cambio, archivo y copia de entrega. |
| OpenSpec | Registrar un cobro parcial | Cuatro documentos creados; validación estricta correcta; estado 4/4. | Pruebas funcionales del cambio, archivo y copia de entrega. |
| Spec Kit | Alta de cliente con correo verificado | Tres documentos redactados a partir de CONTEXTO_PENDIENTE.md y los modelos reales. | Desarrollo, migraciones, verificación de extremo a extremo y acceso de cliente. |
| Spec Kit | Conservar el orden al paginar Reservas | Tres documentos y un recorrido manual corto sobre código existente. | Repetir y anotar este recorrido como evidencia de la spec. |

**Estado de la entrega:** los dos cambios de OpenSpec siguen activos. Las dos specs de Spec Kit están en su subcarpeta de entrega. No se han hecho commits ni push de esta documentación desde la conversación. La prueba piloto del otro proyecto, NTT DATA, no forma parte de estas cuatro funcionalidades.

## 2. Qué resuelve una especificación

Una especificación convierte una idea en algo que podemos comprobar. En vez de escribir «arreglar reservas», escribimos: «Si el peluquero ya tiene una cita de 10:00 a 10:30, otra a las 10:15 se rechaza; una a las 10:30 se permite si cumple el horario y las demás condiciones».

- **Requisito:** lo que debe cumplir el sistema.
- **Escenario de aceptación:** un caso con datos, acción y resultado esperado.
- **Diseño o plan:** cómo encaja en el código existente y qué archivos se revisarían.
- **Tarea:** un paso que se puede hacer y marcar cuando se comprueba.
- **Evidencia:** lo que de verdad se observó en una prueba. Una salida de terminal, un resultado escrito o una captura real, según lo que pida el profesor.

**Dado / Cuando / Entonces** separa las tres partes del escenario: preparo los datos, hago algo y miro lo que pasa. Solo comprobar la estructura de un Markdown no demuestra que la aplicación cumpla la regla.

## 3. Mapa de carpetas: trabajo, configuración y entrega

~~~text
Proyecto Intermodular/
├── openspec/                            # Trabajo de OpenSpec
│   ├── config.yaml
│   ├── changes/
│   │   ├── validar-reserva/
│   │   ├── registrar-cobro-parcial/
│   │   └── archive/                     # Historial al cerrar cambios
│   └── specs/                           # Reglas vigentes incorporadas
├── .specify/                            # Configuración y plantillas de Spec Kit
├── specs/                               # Presentación para el profesor
│   ├── openspec/                        # Pendiente: copia al cerrar ambos cambios
│   ├── speckit/
│   │   ├── alta-cliente-verificado/
│   │   └── conservar-orden-reservas/
│   └── README.md                        # Pendiente: índice y comparación personal
└── docs/
    └── Guia_OpenSpec_y_Spec_Kit.md
~~~

El esquema muestra el destino final y marca lo que aún no está preparado. No hay dos repositorios. No hay que mover las carpetas de configuración ni los cambios activos para organizar la entrega. **Guardar** escribe en el disco. **Archivar** es una operación de OpenSpec. **Hacer commit** guarda una versión en Git. **Hacer push** la sube a GitHub. Son acciones diferentes.

## 4. Entrar en el repo correcto

En PowerShell:

~~~powershell
Set-Location -LiteralPath 'C:\Proyecto intermodular Juan Amores 2 DAW\Proyecto-Intermodular-Juan-Amores-2-DAW-'
Get-Item .\manage.py
git status --short --branch
~~~

- **Set-Location -LiteralPath** entra en la ruta exacta, incluidos los espacios. No cambia archivos.
- **Get-Item** confirma que manage.py está en esa carpeta y que es la raíz del proyecto Django.
- **git status --short --branch** muestra la rama y qué cambios ya existen. En la sesión había dev-services preparado para commit e infraestructura/ sin seguimiento. Revisa el estado real cada vez; no des por hecho que sigue igual.

## 5. OpenSpec de principio a fin

### 5.1 Preparar la herramienta (PowerShell)

~~~powershell
function ospec { npx.cmd --yes --package=@fission-ai/openspec@2.4.0 openspec @args }
ospec --version
if (-not (Test-Path .\openspec\config.yaml)) { ospec init --tools none }
Test-Path .\openspec\config.yaml
~~~

- **function ospec** define un atajo para la consola actual. npx.cmd ejecuta OpenSpec desde el paquete npm fijado en **2.4.0**; puede descargarlo si no está en caché. @args pasa al programa lo que escribas después de ospec. Si cierras PowerShell, vuelve a definir la función.
- **ospec --version** confirma la versión. En esta práctica devolvió 2.4.0.
- **if / Test-Path / init** inicializa solo si no existe el archivo de configuración. --tools none prepara la estructura sin integrar comandos de un agente.
- **Test-Path** confirma que existe el archivo (True). No pegues la explicación detrás del comando: PowerShell la interpretaría como argumentos.

### 5.2 Abrir un cambio y redactarlo

Ejemplo para una copia en la que el cambio aún no se haya creado:

~~~powershell
ospec new change validar-reserva
~~~

Crea la carpeta activa y sus metadatos (.openspec.yaml). **No redacta el proposal.md.** En el repo actual este cambio ya existe; no repitas el comando ni borres la carpeta si dice que existe.

~~~text
openspec/changes/validar-reserva/
├── .openspec.yaml
├── proposal.md                          # Motivo, alcance e impacto
├── design.md                            # Decisiones técnicas y límites
├── tasks.md                             # Pasos comprobables
└── specs/
    └── reserva-sin-solapamientos/
        └── spec.md                      # Requisitos y escenarios del cambio
~~~

«validar-reserva» es el **nombre del cambio**. «reserva-sin-solapamientos» es el **nombre de la capacidad** que quedará vigente. Si en el futuro se añaden diez minutos de descanso entre citas, ese trabajo puede tener otro nombre de cambio y modificar la misma capacidad.

Orden recomendado:

1. **proposal.md**: por qué hace falta, qué entra y qué queda fuera. Conserva los encabezados de plantilla, como Why, What Changes, Capabilities e Impact.
2. **spec.md**: la regla escrita de forma comprobable. Cuando introduces una capacidad, el delta lleva ## ADDED Requirements, cada ### Requirement y sus #### Scenario. Para modificar una regla existente, consulta el formato de cambios de OpenSpec y revisa la versión vigente antes de redactar el delta.
3. **design.md**: explica qué funciones reutilizarás y por qué. En reservas, calcular primero el fin de la cita, comprobar horarios y después descartar solapamientos. En cobros, separar la validación del importe del límite acumulado.
4. **tasks.md**: lista de cosas que se pueden verificar. Escribir un escenario, preparar una prueba y ejecutarla son pasos diferentes.

Dos requisitos dentro de la misma capacidad, por ejemplo «cabe en horario» y «no se solapa», siguen formando parte de **una funcionalidad** en esta entrega. Para la segunda de OpenSpec elegimos otra: cobros parciales de facturas.

### 5.3 Ver qué falta y validar la estructura

~~~powershell
ospec status --change validar-reserva
ospec validate validar-reserva --type change --strict
ospec status --change registrar-cobro-parcial
ospec validate registrar-cobro-parcial --type change --strict
~~~

**status** muestra qué documentos detecta. **validate** comprueba este cambio, de tipo change, con el nivel estricto. Ambas validaciones dieron «is valid» y ambas carpetas mostraron 4/4 documentos. Las tareas y las pruebas funcionales siguen pendientes.

### 5.4 Qué probar en Django

- **Reservas:** crear un caso controlado con una cita de 10:00 a 10:30. Verificar que 10:15 se rechaza; que 10:30 se permite si las demás reglas se cumplen; que una cancelada no bloquea; y que un cierre excepcional prevalece sobre el horario semanal. Al editar, comprobar que no se compara la cita consigo misma.
- **Cobros:** factura de 40 €, cobro previo de 30 €. Confirmar que 10 € liquida el saldo y que 10,01 €, en un caso separado con 10 € pendientes, se rechaza. Incluir importe cero y edición para comprobar que no se suma dos veces.
- Usar datos ficticios en un entorno de pruebas. Si el trabajo solo requiere comprobaciones manuales, no añadir pruebas automatizadas por iniciativa propia. El comando siguiente solo revisa la configuración de Django; no demuestra esos escenarios:

~~~powershell
& .\piapp-env\Scripts\python.exe manage.py check
~~~

Invoca el Python del entorno existente sin tener que activarlo ni cambiar la política de ejecución. Si el entorno pertenece a otro equipo o no funciona, reconstruirlo antes de intentar ejecutar comprobaciones. No se ha ejecutado este comando como prueba de las specs en esta sesión.

### 5.5 Archivar cuando esté cerrado

Solo cuando se hayan revisado las pruebas y marcado las tareas que se terminaron:

~~~powershell
ospec archive validar-reserva
~~~

Archiva el cambio activo: conserva sus documentos bajo openspec/changes/archive/FECHA-validar-reserva/ e incorpora el delta a la especificación vigente en openspec/specs/reserva-sin-solapamientos/spec.md. La fecha es la **del archivo**, no la de ejecución de cada tarea. Si quedan casillas sin marcar, la carpeta histórica no las convierte en tareas hechas. Si la herramienta avisa de pendientes, revisarlos en lugar de forzar el cierre. El comando no hace commit ni push.

Repetir el mismo proceso, por separado, con registrar-cobro-parcial cuando también esté cerrado. Preparar después la copia para el profesor: propuesta, diseño y tareas desde el historial, más el spec.md vigente correspondiente. Si una capacidad recibe más cambios después, conviene identificar el commit de entrega y conservar también el delta histórico como evidencia de aquella versión.

## 6. GitHub Spec Kit de principio a fin

### 6.1 Instalar la herramienta

Esto describe la instalación de una copia nueva. En JuanPc uv y Specify ya se instalaron; **no hace falta repetirla**.

~~~powershell
winget install --id astral-sh.uv --exact --source winget
uv tool install --python 3.12 specify-cli
$env:PATH = "$HOME\.local\bin;$env:PATH"
specify version
~~~

1. **winget install** instala uv desde el origen indicado. --exact selecciona ese identificador.
2. **uv tool install** instala Specify en un entorno propio con Python 3.12, separado de las dependencias de Django.
3. **PATH** permite encontrar el ejecutable en la sesión actual. La ruta es la que notificó uv en este Windows. No cambia la configuración permanente.
4. **specify version** comprueba que funciona. Aquí mostró **1.5.0** y Python **3.12.10**. Esa versión de Python es la de la herramienta, no necesariamente la de la aplicación Django. En una instalación futura, consulta la guía oficial si cambia la versión.

Si aparece «specify no se reconoce» pero uv ya confirmó la instalación, comprueba el PATH antes de reinstalar. El nombre **pwsh** no estaba disponible en la consola del usuario: esta comprobación y el init funcionaron directamente en Windows PowerShell, sin abrir el PowerShell 7 que viene con Codex. PowerShell 7 sí es requisito si vas a ejecutar los scripts de Spec Kit elegidos con ps.

### 6.2 Inicializar dentro del proyecto existente

En la raíz real del repo, y solo si aún no existe .specify:

~~~powershell
specify init --here --integration none --script ps
Test-Path .\.specify
~~~

- **--here** prepara esta carpeta; no clona el proyecto ni crea otro.
- **--integration none** instala la estructura compartida sin añadir comandos de agente.
- **--script ps** selecciona scripts PowerShell para cuando se usen.
- Si aparece **[y/N]**, Enter equivale a No. Aceptar con y solo al confirmar la ruta correcta, que sea una inicialización deliberada y que los archivos gestionados no tengan conflictos. Si solicita --force, revisar primero qué reemplazaría.
- **Test-Path** confirma que quedó la carpeta. Se comprobó que .specify existe y contiene las plantillas. No se añadió integración ni se cambió la configuración ahora.

### 6.3 Qué hay en .specify

| Carpeta o archivo | Uso |
|---|---|
| memory/ | Reglas generales, normalmente en constitution.md. Por ejemplo, usar datos ficticios y no marcar tareas sin evidencia. No es una memoria que aprenda sola. |
| templates/ | Moldes para spec, plan y tareas. Personalizarlos afecta a lo que se genere después; no reescribe los documentos antiguos. |
| scripts/ | Ayudas para localizar, preparar o revisar la estructura de una funcionalidad. No implementan Django por sí solas. |
| workflows/ e integrations/ | Definiciones de flujos e integraciones disponibles en la instalación. Guardar archivos ahí no pone en marcha un agente. |
| init-options.json e integration.json | Metadatos de preparación e integración. No son el sitio para requisitos de negocio. |
| feature.json, si se genera | Puntero local al trabajo activo, no una copia de la spec. Las ayudas admiten seleccionar otra carpeta con SPECIFY_FEATURE_DIRECTORY según el flujo instalado. |

Para esta entrega conviene dejarlo como está. Si más adelante hace falta personalizar, empezar por una constitución corta. Mantener la regla «el correo tiene que estar verificado antes del alta de cliente» en la spec de esa funcionalidad, no en la configuración de la herramienta.

### 6.4 Redactar las tres piezas en orden

1. **spec.md (qué):** historia de usuario, alcance, entradas, resultados, casos de error y criterio de éxito. Mantener las decisiones técnicas en el plan.
2. **plan.md (cómo):** localizar los modelos, vistas o servicios reales; elegir qué reutilizar; explicar datos, límites y forma de prueba.
3. **tasks.md (orden):** listar las comprobaciones y tareas con identificadores. No marcar ninguna por el hecho de que el archivo exista.
4. **Revisar:** que una historia tenga sus escenarios y sus tareas. Si dos escenarios se contradicen, corregir la spec antes de arreglar tareas. Si solo se pide documentación, es válido parar antes de implementar y dejarlo claro.
5. **Implementar y comprobar, cuando se autorice:** pedir al agente el alcance exacto, ejecutar lo convenido, guardar el resultado real y marcar solo las tareas terminadas. No hay un archive equivalente que aplique el delta. Se pueden conservar juntos los documentos y versionarlos con Git.

**Modo usado aquí:** se instalaron las plantillas con none y se rellenaron de forma guiada los tres Markdown de cada funcionalidad. No se afirma que se hayan ejecutado comandos de agente. Si quieres practicar la integración más adelante, el flujo habitual de Spec Kit se llama **specify → plan → tasks → revisión → implement**; los nombres que se escriben en el chat del agente dependen de la integración instalada. Antes de usarla, revisar sus archivos, confirmar el alcance y señalar la ruta explícita de la spec. No reconfigurar esta entrega solo por tener ambas herramientas en el repo.

## 7. Las dos specs de Spec Kit: qué comprobar

### 7.1 Alta de cliente con correo verificado

Fuente de la decisión: CONTEXTO_PENDIENTE.md. La cuenta y la ficha de cliente son objetos distintos. El formulario público se propone con nombre, apellidos, NIF, correo, teléfono y contraseña.

- Al registrarse: cuenta y datos pendientes; todavía no hay Cliente definitivo ni acceso para reservar.
- Con código correcto y datos válidos: se crea un único Cliente relacionado uno a uno, se retiran los datos temporales y queda habilitado el acceso de cliente.
- Con código erróneo, alta duplicada o fallo de la finalización: no hay Cliente a medias. Si el correo ya quedó confirmado pero falló el perfil, no se confunde «correo verificado» con «alta completa».
- Reutilizar el código de Allauth, sin crear otro sistema paralelo. Revisar la regla de unicidad para mayúsculas y espacios, el NIF y la concurrencia. No asignar una ficha antigua automáticamente por coincidencia de correo o NIF.
- Antes de implementar quedan decisiones de expiración y tratamiento de fichas abandonadas. No se hizo ninguna migración ni se abrió el registro público para esta spec.

### 7.2 Conservar el orden al paginar Reservas

Elegimos una regla pequeña, distinta de cómo se guarda una reserva: esta comprueba **cómo se recorre el listado**. Está basada en ReservaListView (cinco por página), OrderingMixin (ID ascendente o descendente) y la plantilla común de paginación.

1. Abrir la lista de Reservas con una cuenta autorizada y al menos seis reservas de prueba. No tocar datos reales; si no hay dos páginas en el entorno de pruebas, dejarlo anotado.
2. Añadir a la URL del listado ?ordering=desc. Anotar los primeros IDs, pulsar «Siguiente» y comprobar que el enlace conserva ordering=desc. Pulsar «Anterior» y comprobar que vuelve a los mismos resultados si los datos no cambiaron.
3. Repetir con ?ordering=asc. Después probar ?ordering=otro: debe cargar en el orden predeterminado, y el enlace siguiente no debe transportar ese valor.
4. Guardar lo observado. Si hay que hacer captura, que muestre la URL y los IDs relevantes; no reconstruir la imagen.

Esta prueba no exige ampliar la interfaz ni añadir tests automáticos. Quedó escrita para ejecutarla después; no está marcada como pasada.

## 8. Qué hace el agente y qué reviso yo

El agente puede redactar los archivos, proponer un plan, ejecutar tareas autorizadas y poner [x] en tasks.md. No debe confundir un documento correcto con una prueba funcional aprobada. Si una orden falla, debe indicar el motivo y dejar la casilla abierta.

Ejemplo de encargo para continuar:

> Lee spec.md, plan.md y tasks.md de specs/speckit/conservar-orden-reservas. Antes de tocar nada, explica qué comprobarías y en qué entorno. No cambies código, datos ni Git. No marques una prueba si no tienes un resultado real.

Para guardar evidencia, anotar fecha de la prueba, entorno, datos de prueba, resultado esperado, resultado real y si se pudo repetir. En OpenSpec, esa fecha es independiente de la fecha en la carpeta archive/; con Git, el historial tiene además la fecha de cada commit.

## 9. Comparativa para explicar al profesor

| Pregunta | OpenSpec | Spec Kit |
|---|---|---|
| ¿Cómo empieza? | Con un cambio y una propuesta. | Con una funcionalidad y su comportamiento esperado. |
| ¿Qué documentos uso aquí? | proposal.md, design.md, tasks.md y spec.md del cambio. | spec.md, plan.md y tasks.md por funcionalidad. |
| ¿Qué pasa al cerrar? | Queda el historial del cambio y se actualiza la regla vigente. | Las tres piezas pueden mantenerse juntas y versionadas; no se aplica un delta mediante archive. |
| ¿Sirve para cambios sobre algo existente? | Sí: reservas y cobros reutilizan lógica existente. | Sí: la paginación comprueba una regla existente, y el alta de cliente plantea una futura. |
| ¿La herramienta garantiza que Django funciona? | No; la validación estricta comprueba los documentos. | No; hay que ejecutar y revisar los escenarios definidos. |

**Ejemplo de explicación oral, para adaptar:** «Con OpenSpec separo el cambio que estoy haciendo de la regla que queda en el proyecto. Con Spec Kit dejo la funcionalidad explicada desde lo que ve el usuario hasta el plan y las tareas. En ambos casos necesito comprobarlo antes de decir que está hecho».

## 10. Checklist para la entrega

- [ ] Revisar las dos specs de OpenSpec y ejecutar las comprobaciones acordadas. Marcar solo las realizadas.
- [ ] Archivar cada cambio cerrado y preparar su copia de entrega en specs/openspec/.
- [ ] Revisar las dos fichas de specs/speckit/. Identificar qué se ha comprobado y qué queda como funcionalidad futura.
- [ ] Crear specs/README.md con enlaces a las cuatro carpetas y una comparación personal de lo que resultó más útil o más claro en cada herramienta.
- [ ] Revisar el historial progresivo que pide la práctica. Si se preparan commits, añadir solo rutas revisadas y comprobar el contenido de cada commit; no usar git add . con trabajo ajeno ya preparado.
- [ ] Confirmar rama y remoto antes de cualquier push. Verificar en GitHub que se ven las cuatro fichas, el índice y el historial cuando se suban con autorización.
- [ ] No incluir .env, la base de desarrollo, credenciales ni datos personales de pruebas en la entrega.

Comprobaciones Git que **solo leen**:

~~~powershell
git status --short --branch
git diff --cached --name-status
~~~

La primera muestra el estado general; la segunda enumera lo que **ya está preparado** para un commit. Si aparece dev-services, un commit normal podría incluirlo aunque lo último que hayas hecho sea documentación. No vacíes el índice ni hagas commit o push sin acordar el alcance.

## 11. Referencias y archivos para retomar

- [CLI de OpenSpec, documentación oficial](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md).
- [Inicio rápido de GitHub Spec Kit](https://github.github.com/spec-kit/quickstart).
- [Instalación de Spec Kit](https://github.github.io/spec-kit/installation.html) y [modo sin integración de agente](https://github.github.io/spec-kit/integrations/none.html).
- [Selección de la funcionalidad y variables de entorno](https://github.github.io/spec-kit/env-vars.html).
- Contexto original del proyecto: CONTEXTO_PROYECTO.md (local) y CONTEXTO_PENDIENTE.md (alta de cliente).
- Archivos de referencia en Django: core/services.py, core/views.py, billing/forms.py, billing/mixins.py, usuarios/models.py y templates/common/pagination.html.
