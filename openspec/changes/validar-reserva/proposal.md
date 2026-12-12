## Why

En el Proyecto Intermodular, una reserva ocupa tiempo en la agenda de un peluquero. Si la cita no cabe en su horario o coincide con otra no cancelada, no debe poder guardarse. El proyecto ya contiene lógica de validación; este cambio deja por escrito lo que debe hacer y cómo comprobarlo.

## What Changes

- Especificar cómo se calculan la duración, el precio y la hora final a partir de los servicios elegidos.
- Documentar qué se acepta al crear o editar una cita: horario ordinario, excepciones por fecha, citas contiguas y huecos liberados por cancelación.
- Definir pruebas de aceptación y de rechazo antes de decidir si hay que modificar Django.
- Fuera de alcance: cambios de interfaz, pagos, migraciones y garantías frente a peticiones simultáneas.

## Capabilities

### New Capabilities
- `reserva-sin-solapamientos`: valida el intervalo completo de una reserva y evita que se cruce con otra no cancelada del mismo peluquero.

### Modified Capabilities
- Ninguna.

## Impact

La referencia es `core/services.py` y la comprobación cubre los flujos de alta y edición. Redactar esta propuesta no modifica Django ni acredita que se hayan ejecutado pruebas.
