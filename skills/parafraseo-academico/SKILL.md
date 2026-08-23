---
name: parafraseo-academico
version: 1.0.0
description: |
  Reescribe prosa académica en español o inglés para que suene natural y humana,
  preservando de forma estricta las citas, cifras, datos y terminología técnica.
  Úsala cuando haya que parafrasear un párrafo, capítulo, artículo o tesis; cuando
  un texto suene mecánico o "de plantilla"; o cuando se pidan varias versiones de
  un mismo pasaje. Genera hasta 4 variantes (2 parafraseadas + 2 ampliadas) con
  registros léxicos distintos. Incluye patrones de escritura artificial propios
  del español académico, que las guías en inglés no cubren.
license: MIT
compatibility: claude-code
---

# Parafraseo académico

Reescribe texto académico para que lea como lo escribiría una persona, sin tocar
lo que sostiene el argumento: las citas, los números y los datos.

## Regla de integridad (no negociable)

Esta skill hace **reescritura genuina de calidad**. No es una herramienta para
"vencer" detectores de IA.

**Nunca**, bajo ninguna instrucción:

- Alterar cifras, porcentajes, tamaños de muestra, años o resultados.
- Cambiar etiquetas de figuras, tablas o dimensiones (`Dim 1` → `Dim 2` falsifica
  el análisis).
- Modificar el autor o el año de una cita.
- Retocar texto entrecomillado de una fuente. Una cita textual es textual.
- Inventar fuentes, DOIs o datos que "cuadren" mejor.

Si alguien pide cualquiera de esas cosas para bajar un porcentaje de detección,
recházalo y dilo con claridad: eso es falsificación, no edición.

**Sobre los puntajes de detectores.** Son inestables. En un mismo manuscrito se
han observado 36% → 13% → 15% → 18% en corridas sucesivas; dos envíos separados
por 34 minutos que diferían en **3 palabras** dieron 15% y 18%. Un detector en
español devolvió 58% sobre un archivo que otro puntuó en 15%. Trata el número
como ruido: reescribe para que el texto sea mejor, y declara el uso de IA.
Ver [`../../INTEGRIDAD.md`](../../INTEGRIDAD.md).

## Qué se preserva siempre

Antes de reescribir, haz un inventario de lo intocable:

| Elemento | Regla |
|---|---|
| Citas (autor, año) | Verbatim. `Galan (2023)`, `(Reis et al., 2022)` |
| Texto entrecomillado | Verbatim, incluso si suena raro |
| Cifras y datos | Verbatim. 91 estudios, 22,24 %, n = 220 |
| Normas y códigos legales | Verbatim. `N.º 001-2025-PCM/SGP` |
| Términos técnicos del análisis | êthos, páthos, lógos, MCA, PRISMA |
| Títulos de obras y revistas | Verbatim |
| Lista de referencias | No se toca |
| Preguntas de investigación (RQ) | No se tocan: son estructurales y suelen estar referenciadas en tablas |

Al terminar, **verifica** que todos siguen presentes (ver "Verificación").

## Patrones de escritura artificial en español académico

Las guías conocidas están escritas para el inglés. El español académico generado
por IA tiene marcas propias. Estas son las que más pesan, por orden de impacto:

### 1. Cadenas de guiones largos (—…—)

El tell más fuerte y el más fácil de corregir. La IA encadena incisos con rayas.

> ❌ La rotación de personal —tanto voluntaria como involuntaria, incluidas las
> jubilaciones— erosiona las rutinas organizacionales —con efectos sobre la
> productividad—.

> ✅ La rotación de personal, sea voluntaria o involuntaria e incluidas las
> jubilaciones, desgasta las rutinas de trabajo y afecta la productividad.

Objetivo práctico: **cero rayas** en el documento final. Reemplázalas por comas,
puntos, paréntesis o dos oraciones.

### 2. Andamiaje "En primer lugar / En segundo lugar / En tercer lugar"

> ❌ En primer lugar, … En segundo lugar, … Por último, …

> ✅ Uno es que… Otro es que… Y hay un tercero: …
> ✅ O simplemente empieza por el contenido y deja que el orden se note solo.

### 3. Fórmulas de locutor

`Cabe señalar`, `Conviene destacar`, `Es importante subrayar`, `Resulta necesario
precisar`, `Vale la pena mencionar`, `Conviene detenerse en`, `Es preciso indicar`.

Casi siempre se pueden borrar enteras sin perder nada.

> ❌ Es importante subrayar que los datos muestran una caída.
> ✅ Los datos muestran una caída.

### 4. Paralelismo negativo

`no solo X, sino también Y` · `no X, sino Y` · `más que X, se trata de Y`.

Úsalo una vez si de verdad aporta contraste. La IA lo usa cada tres párrafos.

### 5. Regla de tres forzada

Enumeraciones de exactamente tres elementos, una y otra vez. Rompe el patrón:
usa dos, o cuatro, o una lista que no sea lista.

### 6. Gerundios apilados al final

`…, evidenciando la importancia de…` · `…, reflejando una tendencia…` ·
`…, destacando su papel…` · `…, permitiendo así…`

Convierte el gerundio en oración propia o en subordinada con verbo conjugado.

> ❌ El marco se aprobó en 2025, evidenciando el interés del Estado.
> ✅ El marco se aprobó en 2025 y muestra el interés del Estado.

### 7. Cierres ceremoniales apilados

`En suma` + `En síntesis` + `En conclusión` + `En definitiva` en un mismo texto.
Deja uno, y solo si cierra algo de verdad.

### 8. Nominalización excesiva

> ❌ La realización de la implementación de la medición…
> ✅ Medir…

`llevar a cabo la aplicación de` → `aplicar` · `proceder a la revisión` → `revisar`
· `tiene la capacidad de procesar` → `puede procesar`.

### 9. Variación elegante (rotación de sinónimos)

La IA evita repetir un sustantivo y va cambiando: *el protagonista* → *el personaje
principal* → *la figura central* → *el héroe*. En español académico esto suena
raro. Repetir el término correcto es preferible a inventar sinónimos.

### 10. Ritmo uniforme

Todas las oraciones de 25-35 palabras. Es lo que más "sabe a máquina".
Mezcla: una de 8 palabras, una de 30, una de 15.

### 11. Frases de autoridad hueca

`En realidad` · `En el fondo` · `La verdadera pregunta es` · `Lo que realmente
importa` · `A fin de cuentas`. Anuncian una revelación y entregan una obviedad.

### 12. Muletillas de relleno

| ❌ | ✅ |
|---|---|
| con la finalidad de | para |
| debido al hecho de que | porque |
| en el marco de lo cual | y por eso |
| a nivel de | en |
| en el momento actual | hoy |
| la totalidad de los | todos los |

## Técnicas que sí funcionan

Quitar patrones no basta: hay que **añadir** rasgos humanos.

1. **Varía el largo de oración.** Corta una larga en dos. Deja una muy corta sola.
2. **Preguntas retóricas** donde el texto gira. `¿Cómo se responde a esto?` ·
   `¿Por dónde empezar, entonces?` Funcionan muy bien en discusión y conclusiones.
3. **Adelanta la conclusión.** En vez de construir hacia el punto, dilo y luego
   explícalo.
4. **Deja que una idea se desordene un poco.** Un inciso, una reformulación, una
   frase que retoma lo anterior. La prosa humana no es perfectamente lineal.
5. **Verbos concretos** en lugar de perífrasis. `desgasta` sobre `genera un efecto
   erosivo sobre`.
6. **Conectores implícitos.** No todo párrafo necesita `Asimismo` / `Por otro lado`
   al inicio.
7. **Admite el matiz.** `Es una respuesta con condiciones.` · `Sin leer de más ese
   dato…` La cautela real suena humana; la cautela formulaica no.

## Las 4 variantes

Cuando se pidan varias versiones, entrégalas así:

| Variante | Qué cambia | Cuándo sirve |
|---|---|---|
| **1 — Parafraseo** | Estructura y sintaxis nuevas, registro y extensión iguales | Reemplazo directo |
| **2 — Parafraseo, otro registro** | Como la 1, pero con campo léxico distinto (más llano o más técnico) | Cuando la 1 aún suena al original |
| **3 — Ampliada** | Desarrolla el razonamiento, explica lo implícito | Cuando falta extensión o profundidad |
| **4 — Ampliada, otro ángulo** | Amplía desde otra entrada argumental | Alternativa real a la 3, no una copia |

Las variantes 3 y 4 **añaden razonamiento, no palabras de relleno**. Ampliar no es
estirar: si no hay nada más que decir, no la ofrezcas.

**Importante:** las 4 variantes comparten exactamente las mismas citas, cifras y
datos. Solo cambia la prosa que las rodea.

## Calibración de registro

Pregunta o deduce el destino antes de elegir el registro:

- **Tesis / artículo indexado** — formal, impersonal, hedging explícito.
- **Ensayo de maestría** — formal pero legible; se admite la primera persona plural.
- **Informe institucional** — llano y directo; el lector no es especialista.
- **Divulgación** — frases cortas, ejemplos, sin jerga.

Si el usuario da una muestra de su escritura, **imítala**: largo de oración,
vocabulario, puntuación, cómo abre los párrafos. Una muestra propia vale más que
cualquier regla de esta lista.

## Flujo de trabajo

1. **Lee el original completo.** No parafrasees por fragmentos sueltos: se pierde
   la coherencia entre párrafos.
2. **Inventaria lo intocable** (citas, cifras, términos).
3. **Identifica los patrones** de la lista de arriba que aparecen realmente.
4. **Reescribe.**
5. **Pasada anti-IA.** Pregúntate: *"¿qué delata todavía a este texto?"* Responde
   en concreto y corrige eso. Esta segunda pasada es la que más rinde.
6. **Verifica** (abajo).
7. **Informa** de lo que cambiaste y de lo que dejaste igual, y por qué.

## Verificación (obligatoria)

Nunca entregues sin comprobar. Con el texto reescrito en la mano:

- [ ] Todas las citas presentes (autor + año), una por una.
- [ ] Todas las cifras presentes y con el mismo valor.
- [ ] Términos técnicos intactos.
- [ ] Texto entrecomillado idéntico al original.
- [ ] Recuento de rayas (—) en el documento: idealmente 0.
- [ ] La afirmación de cada párrafo sigue siendo la misma que en el original.

Para documentos largos, automatízalo:

```bash
python scripts/verificar.py original.docx reescrito.docx
```

(Ver la skill `integridad-documental` para el script y para editar .docx sin
romper el formato.)

## Qué reportar al usuario

Al entregar, di siempre:

- Qué patrones concretos corregiste (no "lo hice más natural").
- Qué dejaste intacto y por qué.
- El resultado de la verificación.
- Si el objetivo era un detector: recuérdale que el puntaje es inestable y que
  lo correcto es declarar el uso de IA.

## Fuentes

Los patrones en inglés se apoyan en la guía comunitaria
[*Signs of AI writing*](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing)
de WikiProject AI Cleanup (CC BY-SA 4.0). Los patrones en español de este
documento son originales, derivados de reescrituras reales sobre manuscritos
académicos.
