# -*- coding: utf-8 -*-
#
# Gera o arquivo .nvda-addon a partir da pasta addon/.
# Copyright (C) 2026 Lucas Antonio Ferreira de Oliveira
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# SPDX-License-Identifier: GPL-2.0-only

"""Uso: python gerar_complemento.py

Lê a versão do addon/manifest.ini e grava dist/voznativa-VERSAO.nvda-addon.
Vão junto, na raiz do pacote, a licença (COPYING), o aviso de origem (NOTICE.md) e
as licenças de terceiros (LICENCAS-TERCEIROS.txt). Ficam de fora arquivos gerados pelo Python (__pycache__, .pyc) e o dosvox.ini,
que o complemento cria sozinho na primeira vez que é usado.
"""

import os
import re
import zipfile

RAIZ = os.path.dirname(os.path.abspath(__file__))
ORIGEM = os.path.join(RAIZ, "addon")
DESTINO = os.path.join(RAIZ, "dist")
AVISOS = ("COPYING", "NOTICE.md", "LICENCAS-TERCEIROS.txt")


def versao():
    with open(os.path.join(ORIGEM, "manifest.ini"), encoding="utf-8") as arquivo:
        achado = re.search(r'^version\s*=\s*"?([^"\n]+)"?', arquivo.read(), re.MULTILINE)
    if not achado:
        raise SystemExit("Não encontrei a versão no manifest.ini.")
    return achado.group(1).strip()


def ignorar(nome):
    return nome == "__pycache__" or nome.endswith(".pyc") or nome.lower() == "dosvox.ini"


def main():
    os.makedirs(DESTINO, exist_ok=True)
    saida = os.path.join(DESTINO, "voznativa-%s.nvda-addon" % versao())
    with zipfile.ZipFile(saida, "w", zipfile.ZIP_DEFLATED) as pacote:
        for pasta, subpastas, arquivos in os.walk(ORIGEM):
            subpastas[:] = sorted(s for s in subpastas if not ignorar(s))
            for nome in sorted(arquivos):
                if ignorar(nome):
                    continue
                caminho = os.path.join(pasta, nome)
                pacote.write(caminho, os.path.relpath(caminho, ORIGEM))
        for nome in AVISOS:
            pacote.write(os.path.join(RAIZ, nome), nome)
    print("Complemento gerado:", saida)


if __name__ == "__main__":
    main()
