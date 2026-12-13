#!/usr/bin/env python3
"""Печатает первые 64 символа base64-тела RSA-ключа в формате PKCS#1.

Используется в CI для проверки, что в APK вшит именно тот ключ, который
реально попадает в OwpengramServers.java после ребрандинга. Ребрандинг
переводит SPKI -> PKCS#1, поэтому исходная вторая строка PEM (MIIBIjAN...)
в APK не встречается -- сканер должен искать PKCS#1-тело.
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from rebrand_android import pem_to_pkcs1  # noqa: E402


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: convert_pem_body.py <server-rsa-public.pem>", file=sys.stderr)
        return 2
    pem = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    pkcs1 = pem_to_pkcs1(pem)
    body = "".join(line.strip() for line in pkcs1.splitlines()
                   if line.strip() and not line.strip().startswith("-----"))
    print(body[:64])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
