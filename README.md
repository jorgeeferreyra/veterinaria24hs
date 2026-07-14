# Veterinaria 24 hs

Espacio de trabajo para evaluar la apertura de una veterinaria 24 hs. El objetivo es ordenar informacion de negocio, operacion, finanzas, roles societarios y riesgos antes de hablar de inversion, porcentajes o compromisos.

Este repositorio no contiene codigo de una aplicacion. Contiene documentos de analisis, material fuente y copias convertidas a formatos faciles de leer y editar con agentes de IA.

## Estado Actual

El proyecto esta en etapa de evaluacion. La oportunidad combina experiencia veterinaria familiar, conocimiento operativo de una veterinaria 24 hs y la posibilidad de abrir una unidad con urgencias, internacion, farmacia, estudios y servicios complementarios.

La posicion esperada de Jorge E. Ferreyra seria aportar capital, ordenar la estructura administrativa, coordinar aspectos legales y contables, colaborar con la organizacion societaria y hacer seguimiento financiero. Lautaro Ferreyra aportaria capital, direccion medica y operacion (socio operador e inversor). Jorge A. Ferreyra podria aportar experiencia, criterio comercial y red profesional, pero su rol formal todavia debe definirse.

Antes de avanzar, siguen pendientes puntos centrales: capital inicial y cuanto aporta cada inversor (Jorge E. y Lautaro), caja para sostener 6 a 12 meses, punto de equilibrio, dedicacion real de Lautaro, rol de Jorge A., manejo de caja, sistema de gestion, contratacion de personal, reglas ante nuevos aportes de dinero, salida de socios y reparto de utilidades.

## Estructura

- `docs/`: documentos formales en `.docx` y planilla financiera en `.xlsx`. Es la carpeta de referencia para compartir con socios, abogado o contador.
- `fuentes/`: material crudo o historico, como chats, audios y transcripciones. Sirve para consultar origen de datos, no para editar decisiones finales.
- `docs_raw/`: versiones generadas en `.md` y `.csv` para lectura y edicion asistida por IA.
- `scripts/`: herramientas para regenerar `docs_raw/` y, cuando corresponda, volver de Markdown a `.docx`.

## Documentos Principales

- `docs/01 - Resumen del proyecto - Veterinaria 24hs.docx`: contexto, oportunidad, roles potenciales, hipotesis iniciales y proximos pasos.
- `docs/02 - Modelo de negocio y operación.docx`: servicios, equipo humano, turnos, diferencial competitivo, riesgos operativos e informacion pendiente.
- `docs/03 - Números y proyección financiera.docx`: logica financiera, inversion inicial, costos fijos, ingresos, punto de equilibrio y escenarios.
- `docs/04 - Acuerdo de socios - temas a definir.docx`: socios formales, aportes, alternativas de estructura, roles, aprobaciones, caja y salida.
- `docs/05 - Preguntas abiertas y red flags.docx`: preguntas criticas, alertas y condiciones minimas antes de invertir.
- `docs/06 - Estado definido vs pendiente.docx`: tablero de temas clave con estado Definido / Parcial / Pendiente (que hay y que falta).
- `docs/Modelo financiero - Veterinaria 24hs.xlsx`: planilla editable para supuestos, inversion inicial, costos, ingresos, flujo, escenarios y break-even.

## Flujo de Trabajo

Para actualizar las copias legibles por IA despues de modificar los archivos originales:

```bash
./scripts/docx_to_md.sh
./scripts/xlsx_to_csv.py
```

Para regenerar los `.docx` formales despues de editar Markdown en `docs_raw/docs/`:

```bash
./scripts/md_to_docx.sh
```

La planilla `docs/Modelo financiero - Veterinaria 24hs.xlsx` sigue siendo la fuente de verdad para calculos. Los CSV dentro de `docs_raw/docs/Modelo financiero - Veterinaria 24hs/` son una exportacion de lectura.

## Proximos Pasos

1. Validar con Lautaro / Jorge A. los datos ya volcados desde fuentes (hipotesis en docs 02-05 y planilla; ver `fuentes/REGISTRO_IMPACTO.md`).
2. Completar headcount, ingresos, rubros sin monto y break-even en la planilla.
3. Definir rol formal de Jorge A. y dedicacion cuantificada de Lautaro.
4. Cerrar reglas societarias basicas pendientes (doc 04).
5. Consultar abogado y contador con la documentacion ordenada antes de comprometer dinero.

## Criterio de Decision

No avanzar solo por entusiasmo o experiencia general del rubro. La decision deberia tomarse cuando existan numeros minimos: inversion inicial, costos fijos, proyeccion de ingresos, punto de equilibrio, caja acumulada, escenarios y reglas societarias basicas.
