# Contexto pendiente del proyecto

## Alta de cliente después de verificar el correo

### Decisión acordada

El registro público recogerá los datos necesarios para crear tanto el usuario como el cliente:

- nombre;
- apellidos;
- NIF;
- correo electrónico;
- teléfono;
- contraseña.

Al enviar el formulario se creará `MyUser`, pero todavía no se generará el registro definitivo de `Cliente`. Los datos personales se conservarán temporalmente hasta que la persona valide su correo.

Después de validar el correo:

1. se comprobará que el usuario y los datos pendientes continúan siendo válidos;
2. se creará `Cliente` y se vinculará mediante una relación uno a uno con `MyUser`;
3. la creación y la eliminación de los datos temporales se harán dentro de `transaction.atomic()`;
4. si alguna operación falla, no se guardará un cliente incompleto;
5. el usuario quedará habilitado para acceder como cliente.

Los superusuarios y los usuarios administradores no generarán automáticamente un cliente, porque el comando `createsuperuser` no solicita los datos obligatorios del modelo `Cliente`.

### Implementación prevista

- Modelo temporal, con nombre provisional `ClientePendiente`, relacionado con `MyUser`.
- Relación `OneToOneField` entre `Cliente` y el modelo configurado en `AUTH_USER_MODEL`.
- Formulario de registro personalizado integrado con Django Allauth.
- Verificación obligatoria del correo.
- Acción posterior a la confirmación que cree el cliente definitivo.
- Control de correos y NIF duplicados.
- Tratamiento de registros pendientes caducados o abandonados.
- Comprobaciones manuales del registro, envío, código o enlace, confirmación y posterior acceso.

### Código de verificación

Juan prefiere que la validación se realice introduciendo un código recibido por correo, en lugar de depender únicamente de un enlace.

**Contrastado durante UD5.4:** Django Allauth 65.23.0 soporta directamente la
verificación de correo mediante código con
`ACCOUNT_EMAIL_VERIFICATION_BY_CODE_ENABLED`. También dispone de opciones
oficiales para caducidad, máximo de intentos y reenvío. No será necesario crear
un sistema de códigos independiente, pero sigue pendiente integrarlo con
`ClientePendiente` y comprobar el flujo completo.

No se implementará esta ampliación durante la creación inicial de `MyUser`. Se retomará después de completar la autenticación básica y al trabajar UD5.4 y UD5.5.

### Infraestructura ya disponible

- Django Allauth 65.23.0 instalado y configurado para iniciar sesión por correo.
- Registro público desactivado hasta implementar los datos de cliente.
- Gmail SMTP configurado mediante variables privadas de `.env`.
- Correo de prueba recibido correctamente.
- Recuperación de contraseña de Allauth genera y envía un enlace válido.

### Estimación separada

- Con la verificación estándar de Allauth mediante enlace: entre 2 y 3 horas.
- Con código soportado directamente por la versión instalada de Allauth: entre 3 y 4 horas.
- Con un sistema de códigos propio: entre 5 y 8 horas, por la caducidad, los intentos, el reenvío y la seguridad.

Estas estimaciones corresponden a la ampliación completa, incluidas explicación, integración y comprobaciones manuales. No forman parte de la estimación inicial de 3–4 horas para completar las actividades obligatorias de UD5.
