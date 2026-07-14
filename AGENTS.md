# AGENTS.md

Instrucciones para agentes de IA que trabajen en esta carpeta.

## Idioma

Trabajar siempre en español. Las respuestas al usuario, los documentos y las propuestas de cambios deben mantenerse en español, salvo que el usuario pida explicitamente otro idioma.

## Naturaleza del Proyecto

Este espacio no es un repositorio de software. Es una carpeta de analisis de negocio para evaluar la apertura de una veterinaria 24 hs.

El objetivo principal es ordenar informacion, no tomar decisiones por el usuario. Antes de completar datos sensibles o definitivos, pedir confirmacion.

## Estructura de Carpetas

- `docs/`: documentos formales y planilla financiera. Es la fuente de verdad para compartir con socios, abogado o contador.
- `fuentes/`: material crudo o historico, como chats, audios y transcripciones. No editar salvo pedido explicito.
- `docs_raw/`: copias generadas en Markdown y CSV para lectura y edicion asistida por IA.
- `scripts/`: scripts de conversion entre formatos.

## Flujo de Trabajo con Documentos

Para leer o editar contenido de documentos formales, trabajar sobre `docs_raw/docs/*.md`.

Despues de modificar documentos `.docx` originales, regenerar Markdown:

```bash
./scripts/docx_to_md.sh
```

Despues de modificar Markdown en `docs_raw/docs/`, regenerar los `.docx` formales:

```bash
./scripts/md_to_docx.sh
```

Despues de modificar `docs/Modelo financiero - Veterinaria 24hs.xlsx` manualmente, regenerar los CSV:

```bash
./scripts/xlsx_to_csv.py
```

No editar directamente archivos `.docx` o `.xlsx` desde el agente salvo que el usuario lo pida con claridad y se use una herramienta adecuada. En general, editar Markdown y regenerar.

## Reglas de Fuente de Verdad

- Los `.docx` en `docs/` son la fuente formal para documentos narrativos.
- El `.xlsx` en `docs/` es la fuente de verdad para calculos financieros.
- Los `.csv` en `docs_raw/docs/Modelo financiero - Veterinaria 24hs/` son solo exportaciones de lectura.
- `fuentes/` sirve para verificar origen de informacion, pero no reemplaza las decisiones documentadas en `docs/`.

## Impacto de Fuentes

Antes de volcar material de `fuentes/` o `docs_raw/fuentes/` a documentos formales:

1. Leer `fuentes/REGISTRO_IMPACTO.md`.
2. Si la fuente esta en estado `IMPACTADA`, no volver a cargarla salvo pedido explicito del usuario o que la fuente se haya actualizado de forma material.
3. Tras un impacto nuevo o reimpacto autorizado: registrar archivo, fecha, documentos destino y estado en `fuentes/REGISTRO_IMPACTO.md`.
4. No renombrar ni alterar el contenido crudo de las fuentes al marcarlas; el registro es la lista de control.
5. Al impactar, tratar los datos como hipotesis atribuidas a fuente (no como decisiones cerradas) y no inventar lo que la fuente no trae.

## No Inventar Datos

No completar ni asumir sin confirmacion explicita del usuario:

- Cifras financieras.
- Porcentajes societarios.
- Aportes de capital.
- Sueldos, honorarios o retiros.
- Dedicacion horaria de socios.
- Roles formales.
- Reglas de aprobacion.
- Condiciones de salida.
- Decisiones marcadas como `Pendiente`.

Si falta informacion, mantener el estado como `Pendiente` y registrar la pregunta.

## Criterios de Edicion

- Mantener cambios pequeños y trazables.
- Preservar el tono profesional, claro y prudente.
- Separar hechos, hipotesis y decisiones pendientes.
- No convertir intuiciones en afirmaciones.
- No borrar red flags sin una justificacion confirmada.
- No mezclar material fuente con documentos finales sin indicar de donde surge.

## Datos Sensibles

La carpeta contiene informacion familiar, financiera y societaria privada. No exponer datos fuera del contexto del proyecto. No resumir informacion sensible para terceros si el usuario no lo pidio.

## Principios de Trabajo

Aplicar KISS, DRY y SRP:

- KISS: preferir el camino mas simple que mantenga los documentos ordenados.
- DRY: evitar duplicar reglas o datos; enlazar o referenciar cuando corresponda.
- SRP: cada documento debe tener un proposito claro; no mezclar finanzas, sociedad y operacion si ya existen documentos separados para eso.

## Comandos Utiles

Actualizar todos los documentos legibles por IA:

```bash
./scripts/docx_to_md.sh
./scripts/xlsx_to_csv.py
```

Regenerar documentos formales desde Markdown:

```bash
./scripts/md_to_docx.sh
```
