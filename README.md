[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 1754 — Gymnastics Routine Builder

![logo](assets/logo.svg)

**D plus E, element by element.** Difficulty, execution and total score under the apparatus silhouettes — local and private.

## What it does

- D score from the eight counting elements plus connection bonus
- E score from 10 minus execution deductions, and the total
- Apparatus-aware grade band and an element-by-element view

## Demo

```console
$ ./bin/ara1754 demo
mount      value 0.45
acro_line  value 0.60
dance      value 0.50
turn       value 0.45
leap       value 0.50
dismount   value 0.55
D 4.30 + E 8.80 = 13.10 | counting 8/9 elements
apparatus beam | connection 0.30 | deductions 1.20 | grade: strong
```

![Screenshot](assets/print.png)

## Chart

![Chart](assets/grafico.svg)

## How to run

Zero dependencies (Python standard library only). The server binds only to `127.0.0.1:17540`.

```console
./bin/ara1754 demo
./bin/ara1754 build exemplo/routine.json
./bin/ara1754 grafico assets/grafico.svg
./bin/ara1754 serve   # http://127.0.0.1:17540
make check
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1754","porta":17540}` · `GET /api/demo` · `POST /api/build` with the example JSON shape.

## Tests

`make check` runs the test suite (core math, API, trilingual UI dictionaries and READMEs), regenerates the chart and diffs it byte for byte, and runs the demo plus the example file.

## Privacy

Local and private: no network calls, no CDN, no telemetry. Your inputs never leave this machine; the language preference is kept in `localStorage`.

## Honest limits

Simplified scoring model — not the official code of points and not coaching or medical advice. Train under qualified supervision with proper mats and spotting.

## License

MIT © 2026 allyxzs. Part of the ARA family (17xx Sport).
