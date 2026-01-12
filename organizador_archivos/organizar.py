from __future__ import annotations

import argparse
from pathlib import Path


CATEGORIAS = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tiff"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx", ".csv", ".pptx", ".md"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".webm"],
    "Musica": [".mp3", ".wav", ".flac", ".aac", ".m4a", ".ogg"],
    "Codigo": [".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".json", ".yml", ".yaml"],
}

DEFAULT_OTROS = "Otros"


def build_extension_map(categorias: dict[str, list[str]]) -> dict[str, str]:
    ext_map: dict[str, str] = {}
    for categoria, exts in categorias.items():
        for ext in exts:
            ext_map[ext.lower()] = categoria
    return ext_map


def unique_destination(dest: Path) -> Path:
    """
    Evita sobrescribir: si existe, crea nombre con sufijo (1), (2), etc.
    """
    if not dest.exists():
        return dest

    stem = dest.stem
    suffix = dest.suffix
    parent = dest.parent

    i = 1
    while True:
        candidate = parent / f"{stem} ({i}){suffix}"
        if not candidate.exists():
            return candidate
        i += 1


def organizar(carpeta: Path, dry_run: bool = False, include_hidden: bool = False) -> int:
    if not carpeta.exists() or not carpeta.is_dir():
        raise SystemExit(f"La ruta no existe o no es carpeta: {carpeta}")

    ext_map = build_extension_map(CATEGORIAS)

    movidos = 0
    archivos = [f for f in carpeta.iterdir() if f.is_file()]

    for archivo in archivos:
        if not include_hidden and archivo.name.startswith("."):
            continue

        if archivo.name == Path(__file__).name:
            continue

        ext = archivo.suffix.lower()
        categoria = ext_map.get(ext, DEFAULT_OTROS)
        destino_dir = carpeta / categoria
        destino_dir.mkdir(exist_ok=True)

        destino = unique_destination(destino_dir / archivo.name)

        if dry_run:
            print(f"[DRY-RUN] {archivo.name} -> {categoria}/{destino.name}")
        else:
            archivo.rename(destino)
            print(f"Movido {archivo.name} -> {categoria}/{destino.name}")
            movidos += 1

    return movidos


def main():
    parser = argparse.ArgumentParser(
        description="Organizador de archivos por extensión. Mueve archivos a subcarpetas por tipo."
    )
    parser.add_argument(
        "carpeta",
        nargs="?",
        default=str(Path.home() / "Downloads"),
        help='Carpeta objetivo (por defecto: ~/Downloads). Recomendado probar con una carpeta "sandbox".',
    )
    parser.add_argument("--dry-run", action="store_true", help="Simula sin mover archivos.")
    parser.add_argument("--include-hidden", action="store_true", help="Incluye archivos ocultos (que empiezan con .).")

    args = parser.parse_args()
    carpeta = Path(args.carpeta).expanduser()

    movidos = organizar(carpeta, dry_run=args.dry_run, include_hidden=args.include_hidden)
    if args.dry_run:
        print("\nℹDRY-RUN terminado. No se movió ningún archivo.")
    else:
        print(f"\nListo. Archivos movidos: {movidos}")


if __name__ == "__main__":
    main()
