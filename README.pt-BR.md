# ARA 1602 — Molecule Builder Lab

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Pensamento bola-e-vareta, honestidade de planilha: átomos, massa, composição.

## O que faz

Interpreta uma fórmula química — com parênteses, ex.: Ca(OH)2 — e reporta átomos por elemento, total de átomos, massa molar, composição em massa percentual, notação de Hill (CH3COOH vira C2H4O2) e estimativa de ordem de ligação (soma das valências típicas / 2; ligação dupla conta duas vezes). Cobre 30 elementos comuns com pesos atômicos padrão.

![Print da interface](assets/print.png)

![Gráfico gerado pelo próprio código](assets/grafico.svg)

## Demo

```sh
./bin/ara1602 demo
./bin/ara1602 build exemplo/molecula.json
```

A demo monta a glicose, C6H12O6: 24 átomos, massa molar 180,156 g/mol (C 72,07, H 6,05, O 95,99), estimativa de ligações 24.

## Como rodar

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

## API (somente local)

| Route | Description |
|---|---|
| `GET /` | Trilingual web interface |
| `GET /api/health` | `{"ok":true,"agente":"ara1602","porta":16020}` |
| `GET /api/demo` | Deterministic offline demo (JSON) |
| `POST /api/build` | Main analysis (JSON in, JSON out) |

## Testes

```sh
make check
```

Tests cover the domain core, the three interface languages (same i18n keys in
EN/PT/ES, selector, linked READMEs) and the deterministic chart.

## Privacidade

Local-first: binds only to `127.0.0.1:16020`, standard library only, zero
dependencies, no external network, no CDN, no telemetry, no account.

## Limites honestos

Só 30 elementos; sem cargas, isótopos, hidratos com ponto, nem informação de estrutura/isômeros — a fórmula sozinha não diz como os átomos se ligam. A estimativa de ligações assume valências típicas e erra para íons, metais e valências incomuns; ela é rotulada como estimativa em toda saída.

Ferramenta educacional: conhecer a massa de uma fórmula não diz nada sobre segurança. Nunca manipule, misture ou prove químicos com base nesta saída.

## Licença

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
