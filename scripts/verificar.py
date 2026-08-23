#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
verificar.py — Comprueba que un .docx editado conserva todo lo que importa.

Uso:
    python verificar.py original.docx editado.docx

Comprueba que en el documento editado siguen presentes:
  - todas las citas autor-año del original
  - todas las cifras (enteros, decimales, porcentajes, años)
  - el mismo número de tablas, filas e imágenes
  - la lista de referencias sin cambios

Sale con código 1 si algo falta, para poder encadenarlo en un flujo automático.

Requiere: pip install python-docx
"""

import re
import sys
import zipfile
from collections import Counter

try:
    import docx
except ImportError:
    sys.exit("Falta python-docx. Instala con:  pip install python-docx")


# --- Extracción -------------------------------------------------------------

def texto_completo(path):
    """Todo el texto del documento, incluidas las tablas."""
    d = docx.Document(path)
    partes = [p.text for p in d.paragraphs]
    for t in d.tables:
        for fila in t.rows:
            for celda in fila.cells:
                partes.append(celda.text)
    return "\n".join(partes)


def contar_imagenes(path):
    with zipfile.ZipFile(path) as z:
        return sum(1 for n in z.namelist() if n.startswith("word/media/"))


def estructura(path):
    d = docx.Document(path)
    return {
        "tablas": len(d.tables),
        "filas": [len(t.rows) for t in d.tables],
        "imagenes": contar_imagenes(path),
        "parrafos": len([p for p in d.paragraphs if p.text.strip()]),
    }


# --- Detectores -------------------------------------------------------------

# Año de publicación seguido de ")" o "," — ancla de una cita autor-año.
# Sin cuantificadores anidados: el recorrido hacia atrás se hace en Python
# puro para evitar retroceso catastrofico en textos largos.
ANIO = re.compile(r"(?<![\d.,])((?:19|20)\d{2})([a-z]?)(?=\s*[),;])")

# Cifras: porcentajes, decimales (coma o punto), enteros de 2+ dígitos, años
NUMERO = re.compile(r"\d+(?:[.,]\d+)?\s*%|\b\d+[.,]\d+\b|\b\d{2,}\b")

# Partículas que forman parte de un apellido o unen coautores
ENLACES = {"y", "and", "&", "de", "del", "la", "las", "los",
           "da", "dos", "van", "von", "el", "et", "al", "al."}


def _autor_antes(prefijo):
    """Apellidos inmediatamente anteriores al año, recorriendo hacia atrás."""
    prefijo = prefijo.rstrip().rstrip("(,").rstrip()
    palabras = prefijo.replace(",", " , ").split()
    tomadas = []
    for palabra in reversed(palabras[-12:]):
        limpia = palabra.strip(".,;:()[]")
        if not limpia:
            if palabra == "," and tomadas:
                tomadas.append(",")
                continue
            break
        base = limpia.lower()
        primera = limpia[0]
        if primera.isupper() or base in ENLACES:
            tomadas.append(limpia)
        else:
            break
    if not tomadas:
        return None
    autor = " ".join(reversed(tomadas)).replace(" ,", ",").strip(" ,")
    # descartar falsos positivos: una sola partícula, o texto sin mayúscula
    if not autor or not any(c.isupper() for c in autor):
        return None
    return autor


def citas(texto):
    """Cuenta pares (autor, año) presentes en el texto."""
    encontradas = Counter()
    for m in ANIO.finditer(texto):
        prefijo = texto[max(0, m.start() - 120):m.start()]
        # el año debe ir tras "(" o "," para ser una cita, no una fecha suelta
        if not prefijo.rstrip().endswith(("(", ",")):
            continue
        autor = _autor_antes(prefijo)
        if autor:
            encontradas[f"{autor}, {m.group(1)}{m.group(2)}"] += 1
    return encontradas


def numeros(texto):
    return Counter(m.group(0).replace(" ", "") for m in NUMERO.finditer(texto))


def bloque_referencias(texto):
    """Texto desde el encabezado de referencias hasta el final."""
    m = re.search(r"^\s*(Referencias|References|Bibliografía)\s*$",
                  texto, re.MULTILINE | re.IGNORECASE)
    return texto[m.end():].strip() if m else None


# --- Informe ----------------------------------------------------------------

def comparar(nombre, orig, edit, mostrar=12):
    """Compara dos Counter. Devuelve True si no falta nada."""
    faltan = []
    for clave, n_orig in orig.items():
        n_edit = edit.get(clave, 0)
        if n_edit < n_orig:
            faltan.append((clave, n_orig, n_edit))

    if not faltan:
        print(f"  OK    {nombre}: {len(orig)} distintos, todos presentes")
        return True

    print(f"  FALLA {nombre}: faltan {len(faltan)}")
    for clave, a, b in faltan[:mostrar]:
        print(f"          - {clave!r}  (original x{a}, editado x{b})")
    if len(faltan) > mostrar:
        print(f"          … y {len(faltan) - mostrar} más")
    return False


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)

    p_orig, p_edit = sys.argv[1], sys.argv[2]
    t_orig, t_edit = texto_completo(p_orig), texto_completo(p_edit)
    ok = True

    print(f"\nOriginal : {p_orig}")
    print(f"Editado  : {p_edit}\n")

    print("CONTENIDO")
    ok &= comparar("citas", citas(t_orig), citas(t_edit))
    ok &= comparar("cifras", numeros(t_orig), numeros(t_edit))

    print("\nESTRUCTURA")
    e_orig, e_edit = estructura(p_orig), estructura(p_edit)
    for clave in ("tablas", "filas", "imagenes"):
        igual = e_orig[clave] == e_edit[clave]
        ok &= igual
        estado = "OK   " if igual else "FALLA"
        print(f"  {estado} {clave}: {e_orig[clave]} -> {e_edit[clave]}")
    print(f"  info  parrafos con texto: {e_orig['parrafos']} -> {e_edit['parrafos']}")

    print("\nREFERENCIAS")
    r_orig, r_edit = bloque_referencias(t_orig), bloque_referencias(t_edit)
    if r_orig is None:
        print("  info  no se encontro encabezado de referencias")
    elif r_orig == r_edit:
        print("  OK    bloque de referencias identico")
    else:
        ok = False
        print("  FALLA el bloque de referencias cambio")
        print(f"          original {len(r_orig)} car., editado "
              f"{len(r_edit) if r_edit else 0} car.")

    print("\nESTILO (indicadores de escritura artificial)")
    for etiqueta, patron in (("rayas (—)", "—"),
                             ("'En primer lugar'", "En primer lugar"),
                             ("'Cabe senalar'", "Cabe señalar"),
                             ("'Es importante subrayar'", "Es importante subrayar")):
        a, b = t_orig.count(patron), t_edit.count(patron)
        flecha = "  (mejor)" if b < a else ("  (peor)" if b > a else "")
        print(f"  info  {etiqueta}: {a} -> {b}{flecha}")

    print("\n" + ("RESULTADO: OK — nada se perdio"
                  if ok else "RESULTADO: REVISAR — falta contenido"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
