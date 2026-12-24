# A armadilha do /APPs do Claude

[![A armadilha do /APPs do Claude: o app que você instala no Claude não é seu](guia/assets/banner.jpg)](https://inematds.github.io/claudeapps-armadilha/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O Claude agora instala as páginas que faz para você (artifacts) como app no computador ("Install as app"). Parece seu,
mas o app só abre com internet e login no Claude, só existe no Claude Desktop, depende do seu plano no Claude e para se a página
sumir. Este kit gratuito mostra as **seis correntes** que prendem esses apps, com a fonte oficial, e traz o **teste das
seis correntes**: um programa que lê o código do seu app e diz o que o prende e o que para de funcionar fora do Claude.
Para usar, basta colar um pedido no Claude Code ou no Codex.

## 📖 Guia de uso

Guia completo (o que é, as seis correntes, como começar): **https://inematds.github.io/claudeapps-armadilha/guia/**

## Para começar (sem programar)

Abra o Claude Code ou o Codex numa pasta nova e cole:

```text
Leia o repositório https://github.com/inematds/claudeapps-armadilha (README, CORRENTES.md e kit/). Depois me pergunte
quais apps eu instalei pelo Claude ("Install as app") ou quais páginas do Claude eu uso toda semana. Para cada um, me
peça o código (no Claude: abrir o artifact e copiar ou baixar) e salve numa pasta "meus-apps/<nome>/" aqui. Rode o teste
das seis correntes (kit/verificar_app.py) em cada pasta e me explique, em linguagem simples, quais correntes prendem cada
app e o que para de funcionar fora do Claude. No fim, separe em duas listas: "pode ficar no Claude" (protótipo, uso de
vez em quando) e "deve sair" (uso todo dia), e guarde uma cópia de cada app com a data no nome. Não mude nada e não
publique nada antes do meu sim.
```

Outros pedidos (guardar a cópia, preparar a saída): [prompts/PEDIDOS.md](prompts/PEDIDOS.md).

## As seis correntes

| # | Corrente | Vale para |
|---|---|---|
| 1 | Login e internet: só abre online e logado no Claude | todo app instalado |
| 2 | Só no Claude Desktop (Mac/Windows); não existe no Linux, na web nem no celular | todo app instalado |
| 3 | Preso ao artefato: a página some, o app vai junto | todo app instalado |
| 4 | Sua cota e o seu plano: cada pedido ao Claude conta no limite do plano; preço e regras são da empresa: aluguel para sempre | apps que chamam o Claude |
| 5 | Limite de tamanho: 20 MB por arquivo, 100 MB de dados, 1 GB no total | apps com arquivos grandes |
| 6 | Recursos que não migram: aviso, atalho e barra de menus pela ponte do Claude | apps que usam a ponte |

Detalhes, limites completos e fontes: [CORRENTES.md](CORRENTES.md).

## A saída: dois kits, duas coisas diferentes

| | apps-free | Artefatos Livres |
|---|---|---|
| Para quê | o **app seu**, que você usa todo dia | a **página compartilhada por link** |
| Onde roda | no seu computador (sem internet) e na tela do celular | num computador ou servidor seu, aberto por link |
| Quem usa | você (e quem você instalar) | várias pessoas pelo endereço |
| Link | [inematds/apps-free](https://github.com/inematds/apps-free) | [inematds/artefatos-livres](https://github.com/inematds/artefatos-livres) |

Para escolher **quais** apps vale a pena criar no Claude: [Apps do Claude — o filtro do app](https://inematds.github.io/apps-do-claude/guia/).

## Quanto custa

O guia e o kit são gratuitos. Você precisa ter acesso ao Claude Code ou ao Codex, e os pedidos gastam o limite do seu plano. O kit não cobra por uso nem pede chave de API. Para saber o valor do plano, confira o preço no site oficial.

- **🧠 IA:** Lê o kit, pergunta quais apps você usa, explica o resultado, separa as duas listas e prepara a saída. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** O teste das seis correntes lê o código do app no seu computador, sem internet e sem chamar IA. Precisa só do Python.

## O que vem no kit

Este kit serve para você descobrir o que prende ao Claude cada app que instalou por ele, guardar a sua cópia e planejar a saída do que usa todo dia. Para isso, você recebe:

**As peças principais**

- **[Teste das seis correntes](kit/verificar_app.py)**: lê o código do seu app, sem abrir o app, marca cada corrente como presa ou livre e aponta as linhas com sinais do Claude.
- **[Ficha das seis correntes](CORRENTES.md)**: explica o que prende um app instalado pelo Claude, com os limites de tamanho e os links da ajuda oficial.
- **[Pedido 1: testar os seus apps](prompts/PEDIDOS.md)**: pede o código de cada app, roda o teste e separa o que pode ficar no Claude do que deve sair.
- **[Pedido 2: guardar a cópia](prompts/PEDIDOS.md)**: guarda uma cópia de cada app com a data no nome e uma nota curta: de onde veio, o que faz e o que o prende.
- **[Pedido 3: preparar a saída](prompts/PEDIDOS.md)**: lista o que refazer para o app rodar fora do Claude e o custo de cada opção, sem fazer a troca.

**O que vem junto**

- **[Exemplo de app preso](kit/exemplos/app-preso.html)**: mostra um app que pede resumos ao Claude e guarda os dados nele, para você ver o teste marcar cinco correntes.
- **[Exemplo de app livre](kit/exemplos/app-livre.html)**: conta copos de água em qualquer navegador e guarda o número ali mesmo, sem chamar o Claude.
- **[Testes automáticos](kit/test_verificar_app.py)**: conferem em 8 situações se o programa responde certo, como app preso, app livre e arquivo grande demais.

---

## Instalação técnica

Requisitos: Python 3.8+ (só a biblioteca padrão). Não usa rede, não instala nada, não executa o app.

```bash
git clone https://github.com/inematds/claudeapps-armadilha && cd claudeapps-armadilha
python3 kit/verificar_app.py kit/exemplos/app-preso.html          # relatório em texto
python3 kit/verificar_app.py meus-apps/<nome>/ --json             # pasta inteira, saída JSON
python3 -m unittest discover -s kit -v                             # testes (8)
```

Saída: código 0 quando a leitura deu certo (o relatório é informação); 2 quando o caminho não existe ou não há arquivo
de texto legível.

### Como o teste funciona

| Corrente | Como o programa decide |
|---|---|
| 1, 2, 3 | sempre presas: valem para todo app instalado pelo Claude |
| 4 cota | acha chamadas ao Claude no código (`window.claude.complete`, `window.claude.use`, `sendPrompt`…) |
| 5 tamanho | arquivo > 20 MB, SVG > 2 MB, total > 1 GB ou > 5.000 arquivos |
| 6 ponte | acha `window.claude`, aviso/atalho/barra de menus pela ponte |
| dados | `window.storage` = dados guardados no Claude (somem fora dele) |

### Arquivos

| Arquivo | O que é |
|---|---|
| `kit/verificar_app.py` | o teste das seis correntes |
| `kit/test_verificar_app.py` | 8 testes (app preso, app livre, arquivo grande, SVG, erros, JSON, texto) |
| `kit/exemplos/` | dois apps de exemplo: um preso ao Claude, um livre |
| `CORRENTES.md` | as seis correntes, os limites e as fontes oficiais |
| `prompts/PEDIDOS.md` | os três pedidos prontos |
| `guia/` | o guia (PT, `en/`, `es/`) |

## O processo, do início ao fim

🧠 sessão com o Nei · ⚙️ script · 🤖 IA da pessoa (Claude Code/Codex)

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Conferir os fatos | ler a ajuda oficial do Claude e atualizar `CORRENTES.md` com a data | 🧠 |
| 2 | Testar o kit | `python3 -m unittest discover -s kit -v` → 8 OK | ⚙️ |
| 3 | Guia | `guia/index.html` (PT) → `inema-traduz` → `guia/en/`, `guia/es/`; revisor independente | 🧠 |
| 4 | Publicar | `git push` (GitHub Pages via Actions) + portal (`atualiza-portal`) | 🧠 |
| 5 | Vídeos | explicavideo (lives4) + reel r7ex; o embed entra no `#video` dos 3 guias | 🧠 ⚙️ |
| 6 | Telegram | tópico no INEMA.CCODE com o link do guia e do vídeo | 🧠 |
| 7 | Usar | a pessoa cola o pedido; a IA roda `kit/verificar_app.py` nos apps dela | 🤖 |

## Roadmap · Playbook · Kit

- **Roadmap** (entender): o guia e `CORRENTES.md`.
- **Kit** (funcional): `kit/` com o teste e os testes automáticos.
- **Playbook** (da pasta vazia ao sistema): falta — hoje o mais perto é "O processo, do início ao fim" acima.

## Fontes

- Claude — "Install an artifact as an app": https://support.claude.com/en/articles/18516354-install-an-artifact-as-an-app
- Claude — "Turn artifacts into Mac and Windows apps": https://claude.com/resources/articles/install-as-app

Lidas em 29/11/2026. O recurso está em teste (beta): confira antes de decidir.

---

Kit grátis do [INEMA.CLUB](https://inema.club).
