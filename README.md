# Elecciones seccionales 2026 · Alcaldía de Milagro

Herramientas y datos para seguir el conteo de la **Alcaldía de Milagro (Guayas)** en las elecciones seccionales del 29 de noviembre de 2026.

Autor: Ing. Hamilton Villamar, MSc.

## Contenido

| Carpeta | Qué es |
|---|---|
| `datos/` | Actas de escrutinio de Alcaldía de Milagro transcritas desde el portal oficial de actas del CNE, en CSV y JSON. |
| `verificador/` | Página para cotejar cada acta del CNE con la copia del delegado, junta por junta. Funciona en el navegador, sin servidor. |
| `tablero-local/` | Servidor en Python (solo librería estándar) y página que muestra el conteo y se actualiza sola, a partir de un JSON de resultados. |

## Datos (`datos/`)

- Fuente: [actas2027.cne.gob.ec](https://actas2027.cne.gob.ec/), consulta ciudadana de actas certificadas (dignidad ALCALDE, Guayas › Milagro).
- **83 actas** transcritas el 29/11/2026 (corte 23:30), de 458 juntas en total. El CNE había publicado 127 a esa hora; el resto se agregará en próximas actualizaciones.
- Columnas: acta, junta, circunscripción, parroquia, zona, votos de las 10 candidaturas (en el orden del acta), blancos, nulos, sufragantes, `suma_calculada` y `cuadra`.
- `cuadra = no` significa que votos + blancos + nulos no dan los sufragantes escritos en el acta. Hay 18 casos; los más graves son el acta 26524 (junta 10F Milagro Norte, faltan 69 votos), el 26571 (10M, sobran 50) y es el acta 26223 (junta 29F), cuya suma da 522 frente a 301 sufragantes. Conviene revisarlos contra la copia del delegado.

> Transcripción manual de actas manuscritas: puede contener errores de lectura. Ante cualquier duda, manda el PDF certificado del CNE. Estos datos no son el resultado oficial del cantón.

## Verificador (`verificador/`)

Ábrelo con GitHub Pages o con cualquier servidor estático:

```bash
python3 -m http.server 8000
# luego abre http://localhost:8000/verificador/
```

- La primera vez carga las actas de `datos/actas.json`.
- Registra o edita actas, y escribe al lado los números de la copia del delegado: las diferencias se marcan en rojo y aparecen en "Alertas".
- Los datos se guardan en el navegador (localStorage). Usa **Exportar JSON / Importar JSON** para pasarlos a otra persona, y **Copiar CSV** para Excel.

## Tablero local (`tablero-local/`)

```bash
cd tablero-local
python3 server.py --fuente ejemplo.json          # prueba con datos ficticios
python3 server.py --fuente "URL_DEL_JSON"         # con una fuente real
```

Abre `http://localhost:8080/#alcaldias/milagro-guayas`. Si la fuente tiene otro formato, ajusta `adapter.js`. Detalles en `tablero-local/LEEME.txt`.

## Publicar con GitHub Pages

En el repositorio: Settings › Pages › Branch `main` / carpeta `/ (root)`. El verificador queda en `https://<usuario>.github.io/<repo>/verificador/`.
