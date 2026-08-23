---
description: Comprueba que un .docx editado conserva citas, cifras, tablas y referencias.
---

Aplica la skill `integridad-documental`.

Si se dan dos rutas de archivo, ejecuta el script de comparación:

```bash
python scripts/verificar.py <original.docx> <editado.docx>
```

Si solo se da un archivo, o el script no está disponible, inspecciona el
documento con `python-docx` e informa de:

- Número de citas autor-año detectadas.
- Cifras presentes.
- Número de tablas, filas por tabla e imágenes.
- Si el bloque de referencias está intacto.
- Indicadores de estilo: cuántas rayas (—) y fórmulas de locutor quedan.

Cuando haya que **aplicar** una reescritura sobre el `.docx`:

- Edita a nivel de run para conservar el formato; nunca re-maquetes.
- Haz copia de seguridad del archivo antes de sobrescribirlo, en una ruta donde
  el usuario la encuentre.
- Verifica sobre el archivo generado, no sobre la variable en memoria.
- Si se tocaron campos de cita, exporta a PDF y compruébalo ahí: el XML puede ser
  válido y aun así renderizar mal.

$ARGUMENTS
