# Guia para mexer no Brava Gente

Você não precisa saber programar. Você diz o que quer em português, a IA escreve, e você joga para ver se ficou bom.

O mod é seu para melhorar: coloque o que achar mais divertido e mais histórico. Não precisa pedir permissão para ter ideias.

## 1. Preparar o PC (só uma vez)

1. Crie uma conta grátis no [GitHub](https://github.com) e passe seu nome de usuário para quem cuida do mod.
2. Instale o [GitHub Desktop](https://desktop.github.com) e entre com a sua conta.
3. Instale o [Python](https://www.python.org/downloads/). Na primeira tela, marque **Add python.exe to PATH**.
4. No GitHub Desktop: **File > Clone repository**, escolha `brava-gente`. Em **Local path**, use a pasta de mods do jogo:
   `Documentos\Paradox Interactive\Victoria 3\mod\brava-gente`
5. Instale uma IA que mexe em arquivos. O [Google Antigravity](https://antigravity.google) tem plano grátis. Abra nela a pasta `brava-gente`.
6. Feche e abra o Launcher do Victoria 3. Crie uma lista de mods só com o Brava Gente **da sua pasta**.
   Se você assina o mod na Steam, deixe o da Steam fora dessa lista: os dois juntos dão confusão.

## 2. Fazer uma mudança

1. No GitHub Desktop, clique em **Fetch origin** e depois em **Pull**, se aparecer. Assim você começa da versão mais nova.
2. Clique em **Current branch > New branch** e dê um nome, por exemplo `bonus-com-prazo`.
3. Peça para a IA. Na primeira mensagem, comece assim:

   > Leia o AGENTS.md. Eu não sei programar, me explique tudo em português simples.

   E depois o que você quer, por exemplo:

   > O evento da Comissão Rondon dá bônus para sempre. Coloque prazo de 10 anos e um custo em cada opção.

   > Crie um evento sobre a Revolta da Chibata, em 1910, com três escolhas difíceis.

4. Dê dois cliques em **testar.cmd**. Se aparecer problema novo, copie o texto e cole para a IA consertar.
5. Abra o jogo e veja se ficou bom.

Para ver um evento na hora, sem esperar o ano certo: na Steam, em **Victoria 3 > Propriedades > Opções de inicialização**, escreva
`-debug_mode`. No jogo, jogando com o Brasil, aperte a tecla `'` (embaixo do Esc) e digite `event brz_hist.6`. O nome de cada evento está no arquivo dele.

6. Depois de jogar, abra **testar_log.cmd**. Ele mostra os erros que o próprio jogo achou no mod.

## 3. Enviar a mudança

1. No GitHub Desktop, escreva em uma linha o que mudou e clique em **Commit**.
2. Clique em **Publish branch** e depois em **Create pull request**. A página do GitHub abre; clique em **Create pull request** de novo.
3. O GitHub roda o teste sozinho. Verde = tudo certo. Vermelho = clique em **Details**, copie o erro e cole para a IA.
4. Alguém olha e clica em **Merge**. Pronto, sua mudança está no mod.

## 4. Mandar para a Steam

Só para quem é coautor na página da Steam.

1. Peça para a IA: *"prepare a próxima versão"*. Ela muda o número da versão e escreve o que há de novo em [NOVIDADES.md](NOVIDADES.md).
2. Envie isso para o GitHub como qualquer mudança (parte 3) e faça o **Merge**.
3. No GitHub Desktop, volte para a branch `main` e clique em **Pull**.
4. Abra a Steam e dê dois cliques em **publicar.cmd**. Ele confere tudo, mostra o que vai enviar e só envia depois que você digitar `sim`.

O arquivo só envia o que já está no GitHub. Assim o mod nunca depende do PC de uma pessoa só.

## Regras (são poucas)

- **GitHub antes da Steam.** Sempre.
- **Rode o teste** antes de enviar.
- **Nunca mude o `id`** em `.metadata/metadata.json`. Quem já assina perderia o mod nos saves.
- Texto novo precisa estar em **português e inglês**. A IA faz os dois.

## Por onde começar

Um bom primeiro passo é escolher 3 bônus de [docs/BONUS_EXAGERADOS.md](docs/BONUS_EXAGERADOS.md) e dar prazo a eles. É pouca coisa para mudar e os jogadores pedem isso.

## Deu errado?

- **O mod não aparece no Launcher:** feche e abra o Launcher. Ele só procura mods novos quando abre.
- **Mudei e nada mudou no jogo:** confira se a lista do Launcher usa o mod da sua pasta, e não o da Steam. Depois reinicie o jogo.
- **Quebrei tudo:** no GitHub Desktop, clique com o botão direito nos arquivos mudados e escolha **Discard changes**. Volta ao que era.
