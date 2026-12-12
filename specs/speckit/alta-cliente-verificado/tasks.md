# Tareas: alta de cliente con correo verificado

**Referencias:** [spec.md](spec.md) · [plan.md](plan.md)  
**Estado:** todas las tareas quedan pendientes hasta que se ejecuten y comprueben.

## Fase 1 · Preparar y decidir

- [ ] T001 Confirmar el flujo de registro actual y el punto fiable posterior a la verificación de Allauth en `usuarios/` y `reservas/`.
- [ ] T002 Acordar tipos de NIF, normalización, plazos de expiración/retención y política de reanudación; anotar las decisiones en el plan.
- [ ] T003 Auditar colisiones de correo y NIF ya existentes sin modificar datos; definir cómo se comprobarán las restricciones en una base de pruebas.

## Fase 2 · US1: registrar y verificar

- [ ] T004 Escribir pruebas del registro público válido e inválido y del bloqueo de reserva antes de completar el alta.
- [ ] T005 Preparar el formulario que comprueba todos los campos y el registro coherente de cuenta más ficha pendiente, sin contraseña en claro.
- [ ] T006 Configurar la verificación obligatoria por código de Allauth y comprobar el flujo con el correo de pruebas.
- [ ] T007 Añadir la relación uno a uno prevista en `billing/`, con compatibilidad para fichas antiguas, y comprobar la migración en pruebas.
- [ ] T008 Integrar el servicio de finalización: confirmar los datos, crear un Cliente, retirar la ficha y habilitar acceso de cliente únicamente tras éxito.
- [ ] T009 Ejecutar las pruebas de alta y verificar el estado antes y después de un código correcto; registrar la salida real.

## Fase 3 · US2: duplicados y concurrencia

- [ ] T010 Escribir casos de correo repetido con mayúsculas/espacios, NIF repetido en ficha pendiente o existente y colisión con un cliente antiguo.
- [ ] T011 Aplicar la normalización y las garantías de integridad acordadas en formulario, transacción y base de datos.
- [ ] T012 Probar reintentos y dos solicitudes simultáneas en el motor objetivo; comprobar que no quedan dos cuentas para un correo ni dos clientes por cuenta o NIF.

## Fase 4 · US3: fallos, recuperación y cierre

- [ ] T013 Probar código inválido o caducado, reenvío y fallo durante la finalización; verificar que no queda un cliente incompleto ni se concede acceso.
- [ ] T014 Implementar y comprobar la recuperación o limpieza de registros abandonados conforme a la política acordada, sin borrar cuentas válidas.
- [ ] T015 Comprobar que `createsuperuser` y las altas administrativas conservan su comportamiento y no crean Clientes.
- [ ] T016 Ejecutar y documentar las pruebas del módulo y un recorrido manual en un entorno de prueba. Guardar comandos, salidas y casos pendientes sin datos personales.
- [ ] T017 Revisar el resultado con el responsable del proyecto antes de habilitar el registro público.
