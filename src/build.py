#!/usr/bin/env python3
"""Inline every font and image into a single self-contained index.html.

    python3 src/build.py

Reads  src/template.html  +  src/fonts/*.woff2  +  src/img/*.webp
Writes index.html at the repo root.
"""
import base64
import pathlib

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent


def data_uri(path: pathlib.Path, mime: str) -> str:
    return "data:%s;base64,%s" % (mime, base64.b64encode(path.read_bytes()).decode())


def font(name: str) -> str:
    return data_uri(SRC / "fonts" / (name + ".woff2"), "font/woff2")


def img(name: str) -> str:
    return data_uri(SRC / "img" / (name + ".webp"), "image/webp")


def main() -> None:
    html = (SRC / "template.html").read_text()

    subs = {
        "__F_ARCHIVO__": font("archivo"),
        "__F_ARCHIVO_I__": font("archivo-italic"),
        "__F_ONEST__": font("onest"),
        "__IMG_HERO__": img("hero"),
        "__IMG_TRUST__": img("trust"),
    }
    for i in (1, 2, 3):
        subs["__IMG_S%d__" % i] = img("s%d" % i)
        subs["__IMG_C%d__" % i] = img("c%d" % i)
        subs["__IMG_G%d__" % i] = img("g%d" % i)
        subs["__IMG_F%d__" % i] = img("f%d" % i)
    for i in range(1, 9):
        subs["__IMG_GAL%d__" % i] = img("gal%d" % i)

    for token, uri in subs.items():
        html = html.replace(token, uri)

    leftover = [t for t in subs if t in html]
    if leftover:
        raise SystemExit("unreplaced tokens: %s" % leftover)
    for prefix in ("__IMG_", "__F_", "__PH_"):
        if prefix in html:
            raise SystemExit("stray %s token remains" % prefix)

    out = ROOT / "index.html"
    out.write_text(html)
    print("wrote %s (%d KB)" % (out.name, len(html) // 1024))


if __name__ == "__main__":
    main()
