---
name: traduccion-investigacion
version: 1.0.0
description: |
  Traduce textos de investigación entre español e inglés conservando el valor
  epistémico: la fuerza exacta de las afirmaciones, el hedging, las citas, las
  cifras y la terminología del campo. Úsala para abstracts, artículos, tesis,
  cartas al editor y respuestas a revisores; para preparar un manuscrito en
  español con destino a una revista en inglés; o cuando una traducción existente
  suene a traducción. Incluye falsos amigos académicos, equivalencias de hedging
  y convenciones APA bilingües.
license: MIT
compatibility: claude-code
---

# Traducción de investigación (ES ↔ EN)

Traducir un texto académico no es cambiar palabras: es conservar **cuánto afirma**
el autor. Una traducción que convierte *"parece sugerir"* en *"demonstrates"*
falsifica el resultado aunque cada palabra sea defendible por separado.

## Principio rector: fidelidad epistémica

Antes que la fluidez, conserva:

1. **La fuerza de la afirmación.** Un `podría` no es un `will`.
2. **Las cifras y unidades.** Ojo con el separador decimal: `22,24 %` (ES) →
   `22.24%` (EN). Es el error más frecuente y el más grave.
3. **Las citas.** Autor y año no se traducen ni se reordenan.
4. **Los términos del campo**, con el término consagrado en la lengua meta, no con
   una traducción literal.
5. **Lo que el autor no dijo.** No añadas precisión que el original no tiene.

## Hedging: tabla de equivalencias

El hedging es donde más se pierde. Traduce por nivel de fuerza, no por diccionario:

| Español | Inglés | Fuerza |
|---|---|---|
| demuestra / evidencia | demonstrates, shows | Alta |
| indica / muestra | indicates, shows | Alta-media |
| sugiere | suggests | Media |
| parece indicar | appears to indicate | Media-baja |
| podría / cabría | could, might | Baja |
| no es posible descartar | cannot be ruled out | Baja |
| se observó una asociación | an association was observed | Descriptiva, **no** causal |

**Nunca subas de nivel.** Si el original dice `sugiere`, el inglés dice `suggests`.
Y a la inversa: no bajes la fuerza de un hallazgo real por prudencia mal entendida.

Cuidado especial con la causalidad:

> `se halló una correlación positiva moderada`
> → `a moderate positive correlation was found`
> **no** → `was shown to improve` (eso es causal; el original no lo es)

## Falsos amigos académicos

Los que más daño hacen en textos de investigación:

| Español | ❌ No es | ✅ Es |
|---|---|---|
| actualmente | actually | currently, at present |
| eventualmente | eventually | possibly, potentially |
| realizar | realize | carry out, conduct, perform |
| asistir (a un congreso) | assist | attend |
| sensible (dato) | sensible | sensitive |
| relevante | relevant (a veces) | significant, important |
| notorio | notorious | well-known, evident |
| ingenuidad | ingenuity | naivety |
| suceso | success | event |
| pretender | pretend | aim to, seek to |
| discutir (resultados) | discuss (ok) pero ojo | examine, address |
| oportunidad | opportunity (a veces) | timeliness (en "oportunidad de la decisión") |
| criterio | criteria (sing.) | judgement, criterion |
| formación | formation | training, education |
| carrera (universitaria) | career | degree programme, major |
| facultad | faculty (≠ profesorado) | school, college |
| memoria (institucional) | memory (ok aquí) | institutional memory ✔ |

Del inglés al español:

| Inglés | ❌ No es | ✅ Es |
|---|---|---|
| evidence | evidencia (a veces) | pruebas, datos, indicios |
| significant (estadístico) | significativo (ok) pero distinguir de "importante" | estadísticamente significativo |
| policy | política (ambiguo) | política pública, normativa |
| performance | performance | desempeño, rendimiento |
| framework | framework | marco, marco conceptual |
| approach | approach | enfoque, planteamiento |
| research (incontable) | *researches* | investigación, estudios |
| literature | literatura (ok en academia) | bibliografía, literatura especializada |

## Diferencias estructurales

**Longitud de oración.** El español académico admite oraciones largas con varias
subordinadas; el inglés no. Al traducir ES → EN, **divide**. Una oración española
de 45 palabras suele ser dos inglesas de 20.

**Voz pasiva.** El español usa mucho el "se" impersonal (`se realizó`, `se
observó`). En inglés, la pasiva es correcta en métodos (`data were collected`),
pero en discusión conviene la activa (`we argue`, `the results show`). Comprueba
la norma de la revista: algunas piden primera persona, otras la prohíben.

**Nominalización.** El español nominaliza más. `la realización del análisis` →
`analysing` / `the analysis`, no `the realization of the analysis`.

**Conectores.** El español encadena `Asimismo`, `Por otra parte`, `En este sentido`.
El inglés académico usa menos conectores explícitos. No los traduzcas todos.

**Posición del verbo.** El inglés quiere sujeto y verbo temprano. Si la oración
española abre con tres subordinadas, reordena.

## Convenciones bilingües (APA 7)

| Elemento | Español | Inglés |
|---|---|---|
| Conector de autores en el texto | `Kassa y Ning (2023)` | `Kassa and Ning (2023)` |
| En paréntesis | `(Kassa y Ning, 2023)` | `(Kassa & Ning, 2023)` |
| 3+ autores | `Reis et al. (2022)` | `Reis et al. (2022)` |
| "En" de capítulo | `En J. Pérez (Ed.),` | `In J. Pérez (Ed.),` |
| Recuperado | `https://doi.org/...` | `https://doi.org/...` |
| Decimales | `22,24 %` | `22.24%` |
| Miles | `1 500` o `1.500` | `1,500` |
| Rango de páginas | `117-136` | `117–136` (guion largo) |

Al traducir la lista de referencias ES → EN, **cambia solo el `En` → `In`** de los
capítulos de libro. Los títulos de las obras **no se traducen**.

## Abstracts

El abstract es lo que más se lee y donde más se nota una mala traducción.

- Respeta el **límite de palabras** de la revista (típico: 150-300).
- Mantén el orden funcional: contexto → objetivo → método → resultados → conclusión.
- Los resultados van con sus cifras, idénticas.
- No agregues información que no esté en el cuerpo.
- Las palabras clave se traducen al término consagrado del campo, no literalmente.
  Consulta el tesauro de la disciplina si existe.

## Flujo de trabajo

1. **Lee el texto completo** en la lengua origen antes de traducir nada.
2. **Marca lo intocable**: citas, cifras, nombres propios, normas legales,
   términos técnicos, texto entrecomillado.
3. **Traduce por unidades de sentido**, no frase por frase.
4. **Segunda pasada sin mirar el original**: ¿se lee como escrito en esa lengua?
   Si suena a traducción, reescribe.
5. **Tercera pasada contra el original**: ¿se conservó la fuerza de cada
   afirmación? ¿alguna cifra bailó?
6. **Verifica** con la lista de abajo.

## Verificación

- [ ] Todas las citas presentes, con autor y año idénticos.
- [ ] Conector correcto según lengua y posición (`y` / `and` / `&`).
- [ ] Todas las cifras presentes; separador decimal convertido.
- [ ] Ningún hedge subió ni bajó de nivel.
- [ ] Ninguna correlación se volvió causa.
- [ ] Términos técnicos con el término consagrado en la lengua meta.
- [ ] `En` → `In` en las referencias de capítulo.
- [ ] Abstract dentro del límite de palabras.

## Declaración de uso de IA

Si se usó un modelo para traducir, **hay que declararlo**. Cada vez más revistas
lo exigen y omitirlo es una falta. Fórmula que ha sido aceptada:

> Se utilizó Claude (Anthropic) para la traducción del manuscrito al inglés y la
> edición lingüística. Los autores revisaron y validaron íntegramente el contenido
> resultante y asumen la responsabilidad por él.

> Claude (Anthropic) was used for the translation of the manuscript into English
> and for language editing. The authors reviewed and validated the resulting
> content in full and take responsibility for it.

Adapta el nombre de la herramienta al modelo realmente usado. Ver
[`../../INTEGRIDAD.md`](../../INTEGRIDAD.md).
