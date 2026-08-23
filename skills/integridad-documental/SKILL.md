---
name: integridad-documental
version: 1.0.0
description: |
  Edita documentos académicos .docx sin re-maquetar y verifica que no se perdió
  nada: citas, cifras, tablas, figuras y referencias. Úsala cuando haya que
  aplicar una reescritura sobre un Word conservando el formato exacto; convertir
  citas de texto plano a campos APA nativos de Word; cambiar imágenes por
  versiones mejores; o comprobar que un documento editado sigue íntegro.
  Incluye las trampas conocidas de python-docx con plantillas ajenas y el
  comportamiento real del motor de bibliografía de Word.
license: MIT
compatibility: claude-code
---

# Integridad documental (.docx)

Regla base: **nunca re-maquetes un documento académico.** Edita el texto dentro de
la estructura existente. Re-crear un .docx desde cero pierde estilos, numeración,
notas al pie, encabezados y la maqueta de la revista, y el usuario lo nota.

## 1. Edición quirúrgica con python-docx

### Editar a nivel de run, no de párrafo

Reemplazar `paragraph.text` **destruye el formato** (negritas, cursivas, fuente).
La técnica correcta: escribe todo el texto nuevo en el primer run y vacía los
demás. Así se hereda el formato del primer run.

```python
def replace_paragraph_text(par, new_text):
    """Reemplaza el texto conservando el formato del primer run."""
    runs = par.runs
    if not runs:
        return False
    runs[0].text = new_text
    for r in runs[1:]:
        r.text = ''
    return True
```

**Antes de usarlo**, comprueba que el párrafo no tenga formato inline que importe
(una cursiva a mitad de frase, un superíndice). Si lo tiene, edita run por run:

```python
for p in doc.paragraphs:
    fmt = [(r.text, r.bold, r.italic) for r in p.runs]
    if any(b or i for _, b, i in fmt):
        print(p.text[:60], fmt)   # revisar a mano
```

### Localizar los párrafos por índice

Trabaja siempre con un mapa índice → texto, y aplica los cambios por índice. Es
reproducible y deja constancia de qué se tocó.

```python
import docx
d = docx.Document(path)
for i, p in enumerate(d.paragraphs):
    if p.text.strip():
        print(f'[{i}] <{p.style.name}> {p.text}')
```

### Cambiar imágenes conservando el tamaño

Para sustituir figuras por versiones de mayor calidad, reemplaza el blob en el zip
en vez de re-insertar la imagen (así se conservan los `extent` de visualización):

- Las imágenes viven en `word/media/imageN.png`, en orden de aparición.
- Iguala la **relación de aspecto** al 0,1 % o la figura se deformará.
- Reduce la resolución si el archivo se dispara (9050 px → 3000 px suele bastar
  para 300 dpi en una página A4).

## 2. Trampas de python-docx con plantillas ajenas

Usar la plantilla de una revista como base y vaciarle el cuerpo provoca el error
*"el archivo parece estar dañado"* en Word. Cuatro causas reales, todas silenciosas:

### `wp:docPr/@id` duplicados

Los encabezados y pies de la plantilla ya usan ids 1..N. python-docx numera las
imágenes del cuerpo **desde 1** → colisión → Word rechaza el archivo.

**Solución:** tras guardar, renumera los `wp:docPr id` del cuerpo a un rango alto.

```python
import re
xml = re.sub(rb'(<wp:docPr[^>]*\bid=")(\d+)(")',
             lambda m: m.group(1) + str(1000 + int(m.group(2))).encode() + m.group(3),
             xml)
```

### `<Default Extension="svg">` se pierde

python-docx no conserva los `Default` de extensiones que no maneja. Si la
plantilla trae un `media/image4.svg`, queda una parte huérfana.

**Solución:** tras guardar, recorre `word/media/`, detecta extensiones sin
declarar y repón el `Default` en `[Content_Types].xml`.

### Relaciones de imagen huérfanas

Al vaciar el cuerpo, `document.xml.rels` sigue apuntando a imágenes que ya no se
usan. Word se confunde al añadir imágenes nuevas.

**Solución:** al vaciar, recoge los `r:id` que siguen en uso (incluido el `sectPr`)
y elimina las relaciones de tipo imagen que no estén en ese conjunto.

### El `sectPr` con los encabezados no siempre es el final

En muchas plantillas las referencias de encabezado y pie viven en la **primera**
sección. Al borrar el cuerpo hay que reponer `headerReference`/`footerReference`,
**respetando el orden del esquema**:

```
referencias → pgSz → pgMar → lnNumType → pgNumType → cols → titlePg → docGrid
```

`lnNumType` va **antes** de `pgNumType`. Invertirlos también rompe el archivo.

> Nota: `table.autofit = False` ya inserta `w:tblLayout` en la posición correcta.
> Añadirlo a mano al final de `tblPr` viola el esquema.

## 3. Citas APA nativas de Word (automatización COM)

Convertir citas de texto plano en **campos reales** de Word (los de la pestaña
Referencias → Administrar fuentes). Requiere Word instalado; se automatiza por COM.

### Registrar fuentes

`Bibliography.Sources.Add(xml)` **valida el XML estrictamente**: cualquier etiqueta
mal cerrada lanza `0x80004005` sin decir dónde. Construye el XML con una función,
no a mano.

```
<b:Source xmlns:b="http://schemas.openxmlformats.org/officeDocument/2006/bibliography">
  <b:Tag>MiTag01</b:Tag>
  <b:SourceType>JournalArticle</b:SourceType>
  <b:Author><b:Author><b:NameList>
    <b:Person><b:Last>Galan</b:Last><b:First>N.</b:First></b:Person>
  </b:NameList></b:Author></b:Author>
  <b:Title>…</b:Title><b:JournalName>…</b:JournalName>
  <b:Year>2023</b:Year><b:Volume>30</b:Volume>
  <b:Issue>2</b:Issue><b:Pages>117-136</b:Pages>
  <b:DOI>10.1108/…</b:DOI>
</b:Source>
```

Autor corporativo: `<b:Author><b:Author><b:Corporate>Nombre</b:Corporate></b:Author></b:Author>`.

### Los switches del campo CITATION (verificado empíricamente)

| Switches | Resultado |
|---|---|
| `CITATION Tag \l 10250` | `(Galan, 2023)` — parentética completa |
| `CITATION Tag \l 10250 \n \t` | `(2023)` — **solo el año**, para citas narrativas |
| `CITATION Tag \l 10250 \n` | ⚠️ **Bug:** inserta el **título**, no el año |
| `CITATION Tag \l 10250 \t` | `(Galan, 2023)` — sin efecto útil |

Para una cita narrativa (`Galan (2023) revisó…`), deja el apellido como texto y
convierte **solo** el `(2023)` en campo con `\n \t`.

### Limitación importante: Word trae APA 6, no APA 7

Los estilos instalados están en
`C:\Program Files\Microsoft Office\root\Office16\Bibliography\Style`.
El archivo es `APASixthEditionOfficeOnline.xsl`: **no hay APA 7**. Consecuencias:

- Genera `&` en vez de `y` en las parentéticas en español.
- Lista **todos** los autores en vez de `et al.`
- Usa `doi:` en vez de `https://doi.org/`.
- Añade `Obtenido de` antes de las URL.
- Degrada las tesis (pierde el `[Tesis de licenciatura, Universidad …]`).

**Recomendación práctica:** convierte a campo las citas **narrativas** (donde el
apellido es texto y el campo solo aporta el año: siempre correcto) y las
parentéticas de **un solo autor corporativo**. Deja como texto las parentéticas de
2+ autores, y **conserva la lista de referencias escrita a mano en APA 7**. Así el
documento queda con citas gestionadas por Word y con formato APA 7 correcto.

### El campo BIBLIOGRAPHY lista también las fuentes no citadas

Comprobado: una fuente registrada pero nunca citada **sí aparece** en la
bibliografía generada. Es útil (permite registrar normas legales sin citarlas en
formato autor-año), pero también significa que una fuente sobrante se cuela sola.

### Detalles de PowerShell + COM

```powershell
# SaveAs necesita string plano: Join-Path devuelve PSObject y falla
$pdf = [string](Join-Path $base "salida.pdf")
$doc.SaveAs([ref]$pdf, [ref]17)   # 17 = PDF, 16 = docx

$word.Bibliography.BibliographyStyle = "APA"
$doc.Fields.Update() | Out-Null
```

Si un script falla a medias deja **WINWORD.EXE colgado** y el archivo bloqueado.
Límpialo antes de reintentar:

```powershell
Get-Process WINWORD -ErrorAction SilentlyContinue | Stop-Process -Force
```

Márgenes APA (2,54 cm en los cuatro lados):

```powershell
$cm = $word.CentimetersToPoints(2.54)
$ps = $doc.PageSetup
$ps.TopMargin=$cm; $ps.BottomMargin=$cm; $ps.LeftMargin=$cm; $ps.RightMargin=$cm
```

## 4. Verificación (siempre)

Ningún documento se entrega sin verificar. Comprueba sobre el **archivo generado**,
no sobre la variable en memoria.

```bash
python scripts/verificar.py original.docx editado.docx
```

Qué comprueba:

- Todas las citas del original siguen presentes.
- Todas las cifras siguen presentes.
- Mismo número de tablas y de filas por tabla.
- Mismo número de imágenes.
- Las referencias no se tocaron.
- Cuántos párrafos cambiaron (debe coincidir con lo que se pretendía cambiar).

Además, **renderiza y mira el resultado**. Exporta a PDF y léelo:

```powershell
$doc.SaveAs([ref]$pdf, [ref]17)
```

```python
import fitz
d = fitz.open('salida.pdf')
full = ' '.join(d[p].get_text() for p in range(d.page_count))
```

Verificar solo el XML no basta: un campo puede estar bien formado y renderizar el
título en vez del año (ver el bug de `\n` arriba). Solo el PDF lo revela.

## 5. Antes de sobrescribir

- Haz **copia de seguridad** del archivo del usuario antes de tocarlo.
- Deja el respaldo donde el usuario lo encuentre, con nombre explícito
  (`_respaldo_antes_de_citas.docx`), no en una carpeta temporal.
- Si el archivo puede estar abierto en Word, ciérralo o avisa: el guardado fallará
  en silencio o corromperá el archivo.

## Dependencias

```bash
pip install python-docx pymupdf pillow
```

Word por COM solo funciona en Windows con Microsoft Office instalado. En Linux o
macOS, usa LibreOffice para el renderizado (`soffice --headless --convert-to pdf`),
pero **los campos de cita de Word no tienen equivalente**: en ese caso, deja las
citas como texto en APA 7 correcto.
