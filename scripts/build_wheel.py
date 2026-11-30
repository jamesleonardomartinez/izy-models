"""Copia los modelos al paquete y construye el wheel.

Los modelos no se versionan en git (pesan ~1.07 GB): viven solo dentro del
wheel, que se publica como asset de un GitHub Release.

Uso:
    python scripts/build_wheel.py [carpeta_origen]

La carpeta de origen por defecto es ~/.cache/izy-models (o IZY_MODELS_SRC).
"""
import hashlib
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEST = ROOT / "src" / "izy_models" / "models"

# (origen relativo, destino relativo). Solo lo que se usa en ejecución.
FILES = [
    ("bge-m3-onnx/int8/model.onnx", "bge-m3-onnx/int8/model.onnx"),
    ("bge-m3-onnx/tokenizer.json", "bge-m3-onnx/tokenizer.json"),
    ("bge-m3-onnx/rag_model.json", "bge-m3-onnx/rag_model.json"),
    ("arctic-m-v2-onnx/int8/model.onnx", "arctic-m-v2-onnx/int8/model.onnx"),
    ("arctic-m-v2-onnx/tokenizer.json", "arctic-m-v2-onnx/tokenizer.json"),
    ("arctic-m-v2-onnx/rag_model.json", "arctic-m-v2-onnx/rag_model.json"),
    ("ocr/ppocrv5-latin/rec.onnx", "ocr/ppocrv5-latin/rec.onnx"),
    ("ocr/ppocrv5-latin/dict.txt", "ocr/ppocrv5-latin/dict.txt"),
    ("whisper-base/model.bin", "whisper-base/model.bin"),
    ("whisper-base/config.json", "whisper-base/config.json"),
    ("whisper-base/tokenizer.json", "whisper-base/tokenizer.json"),
    ("whisper-base/vocabulary.txt", "whisper-base/vocabulary.txt"),
]


def main() -> None:
    default_src = os.environ.get("IZY_MODELS_SRC", Path.home() / ".cache" / "izy-models")
    src = Path(sys.argv[1] if len(sys.argv) > 1 else default_src)

    missing = [s for s, _ in FILES if not (src / s).is_file()]
    if missing:
        sys.exit(f"Faltan archivos en {src}: {', '.join(missing)}")

    shutil.rmtree(DEST, ignore_errors=True)
    for s, d in FILES:
        target = DEST / d
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / s, target)

    dist = ROOT / "dist"
    shutil.rmtree(dist, ignore_errors=True)
    shutil.rmtree(ROOT / "build", ignore_errors=True)
    subprocess.run(
        [sys.executable, "-m", "pip", "wheel", ".", "--no-deps", "-w", str(dist)],
        cwd=ROOT,
        check=True,
    )

    for wheel in dist.glob("*.whl"):
        digest = hashlib.sha256(wheel.read_bytes()).hexdigest()
        size_mb = wheel.stat().st_size / 1024 / 1024
        print(f"\n{wheel.name}  {size_mb:.1f} MB\nsha256={digest}")


if __name__ == "__main__":
    main()
