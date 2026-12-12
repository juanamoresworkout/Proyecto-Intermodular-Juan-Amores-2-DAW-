## Why

Una factura puede cobrarse en varios pagos. Si el cliente paga solo una parte, la factura queda incompleta: todavía hay saldo pendiente. Necesitamos especificar cómo se registra cada cobro y evitar que el acumulado supere el total de la factura.

## What Changes

- Definir cuándo una factura de importe positivo está sin cobrar, parcialmente cobrada o cobrada por completo.
- Documentar el alta y la edición de cobros: importe mayor que cero y acumulado no superior al total facturado.
- Preparar escenarios para comprobar las reglas del módulo Billing que ya existen.
- No se añaden campos de estado, filtros de facturas ni cambios de interfaz. Los estados de esta propuesta describen el saldo, no estados guardados en la base de datos.

## Capabilities

### New Capabilities
- `cobro-parcial`: registra cobros parciales de una factura y limita el acumulado al total facturado.

### Modified Capabilities
- Ninguna.

## Impact

Afecta a la documentación del módulo `billing`: los modelos `Factura` y `Cobro`, el formulario y las vistas de alta y edición. Esta propuesta no modifica código, migraciones ni datos.
