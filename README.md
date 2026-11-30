# izy-models

Modelos locales del RAG de IzyTesting, empaquetados como wheel de Python (mismo
mecanismo que los modelos de spaCy). Solo datos: no trae código de inferencia.

| Modelo | Carpeta | Uso |
|---|---|---|
| bge-m3, ONNX int8 | `izy_models.BGE_M3_DIR` | Embeddings de texto (1024 dims) |
| arctic-embed-m-v2.0, ONNX int8 | `izy_models.ARCTIC_M_V2_DIR` | Embeddings de texto (768 dims, prefijo `query: `) |
| PP-OCRv5 latin | `izy_models.OCR_DIR` | OCR en español (RapidOCR) |
| Whisper base, int8 (faster-whisper) | `izy_models.WHISPER_DIR` | Transcripción de audio/video |

## Instalación

El wheel (~583 MB; ~0.74 GB instalado) se publica como asset de cada
[release](https://github.com/jamesleonardomartinez/izy-models/releases), no en git:

```
izy-models @ https://github.com/jamesleonardomartinez/izy-models/releases/download/v1.0.0/izy_models-1.0.0-py3-none-any.whl#sha256=<sha256 del release>
```

En Docker conviene instalarlo en una capa propia, antes de copiar el código, para
que los cambios de código no vuelvan a descargarlo.

## Uso

```python
import izy_models

izy_models.BGE_M3_DIR   # .../izy_models/models/bge-m3-onnx (int8/model.onnx, tokenizer.json)
izy_models.ARCTIC_M_V2_DIR  # .../izy_models/models/arctic-m-v2-onnx (int8/model.onnx, tokenizer.json)
izy_models.OCR_DIR      # .../izy_models/models/ocr/ppocrv5-latin (rec.onnx, dict.txt)
izy_models.WHISPER_DIR  # .../izy_models/models/whisper-base
```

En ejecución los modelos se leen del disco; no hay acceso a red.

## Construir una versión nueva

```
python scripts/build_wheel.py [carpeta_origen]   # por defecto ~/.cache/izy-models
```

Copia los archivos a `src/izy_models/models/` (ignorado por git), genera
`dist/izy_models-<versión>-py3-none-any.whl` e imprime su `sha256`. Sube el wheel
como asset del release `v<versión>`.

## Licencias

El código del paquete es MIT. Los modelos conservan sus licencias (MIT y
Apache 2.0); ver `src/izy_models/licenses/`.
