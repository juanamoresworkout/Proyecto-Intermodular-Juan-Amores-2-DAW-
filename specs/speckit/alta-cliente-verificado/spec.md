# Especificación: alta de cliente con correo verificado

**Estado:** borrador para implementación futura  
**Fuente:** [CONTEXTO_PENDIENTE.md](../../../CONTEXTO_PENDIENTE.md), apartado «Alta de cliente después de verificar el correo».

## User Scenarios & Testing

### US1 · Registrarme y verificar el correo (P1)

Como persona que quiere reservar, quiero crear mi cuenta y verificar mi correo para disponer de un perfil de cliente con mis datos correctos.

1. **Dado** un formulario público válido con nombre, apellidos, NIF, correo, teléfono y contraseña, **cuando** envío el registro, **entonces** se guardan una cuenta pendiente de completar y sus datos temporales, se inicia el envío del código y todavía no existe un Cliente definitivo ni puedo reservar como tal.
2. **Dada** una cuenta pendiente con datos válidos, **cuando** confirmo el código correcto de su correo, **entonces** se crea exactamente un Cliente vinculado a esa cuenta, se retiran los datos temporales y puedo acceder como cliente.
3. **Dado** un formulario con un campo obligatorio vacío, un correo mal formado, un NIF o teléfono inválido, o una contraseña que incumple las reglas vigentes, **cuando** intento enviarlo, **entonces** se muestran errores de validación y no se inicia un alta para esos datos.

### US2 · Evitar cuentas y clientes duplicados (P1)

Como responsable del sistema, quiero que cada correo público y cada NIF identifiquen un único registro, aun si el formulario se envía dos veces.

1. **Dado** un correo registrado, **cuando** se intenta otra alta con ese mismo correo, también cambiando mayúsculas o añadiendo espacios exteriores, **entonces** no se crea una segunda cuenta ni un segundo cliente.
2. **Dado** un NIF ya asociado a un cliente o a un alta pendiente vigente, **cuando** se intenta registrar con otro correo, **entonces** no se crea una segunda alta para ese NIF ni se vincula automáticamente el cliente anterior.
3. **Dada** una confirmación ya completada, **cuando** llega un reintento o se procesa otra confirmación a la vez, **entonces** se conserva un solo cliente para esa cuenta.

### US3 · Recuperar un alta incompleta sin dejar datos inconsistentes (P2)

Como persona con el alta pendiente, quiero poder continuar tras un código caducado o un error temporal sin tener que crear otra cuenta.

1. **Dado** un código incorrecto, caducado o correspondiente a otro correo, **cuando** intento confirmarlo, **entonces** no se crea un Cliente ni se habilita el acceso de cliente. El reenvío permitido conserva la misma alta pendiente.
2. **Dada** una confirmación válida para la que falla la creación del cliente o la retirada del registro temporal, **cuando** se completa la petición, **entonces** no se guarda un Cliente a medias, no se habilita el acceso y la finalización puede reintentarse de forma controlada.
3. **Dada** una cuenta administrativa creada fuera del registro público, **cuando** se guarda, **entonces** no se genera un Cliente automáticamente.

### Casos límite

- Reenvíos, reintentos y dos confirmaciones simultáneas; la misma cuenta no puede terminar con dos clientes.
- Conflicto con un cliente antiguo cuyo correo o NIF coincide. No se asigna su ficha ni sus reservas a la nueva cuenta de forma automática.
- Registro abandonado: distinguir la caducidad de un código de la caducidad de los datos temporales. Antes de programar la limpieza se acordará el plazo y qué hacer con la cuenta pendiente.

## Requirements

- **FR-001.** El registro público exige nombre, apellidos, NIF, correo, teléfono y contraseña válidos en el servidor. Que el teléfono sea opcional en otros formularios no elimina el requisito de este registro.
- **FR-002.** Antes de comprobar el correo solo existen la cuenta y sus datos pendientes. La contraseña nunca se copia como texto a los datos temporales.
- **FR-003.** La confirmación del correo se hace con un código. Aplican caducidad, límite de intentos y reenvío; la validez del código no sustituye la validación del resto de los datos.
- **FR-004.** Con correo confirmado y datos todavía válidos, se crea un único Cliente por cuenta pública y se elimina su ficha temporal. Solo entonces se concede acceso de cliente.
- **FR-005.** Correos y NIF duplicados se rechazan con una respuesta usable. La validación no depende solo del navegador; debe resistir solicitudes simultáneas.
- **FR-006.** Si falla la finalización no queda un perfil parcial. Repetir una confirmación completada no crea duplicados.
- **FR-007.** Las altas administrativas y `createsuperuser` no crean perfiles de cliente.

### Entidades

- **Cuenta:** identidad de acceso por correo.
- **Alta pendiente:** datos personales necesarios para completar el perfil tras confirmar.
- **Cliente:** perfil definitivo vinculado uno a uno a la cuenta pública.

## Success Criteria

- **SC-001.** Alta válida: antes de confirmar hay una cuenta y cero clientes vinculados; después hay un cliente y cero fichas temporales para esa cuenta.
- **SC-002.** Alta inválida, código no válido, colisión de correo o NIF y fallo de finalización: cero clientes nuevos en cada caso.
- **SC-003.** Dos envíos o dos finalizaciones concurrentes no acaban con correos/NIF repetidos ni más de un cliente por cuenta.
- **SC-004.** Las pruebas confirman que el acceso de cliente está bloqueado antes de finalizar y funciona después, sin cambiar el alta administrativa.

## Supuestos y alcance

No se construirá todavía la pantalla «Mis citas», no se migrarán fichas antiguas por coincidencia automática y no se cambiarán las reglas de disponibilidad de reservas. Esta especificación no describe una función ya implementada.
