#!/usr/bin/env python3
"""Aplica os icones binarios do TD Tech a partir do payload base64 em assets/.
Usado pelo workflow .github/workflows/td-tech-assets.yml porque a integracao
de envio so transporta texto. Apos aplicar, o payload e removido pelo workflow."""
import base64, glob, json, os, sys
root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
parts = sorted(glob.glob(os.path.join(root, 'tools/td-tech/assets/part-*.txt')))
if not parts:
    print('sem payload, nada a fazer'); sys.exit(0)
payload = json.loads(''.join(open(p).read() for p in parts))
for path, b64 in payload.items():
    dest = os.path.join(root, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, 'wb').write(base64.b64decode(b64))
    print('aplicado', path)
