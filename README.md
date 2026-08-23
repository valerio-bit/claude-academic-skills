# Claude Academic Skills

Skills para [Claude Code](https://claude.com/claude-code) orientadas a escritura
académica en **español e inglés**: parafraseo genuino, traducción de investigación
y edición de documentos sin perder datos.

Nacieron de trabajo real sobre tesis y artículos —revisiones bibliométricas,
ensayos de maestría, envíos a revistas indexadas— y recogen tanto la metodología
de reescritura como las trampas técnicas de editar `.docx` sin romperlos.

> **Reescritura genuina, no evasión de detectores.** Estas skills nunca alteran
> datos, cifras, citas ni etiquetas de figuras. Lee [`INTEGRIDAD.md`](INTEGRIDAD.md).

## Las tres skills

### `parafraseo-academico`
Reescribe prosa académica para que suene natural, conservando de forma estricta
citas, cifras y terminología.

- **12 patrones de escritura artificial propios del español académico** que las
  guías en inglés no cubren: cadenas de rayas (—), andamiaje "En primer lugar…",
  fórmulas de locutor ("Cabe señalar"), gerundios apilados, nominalización.
- Metodología de **4 variantes**: 2 parafraseadas con registros distintos y
  2 ampliadas desde ángulos argumentales distintos.
- Calibración de registro según destino (tesis, artículo, informe, divulgación).
- Lista de verificación obligatoria antes de entregar.

### `traduccion-investigacion`
Traduce ES ↔ EN conservando el valor epistémico del texto.

- **Tabla de equivalencias de hedging**: `sugiere` → `suggests`, nunca
  `demonstrates`. Nunca subir ni bajar la fuerza de una afirmación.
- **Falsos amigos académicos**: `actualmente` ≠ *actually*, `realizar` ≠ *realize*,
  `sensible` ≠ *sensible*, `eventualmente` ≠ *eventually*.
- Conversión de separador decimal (`22,24 %` → `22.24%`), el error más frecuente.
- Convenciones APA 7 bilingües (`y` / `and` / `&`), traducción de abstracts.
- Plantillas de declaración de uso de IA en ambos idiomas.

### `integridad-documental`
Edita `.docx` sin re-maquetar y comprueba que no se perdió nada.

- Edición **a nivel de run** con `python-docx` para conservar el formato.
- Las cuatro causas reales del error *"el archivo parece estar dañado"* al usar
  una plantilla ajena como base: ids `wp:docPr` duplicados, `Default` de SVG
  perdido, relaciones de imagen huérfanas y orden del `sectPr`.
- **Citas APA nativas de Word** por automatización COM, con los switches del campo
  `CITATION` verificados empíricamente (incluido el bug de `\n` que inserta el
  título en vez del año).
- Aviso documentado: **Word solo trae APA 6**, no APA 7. Qué convertir y qué dejar
  como texto para que el resultado sea correcto.

## Instalación

En Claude Code:

```
/plugin marketplace add valerio-bit/claude-academic-skills
```

```
/plugin install claude-academic-skills
```

Instalación manual (cualquier cliente compatible con skills):

```bash
git clone https://github.com/valerio-bit/claude-academic-skills.git
cp -r claude-academic-skills/skills/* ~/.claude/skills/
```

## Uso

Las skills se activan solas cuando la tarea encaja. También puedes invocarlas:

```
/parafrasear            # reescribe el texto que le pases
/traducir-investigacion # traduce ES <-> EN
/verificar-integridad   # comprueba un .docx editado
```

Ejemplos en lenguaje natural:

> Parafrasea estos dos párrafos, dame 4 variantes, y no toques las citas.

> Traduce el abstract al inglés para *Multidisciplinary Reviews*, máximo 300 palabras.

> Aplica esta reescritura al .docx conservando el formato y verifica que no se
> perdió ninguna cita.

## Script de verificación

Funciona por separado, sin Claude:

```bash
pip install python-docx
python scripts/verificar.py original.docx editado.docx
```

Comprueba citas, cifras, tablas, filas, imágenes y el bloque de referencias, y
además informa de indicadores de estilo (cuántas rayas quedaron). Sale con
código 1 si falta contenido, así que se puede encadenar en un flujo automático.

```
CONTENIDO
  OK    citas: 20 distintos, todos presentes
  OK    cifras: 118 distintos, todos presentes

ESTRUCTURA
  OK    tablas: 1 -> 1
  OK    filas: [7] -> [7]

ESTILO (indicadores de escritura artificial)
  info  rayas (—): 20 -> 0  (mejor)
```

## Requisitos

- Claude Code (o cualquier cliente compatible con skills).
- Para el script: Python 3.9+ y `python-docx`.
- Para las citas APA nativas: Windows con Microsoft Word (automatización COM).
  El resto funciona en cualquier sistema.

## Contribuir

Se agradecen especialmente:

- Patrones de escritura artificial en **otros idiomas** (portugués, francés).
- Falsos amigos académicos que falten.
- Convenciones de otros estilos de cita (Vancouver, IEEE, Chicago).

Abre un issue o un pull request.

## Licencia y créditos

MIT — ver [`LICENSE`](LICENSE).

Los patrones en inglés se apoyan en
[*Signs of AI writing*](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
de WikiProject AI Cleanup (CC BY-SA 4.0). Los patrones en español, la metodología
de las 4 variantes y toda la documentación técnica de `.docx` y Word COM son
originales de este repositorio.
