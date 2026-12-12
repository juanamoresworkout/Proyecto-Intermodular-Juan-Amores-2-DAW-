## Context

`Factura.total` y `Cobro.importe` son campos decimales con dos posiciones. Cada cobro pertenece a una factura, que puede tener varios cobros asociados. No hay un campo de estado de cobro en el modelo de factura.

## Goals / Non-Goals

**Objetivo:** comprobar que la aplicación permite pagar por partes y no acepta cobros inválidos ni superiores al saldo disponible.
**Fuera de alcance:** listado o filtro de facturas pendientes, indicador visual, pasarelas, devoluciones, cambios al total de una factura ya emitida y escrituras concurrentes.

## Decisions

1. **Importe positivo en el formulario.** `CobroForm.clean_importe` rechaza cero y los importes negativos en alta y edición.
2. **Límite acumulado en ambas vistas.** `CobroMixin.form_valid` suma los cobros existentes de la factura de destino, excluyendo el identificador del cobro en edición. Si el importe propuesto más esa suma supera `Factura.total`, se muestra un error y no se guarda. Llegar exactamente al total sí se permite.
3. **Saldo derivado, no guardado.** Saldo = total facturado − suma de cobros guardados. Para una factura de importe positivo: sin cobros está sin cobrar; con suma positiva inferior al total está parcialmente cobrada; con suma igual al total está cobrada por completo. Esto no exige que la interfaz muestre esas etiquetas.
4. **Pruebas por la entrada real.** La comprobación de sobrecobro vive en las vistas, no en el modelo. Probar alta y edición mediante sus formularios, y verificar qué queda guardado tras cada petición.

## Risks / Trade-offs

- [La validación de estas vistas no garantiza integridad en todos los canales de escritura] → No extender la conclusión al administrador, accesos directos al modelo ni cobros simultáneos.
- [Al editar, el cobro podría sumarse dos veces] → Comprobar un cambio que deja el total exacto y otro que supera el saldo por un céntimo.
