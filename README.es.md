[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

# ARA 1754 — Constructor de Rutina de Gimnasia

![logo](assets/logo.svg)

**D más E, elemento a elemento.** Dificultad, ejecución y nota total bajo las siluetas de los aparatos — local y privado.

## Qué hace

- Nota D de los ocho elementos que cuentan más el bono de conexión
- Nota E de 10 menos deducciones de ejecución, y el total
- Franja de nivel por aparato y vista elemento a elemento

## Demostración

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

![Captura de pantalla](assets/print.png)

## Gráfico

![Gráfico](assets/grafico.svg)

## Cómo ejecutar

Cero dependencias (solo biblioteca estándar de Python). El servidor escucha solo en `127.0.0.1:17540`.

```console
./bin/ara1754 demo
./bin/ara1754 build exemplo/routine.json
./bin/ara1754 grafico assets/grafico.svg
./bin/ara1754 serve   # http://127.0.0.1:17540
make check
```

## API

`GET /api/health` → `{"ok":true,"agente":"ara1754","porta":17540}` · `GET /api/demo` · `POST /api/build` con el formato JSON del ejemplo.

## Pruebas

`make check` ejecuta la suite de pruebas (núcleo, API, diccionarios trilingües de la interfaz y READMEs), regenera el gráfico y lo compara byte a byte, y ejecuta la demo y el archivo de ejemplo.

## Privacidad

Local y privado: sin llamadas de red, sin CDN, sin telemetría. Tus entradas nunca salen de esta máquina; la preferencia de idioma queda en `localStorage`.

## Límites honestos

Modelo de puntuación simplificado — no es el código oficial ni orientación técnica o médica. Entrena con supervisión cualificada, colchonetas y ayuda adecuadas.

## Licencia

MIT © 2026 allyxzs. Parte de la familia ARA (17xx Deporte).
