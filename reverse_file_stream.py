# reverse_file_stream.py
import os
import argparse
from pathlib import Path
from typing import Generator

def reverse_readline(
    path: str | Path,
    buf_size: int = 8192,
    encoding: str = "utf-8",
    errors: str = "replace"
) -> Generator[str, None, None]:
    """Générateur renvoyant les lignes du fichier de la fin vers le début."""
    p = Path(path)
    with p.open("rb") as f:
        f.seek(0, os.SEEK_END)
        file_size = f.tell()
        remainder = b""
        pointer = file_size
        while pointer > 0:
            read_size = min(buf_size, pointer)
            pointer -= read_size
            f.seek(pointer)
            chunk = f.read(read_size)
            parts = chunk.split(b"\n")
            # la première partie se concatène au reste précédent (incomplète)
            parts[-1] += remainder
            remainder = parts[0]
            for p in reversed(parts[1:]):
                yield p.decode(encoding, errors)
        # enfin la partie restante (le début du fichier)
        if remainder:
            yield remainder.decode(encoding, errors)

def reverse_to_file(
    input_path: str | Path,
    output_path: str | Path,
    buf_size: int = 8192,
    encoding: str = "utf-8",
    errors: str = "replace"
) -> None:
    """Écrit le fichier renversé dans output_path."""
    inp = Path(input_path)
    out = Path(output_path)
    with out.open("w", encoding=encoding, errors=errors) as f:
        for line in reverse_readline(inp, buf_size=buf_size, encoding=encoding, errors=errors):
            f.write(line)
            if not line.endswith("\n"):
                f.write("\n")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Renverser un fichier (mémoire-efficace).")
    parser.add_argument("input", help="Fichier d'entrée")
    parser.add_argument("-o", "--output", help="Fichier de sortie (défaut: input.reversed)", default=None)
    parser.add_argument("--buf", type=int, help="Taille du buffer en octets", default=8192)
    args = parser.parse_args()

    inp = Path(args.input)
    out = Path(args.output) if args.output else inp.with_name(inp.name + ".reversed")

    reverse_to_file(inp, out, buf_size=args.buf)
    print(f"Écrit {out}")
