#!/usr/bin/env python3
"""Passo 1: mapeia principal e backup de cada trabalho e grava o mapa em Markdown. Só lê; não usa IA nem cota.

Uso: python3 auditar.py [arquivo.yaml]      (sem arquivo: mapa.yaml -> MAPA.md; exemplo.yaml -> EXEMPLO.md)
"""
import datetime
import re
import sys
from pathlib import Path

import yaml

AQUI = Path(__file__).resolve().parent
MODELOS = Path.home() / ".config/arckhe/modelos.env"


def ler_env():
    if not MODELOS.exists():  # só faz falta para trabalho com "env" ou "ia" no mapa
        return {}
    pares = (l.split("=", 1) for l in MODELOS.read_text().splitlines() if "=" in l and not l.startswith("#"))
    return {k.strip(): v.strip() for k, v in pares}


def nome(env, motor, modelo="", esforco=""):
    """Nome legível; troca nível (TOPO, SUPER...) pelo modelo real do modelos.env."""
    if modelo in ("SUPER", "TOPO", "EXECUTOR", "MENOR"):
        chave = f"INEMA_{motor.upper()}_{modelo}"
        modelo, esforco = env.get(chave, "?"), env.get(f"{chave}_EFFORT", "") if esforco in ("", modelo) else esforco
    return legivel(motor, modelo, esforco)


def legivel(motor, modelo="", esforco=""):
    """claude claude-opus-5-6 low -> Claude Opus 5.6, low"""
    m = re.sub(r"^claude-(\w+)-(\d+)-(\d+)$", lambda g: f"Claude {g[1].title()} {g[2]}.{g[3]}", modelo)
    if m == modelo:
        m = f"{motor.title()} {modelo}".strip()
    return f"{m}, {esforco}" if esforco else m


def do_env(env, uso):
    """(principal, backup, fornecedor do principal, fornecedor do backup)"""
    motor = env.get(f"INEMA_{uso}_MOTOR", "")
    if not motor:
        return "não encontrado", "nenhum", "", ""
    modelo = env.get(f"INEMA_{uso}_MODELO", "")
    if uso == "IMAGEM" and motor == "codex":
        modelo = env.get("INEMA_CODEX_IMAGEM", "")
    principal = nome(env, motor, modelo, env.get(f"INEMA_{uso}_EFFORT", ""))
    reserva = env.get(f"INEMA_{uso}_RESERVA", "")
    if reserva:
        partes = reserva.split(":")
        return principal, legivel(*partes), motor, partes[0]
    if uso == "REVISOR":  # fixo no revisor.py: cai no outro motor
        outro = "codex" if motor == "claude" else "claude"
        return principal, nome(env, outro, "SUPER" if outro == "codex" else "TOPO"), motor, outro
    return principal, "nenhum", motor, ""


def da_ia(env, arquivo, etapa):
    arquivo = Path(arquivo).expanduser()
    if not arquivo.exists():
        return "não encontrado", "nenhum", "", ""
    e = yaml.safe_load(arquivo.read_text())["etapas"][etapa]
    principal = nome(env, e["motor"], e["modelo"], e.get("esforco", ""))
    a = e.get("alternativa")
    if not a:
        return principal, "nenhum", e["motor"], ""
    return principal, nome(env, a["motor"], a["modelo"], a.get("esforco", "")), e["motor"], a["motor"]


def main():
    arquivo = Path(sys.argv[1]) if len(sys.argv) > 1 else AQUI / "mapa.yaml"
    if not arquivo.exists():
        sys.exit(f"Não achei {arquivo}. Copie o exemplo.yaml e troque pelos seus trabalhos.")
    env, mapa = ler_env(), yaml.safe_load(arquivo.read_text())
    avisos = mapa.get("avisos") or {}
    saida = ["# Mapa de principal e backup", "",
             f"Gerado por `auditar.py` em {datetime.datetime.now():%d/%m/%Y %H:%M}. Destino: {mapa.get('destino', 'esta máquina')}.", ""]
    for projeto, trabalhos in mapa["projetos"].items():
        saida += [f"## {projeto}", "", "| Trabalho | Principal | Backup | Nível | Atenção |", "|---|---|---|---|---|"]
        sem, niveis = 0, [0] * 5
        for t in trabalhos:
            if "env" in t:
                p, b, fp, fb = do_env(env, t["env"])
            elif "ia" in t:
                p, b, fp, fb = da_ia(env, mapa["ia_yaml"][projeto], t["ia"])
            else:
                p, b = t["principal"], t["backup"]
                fp, fb = p.split()[0], b.split()[0]  # a primeira palavra é a empresa ou o programa
            aviso = []
            if b == "nenhum":
                aviso.append("sem backup")
                sem += 1
            elif "à mão" in b:
                aviso.append("troca manual")
            if b == p:
                aviso.append("backup igual ao principal")
            elif fp and fp == fb:
                aviso.append("mesmo fornecedor e mesma conta" if fp == "claude" else "mesmo fornecedor")
            aviso += [f"{quem} {o_que}" for quem, o_que in avisos.items() if b.startswith(quem)]
            # Q0 e Q1 dependem de haver backup; Q3 e Q4 só depois de um teste anotado no mapa
            if b == "nenhum" or b == p:
                n = 1 if t.get("segue") else 0
            else:
                n = {"com perda": 3, "aprovado": 4}.get(t.get("teste"), 2)
                if "à mão" in b:
                    n = min(n, 3)  # troca à mão nunca "entra sozinho"
            niveis[n] += 1
            if "nota" in t:
                aviso.append(t["nota"])
            saida.append(f"| {t['trabalho']} | {p} | {b} | Q{n} | {'; '.join(aviso)} |")
        saida += ["", f"{len(trabalhos)} trabalhos, {sem} sem backup.",
                  "Níveis: " + " · ".join(f"Q{i}: {q}" for i, q in enumerate(niveis)) + ".", ""]
    saida += ["## O que cada nível quer dizer", "", "| Nível | Quer dizer | O que acontece |", "|---|---|---|",
              "| Q0 | sem backup | para e avisa |",
              "| Q1 | sem backup | continua sem aquela parte, que fica pendente |",
              "| Q2 | tem backup, não testado | não entra sozinho |",
              "| Q3 | o backup serve, com perda | entra e avisa |",
              "| Q4 | backup aprovado em teste | entra sozinho |", "",
              "O mapa só classifica: ele não troca nada sozinho.", ""]
    arquivo.with_name(arquivo.stem.upper() + ".md").write_text("\n".join(saida))
    print("\n".join(saida))


if __name__ == "__main__":
    main()
