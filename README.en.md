# Equivalências

[![Equivalências: who takes over if your AI stops](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-equivalencias/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

The AI that does your work could stop today: your usage limit runs out, or the service goes down. Equivalências builds a map with one line per job: who does it (main), who takes over (backup) and what needs attention, such as a job with no one to take it over. The program's output is in Portuguese. It's for people who use AI every week and depend on it. Today the kit makes the map; measuring whether the backup does the job well is the next step and isn't ready yet.

## 📖 User guide

Full guide, in plain language: **https://linnoff88-dev.github.io/arckhe-equivalencias/guia/en/**

## Ask your AI

Open Claude Code or Codex in a folder of yours and paste:

```text
Read the repository https://github.com/linnoff88-dev/arckhe-equivalencias (README.md, exemplo.yaml and auditar.py) and explain to me in plain language what it does. Don't install or change anything before I say yes. Once I say yes: download the kit, run the tests, ask me which jobs I do with AI, which tool I use for each one and who would take over. Copy exemplo.yaml to meus-trabalhos.yaml, fill it in and show me the map. Only suggest backups if I want you to, and wait for me to approve each one. Don't say a backup works if it hasn't been tested.
```

## How much it costs

The kit is free, and the program doesn't use AI or any paid service: it runs on your computer. Only the conversation with your AI, which is optional, uses up the limit of the plan you already have.

## What's in the kit

This kit helps you know who takes over each job if the AI doing it stops.

- **`auditar.py`**: reads the list, writes the map and counts how many jobs have no backup.
- **`exemplo.yaml`** and **`EXEMPLO.md`**: a list for a made-up store, for you to copy, and the map it produces.
- **`mapa.yaml`** and **`MAPA.md`**: our real map, with three ARCKHÉ AI projects (guia, r7ex and refazvideo).
- **`FLUXO.md`**: the path in 5 steps.
- **`teste.py`**: twelve checks of the program.

---

## Technical installation

You need Python 3.8 or newer and PyYAML. Tested on Linux with Python 3.12.

```bash
git clone https://github.com/linnoff88-dev/arckhe-equivalencias.git
cd equivalencias
python3 -m venv .venv && . .venv/bin/activate
pip install pyyaml
python3 teste.py                       # expected: 12 de 12 (12 of 12)
cp exemplo.yaml meus-trabalhos.yaml    # replace with your own jobs
python3 auditar.py meus-trabalhos.yaml # writes MEUS-TRABALHOS.md
```

Each line in the list has `trabalho` (the job), `principal` (main), `backup` (`nenhum` if there is none; `(à mão)` if someone has to switch it manually) and, if you like, `nota` (a note).

For the levels, a line takes two more fields: `segue: true` (no backup, but the rest goes on: Q1) and `teste: com perda` (Q3) or `teste: aprovado` (Q4), only after testing the backup. A manual switch never goes above Q3.

The `mapa.yaml` file is ours: instead of names, some lines point to the configuration on our machine (`env` and `ia`). If you run it on another computer, those lines come out as "não encontrado" (not found). Use `exemplo.yaml` as your starting point.

The map only covers what's on the list. A forgotten job won't show up.

## The levels

The map gives each line a level. It only classifies: it neither switches nor blocks anything. A switch already set up in your tool keeps happening, whatever the level.

| Level | Meaning | What happens |
|---|---|---|
| Q0 | no backup | stops and warns |
| Q1 | no backup | goes on without that part, which stays pending |
| Q2 | has a backup, not tested | does not step in on its own |
| Q3 | the backup works, with some loss | steps in and warns |
| Q4 | backup approved in a test | steps in on its own |

## The process, start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Map main and backup | `python3 auditar.py meus-trabalhos.yaml` | ⚙️ program, no AI |
| 2 | Suggest backups (optional) | the prompt above | 🧠 session with the AI |
| 3 | Discuss and approve each suggestion | — | 🧠 the owner decides |
| 4 | Measure the approved ones: delivery, quality, time, cost (**not built yet**) | — | 🧠 the owner judges |
| 5 | Change the configuration, only after a yes (**not built yet**) | — | 🧠 |

Advanced, for later: when it's time to measure, choose the target (this machine or another one, such as a VPS) and adjust for it.
