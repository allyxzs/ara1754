[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 1754 — Montador de Série de Ginástica

![logo](assets/logo.svg)

**D mais E, elemento a elemento.** Dificuldade, execução e nota total sob as silhuetas dos aparelhos — local e privado.

## O que faz

- Nota D dos oito elementos que contam mais o bônus de ligação
- Nota E de 10 menos deduções de execução, e o total
- Faixa de nível por aparelho e visão elemento a elemento

## Demonstração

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

![Captura de tela](assets/print.png)

## Gráfico

![Gráfico](assets/grafico.svg)

## Como rodar

Zero dependências (só biblioteca padrão de Python). O servidor escuta só em `127.0.0.1:17540`.

```console
./bin/ara1754 demo
./bin/ara1754 build exemplo/routine.json
./bin/ara1754 grafico assets/grafico.svg
./bin/ara1754 serve   # http://127.0.0.1:17540
make check
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1754","porta":17540}` · `GET /api/demo` · `POST /api/build` com o formato JSON do exemplo.

## Testes

`make check` roda a suíte de testes (núcleo, API, dicionários trilíngues da interface e READMEs), regenera o gráfico e compara byte a byte, e executa a demo e o arquivo de exemplo.

## Privacidade

Local e privado: sem chamadas de rede, sem CDN, sem telemetria. Suas entradas nunca saem desta máquina; a preferência de idioma fica no `localStorage`.

## Limites honestos

Modelo de pontuação simplificado — não é o código oficial nem orientação técnica ou médica. Treine com supervisão qualificada, colchões e ajuda adequados.

## Licença

MIT © 2026 allyxzs. Parte da família ARA (17xx Esporte).
