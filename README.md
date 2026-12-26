# Equivalências

[![Equivalências: quem assume se a sua IA parar](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-equivalencias/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

A IA que faz o seu trabalho pode parar hoje: o limite acaba, o serviço cai. O Equivalências monta um mapa com uma linha por trabalho: quem faz (principal), quem assume no lugar (backup) e o que merece atenção, como um trabalho sem ninguém para assumir. Serve para quem usa IA toda semana e depende dela. Hoje o kit faz o mapa; medir se o backup trabalha bem é o próximo passo e ainda não está pronto.

## 📖 Guia de uso

Guia completo, em linguagem simples: **https://linnoff88-dev.github.io/arckhe-equivalencias/guia/**

## Peça para a sua IA

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o repositório https://github.com/linnoff88-dev/arckhe-equivalencias (README.md, exemplo.yaml e auditar.py) e me explique em linguagem simples o que ele faz. Não instale nem mude nada antes do meu sim. Com o meu sim: baixe o kit, rode os testes, me pergunte quais trabalhos eu faço com IA, qual ferramenta uso em cada um e quem assumiria. Copie o exemplo.yaml para meus-trabalhos.yaml, preencha e me mostre o mapa. Só sugira backups se eu quiser, e espere eu aprovar cada um. Não diga que um backup funciona sem ter sido testado.
```

## Quanto custa

O kit é grátis e o programa não usa IA nem serviço pago: roda no seu computador. Só a conversa com a sua IA, que é opcional, gasta o limite do plano que você já tem.

## O que vem no kit

Este kit serve para você saber quem assume cada trabalho se a IA que faz ele parar.

- **`auditar.py`**: lê a lista, escreve o mapa e conta quantos trabalhos estão sem backup.
- **`exemplo.yaml`** e **`EXEMPLO.md`**: lista de uma loja inventada, para copiar, e o mapa que sai dela.
- **`mapa.yaml`** e **`MAPA.md`**: o nosso mapa de verdade, com três projetos do ARCKHÉ AI (guia, r7ex e refazvideo).
- **`FLUXO.md`**: o caminho em 5 passos.
- **`teste.py`**: doze conferências do programa.

---

## Instalação técnica

Precisa de Python 3.8 ou mais novo e do PyYAML. Testado em Linux com Python 3.12.

```bash
git clone https://github.com/linnoff88-dev/arckhe-equivalencias.git
cd equivalencias
python3 -m venv .venv && . .venv/bin/activate
pip install pyyaml
python3 teste.py                       # esperado: 12 de 12
cp exemplo.yaml meus-trabalhos.yaml    # troque pelos seus trabalhos
python3 auditar.py meus-trabalhos.yaml # grava MEUS-TRABALHOS.md
```

Cada linha da lista tem `trabalho`, `principal`, `backup` (`nenhum` se não houver; `(à mão)` se alguém precisa trocar) e, se quiser, `nota`.

Para os níveis, a linha aceita mais dois campos: `segue: true` (sem backup, mas o resto segue: Q1) e `teste: com perda` (Q3) ou `teste: aprovado` (Q4), só depois de testar o backup. Troca à mão não passa de Q3.

O `mapa.yaml` é o nosso: em vez de nomes, algumas linhas apontam para a configuração da nossa máquina (`env` e `ia`). Rodado em outro computador, essas linhas saem como "não encontrado". Use o `exemplo.yaml` como ponto de partida.

O mapa cobre só o que está na lista. Trabalho esquecido não aparece.

## Os níveis

O mapa dá um nível a cada linha. Ele só classifica: não troca nem bloqueia nada. Uma troca que já está configurada na sua ferramenta continua acontecendo, qualquer que seja o nível.

| Nível | Quer dizer | O que acontece |
|---|---|---|
| Q0 | sem backup | para e avisa |
| Q1 | sem backup | continua sem aquela parte, que fica pendente |
| Q2 | tem backup, não testado | não entra sozinho |
| Q3 | o backup serve, com perda | entra e avisa |
| Q4 | backup aprovado em teste | entra sozinho |

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Mapear principal e backup | `python3 auditar.py meus-trabalhos.yaml` | ⚙️ programa, sem IA |
| 2 | Sugerir backups (opcional) | pedido acima | 🧠 sessão com a IA |
| 3 | Conversar e aprovar cada sugestão | — | 🧠 o dono decide |
| 4 | Medir os aprovados: entregou, qualidade, tempo, custo (**ainda não construído**) | — | 🧠 o dono julga |
| 5 | Mudar a configuração, só depois do sim (**ainda não construído**) | — | 🧠 |

Avançado, depois: na hora de medir, escolher o destino (esta máquina ou outra, como uma VPS) e ajustar para ele.
