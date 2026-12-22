# Instruções para a IA

Este é o **Brava Gente!**, mod de Victoria 3 (script Paradox, jogo 1.15) sobre a história do Brasil.
Quem fala com você provavelmente **não sabe programar**. Responda em português simples, sem jargão, e diga o que vai mudar *no jogo*.

## Direção do mod

- **Histórico acima de tudo.** Datas, nomes e causas reais. Se não tiver certeza de um fato, diga e pesquise; não invente citação.
- **Desafio, não presente.** A maior reclamação dos jogadores é que o Brasil fica forte demais. Em evento novo:
  - cada opção tem um ganho **e** um custo (dinheiro, radicais, relação com um país, apoio de um grupo);
  - as opções levam a caminhos diferentes, e nenhuma é claramente a melhor;
  - bônus tem prazo. O normal é `normal_modifier_time` (5 anos). Para sempre, só com motivo forte.
- Evento que não muda nada na partida é pior que evento nenhum.
- A pessoa decide o que é divertido. Dê sua opinião uma vez e faça o que ela escolher.

## Antes de dizer que terminou

1. Rode `python ferramentas/verificar.py`. Precisa dar **0 problemas novos**.
2. Diga que falta testar no jogo. O verificador não abre o jogo; não diga que "funciona" sem alguém ter visto.
3. Depois que a pessoa jogar: `python ferramentas/verificar.py --log` lê os erros do jogo. Um erro que se repete centenas de vezes é bug ativo.

Nunca use `--aceitar` para esconder um problema que você acabou de criar.
Nunca envie direto para a `main`, publique na Steam ou mude o `id` do mod sem a pessoa pedir.

## Onde fica cada coisa

| Pasta | O que tem |
|---|---|
| `events/zz_brz_*.txt` | Eventos do mod. O maior é `zz_brz_events.txt` (`brz_hist.N`) |
| `events/brazil/`, `common/journal_entries/02_*.txt` | **Cópias** de arquivos do jogo, com mudanças |
| `common/static_modifiers/zz_brz_*.txt` | Os bônus e penalidades (os valores) |
| `common/journal_entries/zz_brz_*.txt` | Diários |
| `common/scripted_buttons/`, `scripted_progress_bars/` | Botões e barras dos diários |
| `common/decisions/`, `common/laws/`, `common/amendments/` | Decisões, leis e emendas |
| `common/on_actions/zz_brz_*.txt` | Quando os eventos são sorteados ou disparados |
| `common/game_rules/` | Opções da tela de nova partida (equilíbrio e revoltas) |
| `localization/braz_por/`, `localization/english/` | Textos |
| `gfx/event_pictures/`, `gfx/media_aliases/` | Vídeos dos eventos e o nome curto de cada um |
| `ferramentas/`, `docs/`, `*.md`, `*.cmd` | Não vão para a Steam |

O jogo original fica em `...\Steam\steamapps\common\Victoria 3\game\`. **Copie o jeito de escrever de lá**; não confie na memória, os nomes mudam a cada versão. Muitas pastas têm um `.md` da Paradox explicando o formato.

## Exemplo de evento

```
brz_hist.999 = {
	type = country_event
	placement = ROOT

	title = brz_hist.999.t
	desc = brz_hist.999.d
	flavor = brz_hist.999.f

	duration = 3

	event_image = { video = "brz_evt_v37_dreadnought_minas_geraes" }
	on_created_soundeffect = "event:/SFX/UI/Alerts/event_appear"
	icon = "gfx/interface/icons/event_icons/brz_je_soberania_atlantica.dds"

	trigger = {
		c:BRZ ?= this
		game_date >= 1910.11.1
		game_date <= 1912.1.1
		NOT = { has_variable = brz_chibata_feito }
	}

	immediate = {
		set_variable = { name = brz_chibata_feito value = yes }
	}

	option = {
		name = brz_hist.999.a
		default_option = yes
		add_modifier = {
			name = brz_mod_algum_bonus
			days = normal_modifier_time
		}
		ig:ig_armed_forces ?= {
			add_modifier = { name = brz_ig_desgosto days = short_modifier_time }
		}
	}
}
```

Prazos: `short_modifier_time` 2,5 anos, `normal_modifier_time` 5, `long_modifier_time` 10, `very_long_modifier_time` 20.

Um evento só acontece se alguém o chamar: ponha o id numa lista `events = { }` de `common/on_actions/zz_brz_on_actions.txt`, ou use `trigger_event` em outro evento, botão ou decisão.

## Regras do jogo que mais derrubam mods

- **UTF-8 com BOM** em todo `.txt` e `.yml`. Sem BOM o jogo não carrega o texto.
- Textos: `chave: "texto"`, com um espaço no começo da linha, nos **dois idiomas**.
  Não escreva `\'`, só `'`. Não use `[palavra solta]`: colchete é comando do jogo. Aspas dentro do texto são `\"`.
- Todo bônus, diário e decisão novos também precisam de nome nos textos (a chave é o próprio nome).
- Um arquivo com o **mesmo nome e pasta** de um do jogo troca o arquivo inteiro. Não crie novos assim.
  Para mudar uma coisa só em `common/`, use `REPLACE:nome = { }` ou `INJECT:nome = { }`. Isso não funciona em `events`, `gui` nem `on_actions`.
- Em `events`, se houver dois com o mesmo id, vale o primeiro carregado.
- `on_actions` só dá para acrescentar: crie o seu e ligue com `on_actions = { }`, como nos arquivos `zz_brz_*`.
- Proteja países e grupos que podem não existir: `c:GBR ?= { }`, `ig:ig_landowners ?= { }`.
- Ponha as condições baratas primeiro no `trigger` (`c:BRZ ?= this` antes de tudo). O jogo testa isso muitas vezes, para todos os países.
- Guarde o que já aconteceu com `set_variable`, senão o evento repete.

## Quando o jogo for atualizado

1. Rode `python ferramentas/verificar.py --nomes` e depois `python ferramentas/verificar.py --todos`.
   Ele mostra nomes que deixaram de existir e a lista de cópias de arquivos do jogo.
2. Compare cada cópia com o original novo e leve as novidades do jogo para ela. As mudanças do mod nas cópias `00_on_actions_*.txt` são só as chances (`chance_to_happen`).
3. Mude `supported_game_version` em `.metadata/metadata.json`.

## Preparar uma versão

Suba `version` em `.metadata/metadata.json` e escreva a seção `## <versão>` em `NOVIDADES.md`, em português e inglês, com o que o jogador percebe.
Tire a linha "Ainda não foi para a Steam". O envio é com `publicar.cmd`, feito pela pessoa.
Se mudou bônus, rode `python ferramentas/bonus.py --md`.
