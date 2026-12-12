# Plan técnico: alta de cliente con correo verificado

**Especificación:** [spec.md](spec.md)  
**Estado:** plan futuro; sin código ni migraciones ejecutados.

## Summary

Reutilizar Django Allauth para el código de correo y separar la autenticación de la creación del perfil comercial. El registro público conservará temporalmente los datos de cliente. La finalización, no el simple alta de usuario, creará el Cliente vinculado y habilitará el acceso.

## Technical Context

- `usuarios/models.py`: `MyUser` se autentica por correo y declara correo único. Su gestor normaliza sobre todo el dominio y puede activar cuentas, por lo que `is_active` no demuestra que exista un cliente verificado.
- `billing/models.py`: `Cliente` ya declara únicos NIF y correo. El teléfono tiene validador, admite vacío en el modelo y se exigirá en el registro público. No existe aún el vínculo de Cliente a MyUser.
- `reservas/`: revisar configuración y puntos de entrada a las reservas. Según el contexto, Allauth 65.23.0 está instalado, el alta pública está desactivada y hay envío SMTP configurado.
- Pruebas: cliente de pruebas Django, base de pruebas y backend de correo en memoria; ninguna prueba requiere SMTP real ni reservas reales. Verificar restricciones y concurrencia también con el mismo motor que se vaya a usar en despliegue.

## Decisiones de diseño

1. **Registro público.** Formulario integrado con Allauth. Validar datos y contraseñas en el servidor; guardar la contraseña solo mediante el sistema de autenticación de Django. Crear la cuenta y una única ficha `ClientePendiente` de forma coherente. No reutilizar el gestor genérico como disparador universal de altas.
2. **Confirmación.** Reutilizar la opción de Allauth para código (`ACCOUNT_EMAIL_VERIFICATION_BY_CODE_ENABLED`) y exigir verificación. Confirmar en la versión instalada el punto de integración que recibe una verificación real para ese usuario y ese correo. No duplicar el sistema de códigos ni convertir un reenvío en otra alta.
3. **Finalización.** Servicio de negocio que vuelva a comprobar el correo verificado, la ficha pendiente y las restricciones. En `transaction.atomic()`, coordinar la operación sobre la cuenta y su ficha, crear el Cliente con relación `OneToOneField` a `AUTH_USER_MODEL` y retirar la ficha temporal. Si Allauth ya confirmó el correo pero falla este servicio, distinguir «correo confirmado» de «alta completada» para mantener el bloqueo y permitir una finalización controlada.
4. **Integridad.** Definir una normalización común de correo (espacios exteriores y comparación sin distinguir mayúsculas) y NIF. Mantener el rechazo en formulario y respaldarlo con restricciones de base y una estrategia transaccional para las reservas de identidad durante el estado pendiente. Una consulta previa por sí sola no protege dos peticiones a la vez. Ante un conflicto, no enlazar registros automáticamente.
5. **Datos históricos.** Auditar duplicados por normalización y fichas existentes antes de crear restricciones nuevas. Proponer una relación inicialmente opcional para fichas antiguas, única si está informada. No fusionar, reasignar ni borrar clientes como parte de esta especificación.
6. **Acceso.** Comprobar del lado del servidor que el acceso de cliente requiere verificación y perfil vinculado. Mantener independientes los permisos administrativos. No abrir el registro público hasta tener verificado el flujo completo.

## Decisiones pendientes antes de implementar

- Fijar caducidad, reenvíos e intentos siguiendo la configuración de Allauth y un plazo distinto para conservar los datos de altas abandonadas.
- Definir qué hacer al caducar una ficha: reanudar, liberar la reserva de NIF o eliminar la cuenta incompleta bajo una política revisada. No borrar datos por defecto.
- Comprobar tipos de NIF aceptados y cómo se resolverán las colisiones con fichas históricas. No aceptar una simple coincidencia de NIF como prueba de identidad.

## Project Structure

- `usuarios/`: formulario, adaptador o integración de registro, datos pendientes y pruebas de cuenta/verificación.
- `billing/`: relación con Cliente y pruebas de integridad del perfil.
- `reservas/` y las vistas de reserva: configurar Allauth y comprobar la barrera de acceso donde corresponda.
- La ubicación definitiva de los archivos nuevos se decidirá tras revisar los puntos de entrada existentes.

## Verificación y salida segura

Demostrar alta correcta, datos inválidos, códigos incorrectos/caducados, reenvío, colisiones de correo/NIF, repetición y concurrencia, caída de la finalización y alta administrativa. Aplicar primero cualquier migración en el entorno de pruebas; registrar resultados reales y revisar antes de habilitar el registro. No guardar en evidencias contraseñas, códigos, NIF reales ni valores de SMTP.
