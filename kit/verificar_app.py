#!/usr/bin/env python3
"""Teste das seis correntes: lê o código de um app do Claude (o HTML do artefato, ou uma pasta
com os arquivos dele) e diz o que o prende ao Claude e o que para de funcionar fora dele.

Uso:
    python3 kit/verificar_app.py <arquivo.html | pasta> [--json]

Saída: código 0 sempre que a leitura deu certo (o relatório é informação, não erro);
2 quando o caminho não existe ou não tem nenhum arquivo de texto legível.
Só lê arquivos: não abre rede, não executa o app.
"""
import argparse
import json
import os
import re
import sys

LIMITE_ARQUIVO = 20 * 1024 * 1024        # 20 MB por arquivo enviado
LIMITE_SVG = 2 * 1024 * 1024             # 2 MB por SVG
LIMITE_TOTAL = 1024 * 1024 * 1024        # 1 GB de arquivos
LIMITE_QTD = 5000                        # arquivos

TEXTO = {".html", ".htm", ".js", ".mjs", ".css", ".json", ".jsx", ".ts", ".tsx", ".svg", ".md", ".txt"}

# (padrão, o que é, corrente)
SINAIS = [
    (r"window\.claude\.(use|complete|sendPrompt|ask)\b|\bclaude\.complete\s*\(", "chama o Claude de dentro do app", "cota"),
    (r"window\.claude\b", "usa a ponte do Claude (window.claude)", "ponte"),
    (r"window\.storage\b|\bclaude\.storage\b", "guarda dados no armazenamento do Claude", "artefato"),
    (r"\bnotif(y|ication)s?\b.*claude|claude.*\bnotif", "aviso na tela pelo Claude", "ponte"),
    (r"global[_ ]?shortcut|globalShortcut|menu[_ ]?bar|tray", "atalho global ou barra de menus", "ponte"),
    (r"https?://(claude\.ai|api\.anthropic\.com)", "fala com endereço do Claude/Anthropic", "login"),
    (r"\bmcp\b|connector|conector", "usa conector do Claude", "login"),
]


def ler_arquivos(caminho):
    if os.path.isfile(caminho):
        return [caminho]
    lista = []
    for raiz, _, nomes in os.walk(caminho):
        for n in nomes:
            lista.append(os.path.join(raiz, n))
    return sorted(lista)


def analisar(caminho):
    arquivos = ler_arquivos(caminho)
    achados, grandes, svgs_grandes = [], [], []
    total = 0
    lidos = 0
    for a in arquivos:
        tam = os.path.getsize(a)
        total += tam
        ext = os.path.splitext(a)[1].lower()
        if tam > LIMITE_ARQUIVO:
            grandes.append((a, tam))
        if ext == ".svg" and tam > LIMITE_SVG:
            svgs_grandes.append((a, tam))
        if ext not in TEXTO:
            continue
        try:
            with open(a, encoding="utf-8", errors="replace") as f:
                txt = f.read()
        except OSError:
            continue
        lidos += 1
        for n, linha in enumerate(txt.splitlines(), 1):
            for padrao, oque, corrente in SINAIS:
                if re.search(padrao, linha, re.I):
                    achados.append({"arquivo": os.path.relpath(a, caminho) if os.path.isdir(caminho) else os.path.basename(a),
                                    "linha": n, "sinal": oque, "corrente": corrente})
                    break
    if lidos == 0:
        return None

    correntes = {
        "login": {"nome": "Login e internet", "presa": True,
                  "porque": "Todo app instalado pelo Claude só abre online e com login no Claude."},
        "desktop": {"nome": "Só no Claude Desktop", "presa": True,
                    "porque": "Instala só no Claude Desktop, no Mac ou no Windows; não existe no Linux, na web nem no celular."},
        "artefato": {"nome": "Preso ao artefato", "presa": True,
                     "porque": "O app é o próprio artefato: se ele for apagado ou deixar de ser compartilhado, o app para."},
        "cota": {"nome": "Sua cota e o seu plano", "presa": False, "porque": ""},
        "tamanho": {"nome": "Limite de tamanho", "presa": False, "porque": ""},
        "ponte": {"nome": "Recursos que não migram", "presa": False, "porque": ""},
    }
    tipos = {a["corrente"] for a in achados}
    if "cota" in tipos:
        correntes["cota"].update(presa=True, porque="O app pede coisas ao Claude: cada uso conta no limite do seu plano.")
    else:
        correntes["cota"]["porque"] = "Não achei chamada ao Claude: usar o app não pesa no plano (construir pesou)."
    if "ponte" in tipos or "cota" in tipos:
        correntes["ponte"].update(presa=True, porque="Usa a ponte do Claude: fora dele essas partes param e precisam ser refeitas.")
    else:
        correntes["ponte"]["porque"] = "Não achei uso da ponte do Claude: o código roda num navegador comum."
    if "artefato" in tipos:
        correntes["artefato"]["porque"] += " Os dados ficam no armazenamento do Claude (até 100 MB): fora dele, somem."
    if grandes or svgs_grandes or total > LIMITE_TOTAL or len(arquivos) > LIMITE_QTD:
        correntes["tamanho"].update(presa=True, porque="Passa de um limite (20 MB por arquivo, 2 MB por SVG, 1 GB no total ou 5.000 arquivos).")
    else:
        correntes["tamanho"]["porque"] = "Cabe nos limites hoje (20 MB por arquivo, 1 GB no total)."

    presas = sum(1 for c in correntes.values() if c["presa"])
    return {
        "caminho": caminho, "arquivos": len(arquivos), "bytes": total,
        "correntes": correntes, "presas": presas, "achados": achados,
        "grandes": [{"arquivo": a, "bytes": t} for a, t in grandes + svgs_grandes],
        "veredito": ("pode sair do Claude sem refazer nada" if not correntes["ponte"]["presa"] and not correntes["cota"]["presa"]
                     and "artefato" not in tipos else "sair do Claude exige refazer as partes marcadas"),
    }


def imprimir(r):
    print(f"Teste das seis correntes: {r['caminho']} ({r['arquivos']} arquivo(s))")
    for chave in ("login", "desktop", "artefato", "cota", "tamanho", "ponte"):
        c = r["correntes"][chave]
        marca = "PRESO " if c["presa"] else "livre "
        print(f"  [{marca}] {c['nome']}: {c['porque']}")
    print(f"Correntes que prendem: {r['presas']} de 6")
    if r["achados"]:
        print("Onde no código:")
        for a in r["achados"][:30]:
            print(f"  {a['arquivo']}:{a['linha']}  {a['sinal']}")
    print(f"Veredito: {r['veredito']}.")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("caminho")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    if not os.path.exists(a.caminho):
        print(f"não achei: {a.caminho}", file=sys.stderr)
        return 2
    r = analisar(a.caminho)
    if r is None:
        print("nenhum arquivo de texto legível (html, js, css, json…)", file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        imprimir(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
