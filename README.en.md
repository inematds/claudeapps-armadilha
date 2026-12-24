# The Claude /APPs trap

[![The Claude /APPs trap: the app you install in Claude isn't yours](guia/assets/banner-en.jpg)](https://inematds.github.io/claudeapps-armadilha/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

Claude can now install the pages it makes for you (artifacts) as an app on your computer ("Install as app"). It looks like yours,
but the app only opens with internet access and a Claude login, only exists in Claude Desktop, depends on your Claude plan, and stops working if the page
disappears. This free kit shows the **six chains** that tie down these apps, with the official source, and includes the **six chains
test**: a program that reads your app's code and tells you what ties it down and what stops working outside Claude.
To use it, just paste a request into Claude Code or Codex.

## 📖 User guide

Full guide (what it is, the six chains, how to get started): **https://inematds.github.io/claudeapps-armadilha/guia/en/**

## Getting started (no coding)

Open Claude Code or Codex in a new folder and paste:

```text
Read the repository https://github.com/inematds/claudeapps-armadilha (README, CORRENTES.md and kit/). Then ask me
which apps I installed through Claude ("Install as app") or which Claude pages I use every week. For each one, ask me
for the code (in Claude: open the artifact and copy or download it) and save it in a folder "meus-apps/<nome>/" here. Run
the six chains test (kit/verificar_app.py) on each folder and explain to me, in plain language, which chains tie down each
app and what stops working outside Claude. At the end, split them into two lists: "can stay in Claude" (prototype,
occasional use) and "should move out" (daily use), and keep a copy of each app with the date in its name. Don't change
anything and don't publish anything before I say yes.
```

Other requests (keeping a copy, preparing the move out): [prompts/PEDIDOS.md](prompts/PEDIDOS.md).

## The six chains

| # | Chain | Applies to |
|---|---|---|
| 1 | Login and internet: only opens online and logged in to Claude | every installed app |
| 2 | Claude Desktop only (Mac/Windows); not available on Linux, the web or mobile | every installed app |
| 3 | Tied to the artifact: if the page disappears, the app goes with it | every installed app |
| 4 | Your quota and your plan: each request to Claude counts toward the plan limit; price and rules belong to the company: rent forever | apps that call Claude |
| 5 | Size limit: 20 MB per file, 100 MB of data, 1 GB in total | apps with large files |
| 6 | Features that don't migrate: notification, shortcut and menu bar through the Claude bridge | apps that use the bridge |

Details, full limits and sources: [CORRENTES.md](CORRENTES.md).

## The way out: two kits, two different things

| | apps-free | Artefatos Livres |
|---|---|---|
| What for | **your own app**, the one you use every day | the **page shared by link** |
| Where it runs | on your computer (without internet) and on your phone screen | on your own computer or server, opened by link |
| Who uses it | you (and whoever you install it for) | several people through the address |
| Link | [inematds/apps-free](https://github.com/inematds/apps-free) | [inematds/artefatos-livres](https://github.com/inematds/artefatos-livres) |

To choose **which** apps are worth creating in Claude: [Claude Apps — the app filter](https://inematds.github.io/apps-do-claude/guia/en/).

## How much it costs

The guide and the kit are free. You need access to Claude Code or Codex, and the requests use up your plan's limit. The kit doesn't charge per use or ask for an API key. To find out what the plan costs, check the price on the official site.

- **🧠 AI:** Reads the kit, asks which apps you use, explains the result, separates the two lists and prepares the exit. This uses up your plan's limit.
- **⚙️ Software, no AI:** The six-chain test reads the app's code on your computer, with no internet and without calling AI. It only needs Python.

## What’s in the kit

This kit helps you find out what holds each app you installed through Claude, save your own copy and plan the exit for whatever you use every day. Here’s what you get:

**The main pieces**

- **[Six-chain test](kit/verificar_app.py)**: reads your app's code, without opening the app, marks each chain as held or free and points to the lines with signs of Claude.
- **[Six-chain sheet (in Portuguese)](CORRENTES.md)**: explains what holds an app installed through Claude, with the size limits and the links to the official help.
- **[Prompt 1: test your apps (in Portuguese)](prompts/PEDIDOS.md)**: asks for each app's code, runs the test and sorts what can stay in Claude from what should leave.
- **[Prompt 2: save your own copy (in Portuguese)](prompts/PEDIDOS.md)**: saves a copy of each app with the date in the name and a short note: where it came from, what it does and what holds it.
- **[Prompt 3: prepare the exit (in Portuguese)](prompts/PEDIDOS.md)**: lists what to rebuild for the app to run outside Claude and the cost of each option, without making the switch.

**What comes with it**

- **[Example of a held app](kit/exemplos/app-preso.html)**: shows an app that asks Claude for summaries and saves its data there, so you can see the test mark five chains.
- **[Example of a free app](kit/exemplos/app-livre.html)**: counts glasses of water in any browser and saves the number right there, without calling Claude.
- **[Automated tests](kit/test_verificar_app.py)**: check in 8 situations whether the program answers correctly, such as a held app, a free app and a file that is too large.

---

## Technical setup

Requirements: Python 3.8+ (standard library only). It doesn't use the network, doesn't install anything, doesn't run the app.

```bash
git clone https://github.com/inematds/claudeapps-armadilha && cd claudeapps-armadilha
python3 kit/verificar_app.py kit/exemplos/app-preso.html          # relatório em texto
python3 kit/verificar_app.py meus-apps/<nome>/ --json             # pasta inteira, saída JSON
python3 -m unittest discover -s kit -v                             # testes (8)
```

Exit status: code 0 when the read succeeded (the report is information); 2 when the path doesn't exist or there is no
readable text file.

### How the test works

| Chain | How the program decides |
|---|---|
| 1, 2, 3 | always tied: they apply to every app installed through Claude |
| 4 quota | finds calls to Claude in the code (`window.claude.complete`, `window.claude.use`, `sendPrompt`…) |
| 5 size | file > 20 MB, SVG > 2 MB, total > 1 GB or > 5,000 files |
| 6 bridge | finds `window.claude`, notification/shortcut/menu bar through the bridge |
| data | `window.storage` = data stored in Claude (disappears outside it) |

### Files

| File | What it is |
|---|---|
| `kit/verificar_app.py` | the six chains test |
| `kit/test_verificar_app.py` | 8 tests (tied app, free app, large file, SVG, errors, JSON, text) |
| `kit/exemplos/` | two sample apps: one tied to Claude, one free |
| `CORRENTES.md` | the six chains, the limits and the official sources |
| `prompts/PEDIDOS.md` | the three ready-made requests |
| `guia/` | the guide (PT, `en/`, `es/`) |

## The process, from start to finish

🧠 session with Nei · ⚙️ script · 🤖 the person's AI (Claude Code/Codex)

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Check the facts | read the official Claude help and update `CORRENTES.md` with the date | 🧠 |
| 2 | Test the kit | `python3 -m unittest discover -s kit -v` → 8 OK | ⚙️ |
| 3 | Guide | `guia/index.html` (PT) → `inema-traduz` → `guia/en/`, `guia/es/`; independent reviewer | 🧠 |
| 4 | Publish | `git push` (GitHub Pages via Actions) + portal (`atualiza-portal`) | 🧠 |
| 5 | Videos | explicavideo (lives4) + r7ex reel; the embed goes into the `#video` of the 3 guides | 🧠 ⚙️ |
| 6 | Telegram | topic in INEMA.CCODE with the guide and video links | 🧠 |
| 7 | Use | the person pastes the request; the AI runs `kit/verificar_app.py` on their apps | 🤖 |

## Roadmap · Playbook · Kit

- **Roadmap** (understand): the guide and `CORRENTES.md`.
- **Kit** (functional): `kit/` with the test and the automated tests.
- **Playbook** (from an empty folder to the system): missing — for now the closest thing is "The process, from start to finish" above.

## Sources

- Claude — "Install an artifact as an app": https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app
- Claude — "Turn artifacts into Mac and Windows apps": https://claude.com/resources/articles/install-as-app

Read on 29/11/2026. The feature is in testing (beta): check before deciding.

---

Free kit from [INEMA.CLUB](https://inema.club).
