# Pedidos prontos — A armadilha do /APPs do Claude

Cole no Claude Code ou no Codex, aberto numa pasta sua. Nenhum pedido muda nada antes do seu sim.

## 1. O teste das seis correntes (o pedido do guia)

```text
Leia o repositório https://github.com/inematds/claudeapps-armadilha (README, CORRENTES.md e kit/).
Depois me pergunte quais apps eu instalei pelo Claude ("Install as app") ou quais páginas do Claude eu uso
toda semana. Para cada um, me peça o código (no Claude: menu do artefato > copiar ou baixar) e salve numa
pasta "meus-apps/<nome>/" aqui. Rode python3 kit/verificar_app.py em cada pasta e me explique, em linguagem
simples, quais das seis correntes prendem cada app e o que para de funcionar fora do Claude.
No fim, separe em duas listas: "pode ficar no Claude" (protótipo, uso de vez em quando) e "deve sair"
(uso todo dia). Não mude nada e não publique nada antes do meu sim.
```

## 2. Guardar a cópia de todos

```text
Para cada app em meus-apps/, guarde uma cópia com a data no nome (meus-apps/<nome>/AAAA-MM-DD.html)
e escreva um LEIA-ME.md curto dizendo de onde veio, o que ele faz e quais correntes o prendem.
```

## 3. Preparar a saída (para os que "devem sair")

```text
Para o app meus-apps/<nome>, liste o que precisaria ser refeito para ele rodar fora do Claude:
onde guardar os dados (arquivo no meu computador ou um banco de dados), onde hospedar, e o que trocar
no lugar das chamadas ao Claude (window.claude, window.storage). Só a lista e o custo de cada opção;
não faça a troca ainda.
```
