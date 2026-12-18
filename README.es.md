# ARA 1602 — Molecule Builder Lab

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Pensamiento de bolas y varillas, honestidad de hoja de cálculo: átomos, masa, composición.

## Qué hace

Interpreta una fórmula química — con paréntesis, p. ej. Ca(OH)2 — y reporta átomos por elemento, total de átomos, masa molar, composición en masa porcentual, notación de Hill (CH3COOH se vuelve C2H4O2) y estimación de orden de enlace (suma de valencias típicas / 2; el doble enlace cuenta dos veces). Cubre 30 elementos comunes con pesos atómicos estándar.

![Captura de la interfaz](assets/print.png)

![Gráfico generado por el propio código](assets/grafico.svg)

## Demo

```sh
./bin/ara1602 demo
./bin/ara1602 build exemplo/molecula.json
```

La demo construye la glucosa, C6H12O6: 24 átomos, masa molar 180,156 g/mol (C 72,07, H 6,05, O 95,99), estimación de enlaces 24.

## Cómo ejecutarlo

```sh
make test
make demo
make serve   # http://127.0.0.1:16020
```

The web interface is fully trilingual (English by default, Português and
Español in the EN/PT/ES selector; the choice is saved in localStorage).
A interface web é trilíngue completa (inglês padrão, português e espanhol no
seletor EN/PT/ES, preferência salva). La interfaz web es trilingüe completa
(inglés por defecto, portugués y español en el selector EN/PT/ES).

## API (solo local)

| Route | Description |
|---|---|
| `GET /` | Trilingual web interface |
| `GET /api/health` | `{"ok":true,"agente":"ara1602","porta":16020}` |
| `GET /api/demo` | Deterministic offline demo (JSON) |
| `POST /api/build` | Main analysis (JSON in, JSON out) |

## Pruebas

```sh
make check
```

Tests cover the domain core, the three interface languages (same i18n keys in
EN/PT/ES, selector, linked READMEs) and the deterministic chart.

## Privacidad

Local-first: binds only to `127.0.0.1:16020`, standard library only, zero
dependencies, no external network, no CDN, no telemetry, no account.

## Límites honestos

Solo 30 elementos; sin cargas, isótopos, hidratos con punto ni información de estructura/isómeros: la fórmula sola no dice cómo se conectan los átomos. La estimación de enlaces asume valencias típicas y falla con iones, metales y valencias inusuales; está etiquetada como estimación en toda salida.

Herramienta educativa: conocer la masa de una fórmula no dice nada sobre seguridad. Nunca manipules, mezcles ni pruebes químicos según esta salida.

## Licencia

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
