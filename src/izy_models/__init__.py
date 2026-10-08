"""Rutas a los modelos locales que trae este paquete.

Solo datos: no importa onnxruntime ni faster-whisper. Quien consume el paquete
lee estas carpetas con sus propias librerías.
"""
from importlib.resources import files

__version__ = "1.0.0"

_MODELS = files(__name__) / "models"

# bge-m3 exportado a ONNX. Trae solo la variante int8 (RAG_MODEL_VARIANT=int8),
# con tokenizer.json y rag_model.json en la raíz.
BGE_M3_DIR = str(_MODELS / "bge-m3-onnx")

# PP-OCRv5 latin: reconocimiento (rec.onnx) y diccionario (dict.txt) para RapidOCR.
OCR_DIR = str(_MODELS / "ocr" / "ppocrv5-latin")

# Whisper base en formato faster-whisper (CTranslate2, int8).
WHISPER_DIR = str(_MODELS / "whisper-base")
