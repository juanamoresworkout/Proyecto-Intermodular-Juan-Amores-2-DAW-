# Conservar el orden al pasar de página en Reservas

**Estado:** borrador de verificación.  
**Contexto:** la UD4 ya tiene un listado de reservas paginado. Quiero comprobar que no cambia el orden cuando pulso «Siguiente» o «Anterior».

## User Scenarios & Testing

**Historia (P1):** Como usuario que consulta las reservas, quiero mantener el orden elegido al pasar de página para no perder la posición en la lista.

1. **Dado** un listado con más de cinco reservas ordenado por ID descendente, **cuando** pulso «Siguiente» y luego «Anterior», **entonces** se conserva el orden descendente y al volver veo los mismos elementos, si los datos no han cambiado.
2. **Dado** el mismo listado con orden ascendente, **cuando** paso a la página siguiente, **entonces** se mantiene el orden ascendente.
3. **Dado** un valor de orden no reconocido, **cuando** abro el listado, **entonces** carga con su orden predeterminado y no arrastra el valor incorrecto en los enlaces de página.

## Requirements

- **FR-01:** conservar `ordering=asc` y `ordering=desc` al navegar.
- **FR-02:** ignorar otros valores de orden sin mostrar un error.
- **Fuera de alcance:** cambiar los datos, el orden predeterminado o las reglas de alta de reservas.

## Success Criteria

- **SC-01:** en la comprobación manual se conserva el orden válido en la URL y en los IDs que se muestran. El valor inválido no aparece en el enlace siguiente.
