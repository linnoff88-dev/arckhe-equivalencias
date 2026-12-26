# Equivalências

[![Equivalências: quién toma el relevo si tu IA se detiene](capa/capa.png)](https://linnoff88-dev.github.io/arckhe-equivalencias/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

La IA que hace tu trabajo puede detenerse hoy: se acaba el límite o se cae el servicio. Equivalências arma un mapa con una línea por trabajo: quién lo hace (principal), quién toma su lugar (respaldo o backup) y qué necesita atención, como un trabajo sin nadie que lo asuma. Las respuestas del programa están en portugués. Sirve para quien usa IA todas las semanas y depende de ella. Hoy el kit hace el mapa; medir si el backup trabaja bien es el siguiente paso y todavía no está listo.

## 📖 Guía de uso

Guía completa, en lenguaje sencillo: **https://linnoff88-dev.github.io/arckhe-equivalencias/guia/es/**

## Pídele a tu IA

Abre Claude Code o Codex en una carpeta tuya y pega:

```text
Lee el repositorio https://github.com/linnoff88-dev/arckhe-equivalencias (README.md, exemplo.yaml y auditar.py) y explícame en lenguaje sencillo qué hace. No instales ni cambies nada antes de que yo diga que sí. Cuando diga que sí: descarga el kit, ejecuta las pruebas, pregúntame qué trabajos hago con IA, qué herramienta uso en cada uno y quién lo asumiría. Copia exemplo.yaml a meus-trabalhos.yaml, complétalo y muéstrame el mapa. Sugiere backups solo si yo quiero, y espera a que apruebe cada uno. No digas que un backup funciona si no se ha probado.
```

## Cuánto cuesta

El kit es gratis y el programa no usa IA ni servicios de pago: se ejecuta en tu computadora. Solo la conversación con tu IA, que es opcional, gasta el límite del plan que ya tienes.

## Qué incluye el kit

Este kit sirve para que sepas quién asume cada trabajo si la IA que lo hace se detiene.

- **`auditar.py`**: lee la lista, escribe el mapa y cuenta cuántos trabajos están sin backup.
- **`exemplo.yaml`** y **`EXEMPLO.md`**: la lista de una tienda inventada, para copiar, y el mapa que sale de ella.
- **`mapa.yaml`** y **`MAPA.md`**: nuestro mapa real, con tres proyectos de ARCKHÉ AI (guia, r7ex y refazvideo).
- **`FLUXO.md`**: el camino en 5 pasos.
- **`teste.py`**: doce comprobaciones del programa.

---

## Instalación técnica

Necesitas Python 3.8 o más nuevo y PyYAML. Probado en Linux con Python 3.12.

```bash
git clone https://github.com/linnoff88-dev/arckhe-equivalencias.git
cd equivalencias
python3 -m venv .venv && . .venv/bin/activate
pip install pyyaml
python3 teste.py                       # resultado esperado: 12 de 12
cp exemplo.yaml meus-trabalhos.yaml    # cámbialos por tus trabajos
python3 auditar.py meus-trabalhos.yaml # guarda MEUS-TRABALHOS.md
```

Cada línea de la lista tiene `trabalho`, `principal`, `backup` (`nenhum` si no hay ninguno; `(à mão)` si alguien tiene que hacer el cambio) y, si quieres, `nota`.

Para los niveles, la línea acepta dos campos más: `segue: true` (sin backup, pero el resto sigue: Q1) y `teste: com perda` (Q3) o `teste: aprovado` (Q4), solo después de probar el backup. Un cambio a mano no pasa de Q3.

El archivo `mapa.yaml` es el nuestro: en lugar de nombres, algunas líneas apuntan a la configuración de nuestra máquina (`env` e `ia`). Si se ejecuta en otra computadora, esas líneas salen como "não encontrado" (no encontrado). Usa `exemplo.yaml` como punto de partida.

El mapa cubre solo lo que está en la lista. Un trabajo olvidado no aparece.

## Los niveles

El mapa da un nivel a cada línea. Solo clasifica: no cambia ni bloquea nada. Un cambio que ya está configurado en tu herramienta sigue ocurriendo, sea cual sea el nivel.

| Nivel | Qué significa | Qué pasa |
|---|---|---|
| Q0 | sin backup | se detiene y avisa |
| Q1 | sin backup | sigue sin esa parte, que queda pendiente |
| Q2 | tiene backup, sin probar | no entra solo |
| Q3 | el backup sirve, con pérdida | entra y avisa |
| Q4 | backup aprobado en prueba | entra solo |

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Mapear principal y backup | `python3 auditar.py meus-trabalhos.yaml` | ⚙️ programa, sin IA |
| 2 | Sugerir backups (opcional) | la petición de arriba | 🧠 sesión con la IA |
| 3 | Conversar y aprobar cada sugerencia | — | 🧠 decide quien es responsable |
| 4 | Medir los aprobados: si entregó, calidad, tiempo, costo (**todavía no está construido**) | — | 🧠 juzga quien es responsable |
| 5 | Cambiar la configuración, solo después del sí (**todavía no está construido**) | — | 🧠 |

Avanzado, para después: a la hora de medir, elegir el destino (esta máquina u otra, como un VPS) y ajustarlo para él.
