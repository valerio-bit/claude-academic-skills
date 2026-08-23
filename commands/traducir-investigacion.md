---
description: Traduce texto de investigación ES <-> EN conservando hedging, citas y cifras.
---

Aplica la skill `traduccion-investigacion` al texto que sigue.

Prioridades, en este orden:

1. **Fidelidad epistémica**: no subas ni bajes la fuerza de ninguna afirmación.
   `sugiere` → `suggests`, nunca `demonstrates`. Una correlación no se vuelve causa.
2. **Cifras**: conviértelas al separador decimal de la lengua meta
   (`22,24 %` → `22.24%`) y comprueba que todas siguen presentes.
3. **Citas**: autor y año verbatim; ajusta solo el conector según la lengua y la
   posición (`y` / `and` / `&`).
4. **Fluidez**: divide las oraciones largas del español al pasar al inglés.

Si es un abstract, respeta el límite de palabras de la revista de destino y
pregúntalo si no se ha indicado.

Al terminar, verifica con la lista de la skill y recuerda al usuario que debe
declarar el uso de IA para la traducción.

Texto:

$ARGUMENTS
