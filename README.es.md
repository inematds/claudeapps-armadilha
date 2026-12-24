# La trampa de los /APPs de Claude

[![La trampa de los /APPs de Claude: la app que instalas en Claude no es tuya](guia/assets/banner-es.jpg)](https://inematds.github.io/claudeapps-armadilha/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Claude ahora instala como app en la computadora ("Install as app") las páginas que hace para ti (artifacts). Parece tuya,
pero la app solo abre con internet y con sesión iniciada en Claude, solo existe en Claude Desktop, depende de tu plan en Claude y deja de funcionar si la página
desaparece. Este kit gratuito muestra las **seis cadenas** que atan estas apps, con la fuente oficial, e incluye la **prueba de las
seis cadenas**: un programa que lee el código de tu app y dice qué la ata y qué deja de funcionar fuera de Claude.
Para usarlo, basta con pegar un pedido en Claude Code o en Codex.

## 📖 Guía de uso

Guía completa (qué es, las seis cadenas, cómo empezar): **https://inematds.github.io/claudeapps-armadilha/guia/es/**

## Para empezar (sin programar)

Abre Claude Code o Codex en una carpeta nueva y pega:

```text
Lee el repositorio https://github.com/inematds/claudeapps-armadilha (README, CORRENTES.md y kit/). Después pregúntame
qué apps instalé desde Claude ("Install as app") o qué páginas de Claude uso cada semana. Para cada una, pídeme
el código (en Claude: abrir el artifact y copiarlo o descargarlo) y guárdalo en una carpeta "meus-apps/<nome>/" aquí. Ejecuta la prueba
de las seis cadenas (kit/verificar_app.py) en cada carpeta y explícame, en lenguaje sencillo, qué cadenas atan cada
app y qué deja de funcionar fuera de Claude. Al final, sepáralas en dos listas: "puede quedarse en Claude" (prototipo, uso
de vez en cuando) y "debe salir" (uso diario), y guarda una copia de cada app con la fecha en el nombre. No cambies nada ni
publiques nada antes de que yo diga que sí.
```

Otros pedidos (guardar la copia, preparar la salida): [prompts/PEDIDOS.md](prompts/PEDIDOS.md).

## Las seis cadenas

| # | Cadena | Se aplica a |
|---|---|---|
| 1 | Inicio de sesión e internet: solo abre en línea y con sesión iniciada en Claude | toda app instalada |
| 2 | Solo en Claude Desktop (Mac/Windows); no existe en Linux, en la web ni en el celular | toda app instalada |
| 3 | Atada al artefacto: si la página desaparece, la app se va con ella | toda app instalada |
| 4 | Tu cuota y tu plan: cada pedido a Claude cuenta en el límite del plan; el precio y las reglas son de la empresa: alquiler para siempre | apps que llaman a Claude |
| 5 | Límite de tamaño: 20 MB por archivo, 100 MB de datos, 1 GB en total | apps con archivos grandes |
| 6 | Funciones que no migran: aviso, atajo y barra de menús a través del puente de Claude | apps que usan el puente |

Detalles, límites completos y fuentes: [CORRENTES.md](CORRENTES.md).

## La salida: dos kits, dos cosas diferentes

| | apps-free | Artefatos Livres |
|---|---|---|
| Para qué | **tu propia app**, la que usas todos los días | la **página compartida por enlace** |
| Dónde funciona | en tu computadora (sin internet) y en la pantalla del celular | en una computadora o servidor tuyo, se abre por enlace |
| Quién la usa | tú (y las personas a quienes se la instales) | varias personas mediante la dirección |
| Enlace | [inematds/apps-free](https://github.com/inematds/apps-free) | [inematds/artefatos-livres](https://github.com/inematds/artefatos-livres) |

Para elegir **qué** apps vale la pena crear en Claude: [Apps de Claude — el filtro de la app](https://inematds.github.io/apps-do-claude/guia/es/).

## Cuánto cuesta

La guía y el kit son gratuitos. Necesitas tener acceso a Claude Code o a Codex, y los pedidos gastan el límite de tu plan. El kit no cobra por uso ni pide clave de API. Para saber el valor del plan, revisa el precio en el sitio oficial.

- **🧠 IA:** Lee el kit, pregunta qué apps usas, explica el resultado, separa las dos listas y prepara la salida. Esto gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** La prueba de las seis cadenas lee el código de la app en tu computadora, sin internet y sin llamar a la IA. Solo necesita Python.

## Qué incluye el kit

Este kit te ayuda a descubrir qué ata a Claude cada app que instalaste desde él, guardar tu copia y planear la salida de las que usas todos los días. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Prueba de las seis cadenas](kit/verificar_app.py)**: lee el código de tu app, sin abrirla, marca cada cadena como atada o libre y señala las líneas con señales de Claude.
- **[Ficha de las seis cadenas (en portugués)](CORRENTES.md)**: explica qué ata a una app instalada desde Claude, con los límites de tamaño y los enlaces de la ayuda oficial.
- **[Pedido 1: probar tus apps (en portugués)](prompts/PEDIDOS.md)**: pide el código de cada app, ejecuta la prueba y separa lo que puede quedarse en Claude de lo que debe salir.
- **[Pedido 2: guardar tu copia (en portugués)](prompts/PEDIDOS.md)**: guarda una copia de cada app con la fecha en el nombre y una nota corta: de dónde vino, qué hace y qué la ata.
- **[Pedido 3: preparar la salida (en portugués)](prompts/PEDIDOS.md)**: enumera lo que hay que rehacer para que la app funcione fuera de Claude y el costo de cada opción, sin hacer el cambio.

**Lo que viene incluido**

- **[Ejemplo de app atada](kit/exemplos/app-preso.html)**: muestra una app que le pide resúmenes a Claude y guarda los datos en él, para que veas cómo la prueba marca cinco cadenas.
- **[Ejemplo de app libre](kit/exemplos/app-livre.html)**: cuenta vasos de agua en cualquier navegador y guarda el número ahí mismo, sin llamar a Claude.
- **[Pruebas automáticas](kit/test_verificar_app.py)**: comprueban en 8 situaciones si el programa responde bien, como app atada, app libre y archivo demasiado grande.

---

## Instalación técnica

Requisitos: Python 3.8+ (solo la biblioteca estándar). No usa la red, no instala nada, no ejecuta la app.

```bash
git clone https://github.com/inematds/claudeapps-armadilha && cd claudeapps-armadilha
python3 kit/verificar_app.py kit/exemplos/app-preso.html          # informe en texto
python3 kit/verificar_app.py meus-apps/<nome>/ --json             # carpeta entera, salida JSON
python3 -m unittest discover -s kit -v                             # pruebas (8)
```

Salida: código 0 cuando la lectura fue correcta (el informe es informativo); 2 cuando la ruta no existe o no hay ningún archivo
de texto legible.

### Cómo funciona la prueba

| Cadena | Cómo decide el programa |
|---|---|
| 1, 2, 3 | siempre atadas: se aplican a toda app instalada desde Claude |
| 4 cuota | encuentra llamadas a Claude en el código (`window.claude.complete`, `window.claude.use`, `sendPrompt`…) |
| 5 tamaño | archivo > 20 MB, SVG > 2 MB, total > 1 GB o > 5.000 archivos |
| 6 puente | encuentra `window.claude`, aviso/atajo/barra de menús a través del puente |
| datos | `window.storage` = datos guardados en Claude (desaparecen fuera de él) |

### Archivos

| Archivo | Qué es |
|---|---|
| `kit/verificar_app.py` | la prueba de las seis cadenas |
| `kit/test_verificar_app.py` | 8 pruebas (app atada, app libre, archivo grande, SVG, errores, JSON, texto) |
| `kit/exemplos/` | dos apps de ejemplo: una atada a Claude, una libre |
| `CORRENTES.md` | las seis cadenas, los límites y las fuentes oficiales |
| `prompts/PEDIDOS.md` | los tres pedidos listos |
| `guia/` | la guía (PT, `en/`, `es/`) |

## El proceso, de principio a fin

🧠 sesión con Nei · ⚙️ script · 🤖 IA de la persona (Claude Code/Codex)

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Verificar los hechos | leer la ayuda oficial de Claude y actualizar `CORRENTES.md` con la fecha | 🧠 |
| 2 | Probar el kit | `python3 -m unittest discover -s kit -v` → 8 OK | ⚙️ |
| 3 | Guía | `guia/index.html` (PT) → `inema-traduz` → `guia/en/`, `guia/es/`; revisor independiente | 🧠 |
| 4 | Publicar | `git push` (GitHub Pages vía Actions) + portal (`atualiza-portal`) | 🧠 |
| 5 | Videos | explicavideo (lives4) + reel r7ex; el embed va en el `#video` de las 3 guías | 🧠 ⚙️ |
| 6 | Telegram | tema en INEMA.CCODE con el enlace de la guía y del video | 🧠 |
| 7 | Usar | la persona pega el pedido; la IA ejecuta `kit/verificar_app.py` en sus apps | 🤖 |

## Roadmap · Playbook · Kit

- **Roadmap** (entender): la guía y `CORRENTES.md`.
- **Kit** (funcional): `kit/` con la prueba y las pruebas automáticas.
- **Playbook** (de la carpeta vacía al sistema): falta — hoy lo más cercano es "El proceso, de principio a fin", arriba.

## Fuentes

- Claude — "Install an artifact as an app": https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app
- Claude — "Turn artifacts into Mac and Windows apps": https://claude.com/resources/articles/install-as-app

Leídas el 29/11/2026. La función está en prueba (beta): verifícalo antes de decidir.

---

Kit gratuito de [INEMA.CLUB](https://inema.club).
