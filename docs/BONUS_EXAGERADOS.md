# Bônus mais fortes do mod

Lista feita por `python ferramentas/bonus.py --md`. Rode de novo depois de mudar os bônus.

Hoje são **63 bônus que nunca acabam** e **210 que duram 20 anos**. Os jogadores reclamam que o Brasil fica forte demais.

Os pontos só servem para ordenar: soma dos bônus (10% = 10 pontos) vezes a duração (5 anos = 1, para sempre = 6).
Um bônus sem prazo pode fazer sentido, por exemplo quando é prêmio de uma obra enorme. Quem decide é você.

Para dar prazo a um bônus, troque ou acrescente a linha `days` onde diz "Tempo":

```
add_modifier = {
	name = nome_do_bonus
	days = normal_modifier_time
}
```

`short_modifier_time` = 2,5 anos · `normal_modifier_time` = 5 anos · `long_modifier_time` = 10 anos · `very_long_modifier_time` = 20 anos

## Os 40 primeiros

1. **Integrando a Nação Brasileira** (diário `je_brazilian_nation_building`), para sempre, 1050 pontos.
   - O que dá: Velocidade de Incorporação +60%; Assimilação +40%; Recuperação da Devastação +75%
   - Tempo: `common/journal_entries/02_brazilian_nation_building.txt:100` · Valores: `brz_v32_integracao_pacifista_state` em `common/static_modifiers/zz_brz_v32_vanilla_modifiers.txt:18`
2. **A Comissão Rondon** (evento `brz_hist.6`), para sempre, 690 pontos. Opção: "Equipar a expedição telegráfica pelo interior.".
   - O que dá: Infraestrutura +20; Atração de Migração +15%; Assimilação +15%; Velocidade de Incorporação +50%; Acesso à Educação +5%
   - Tempo: `events/zz_brz_events.txt:439` · Valores: `brz_modifier_comissao_rondon_state` em `common/static_modifiers/zz_brz_modifiers.txt:85`
3. **Casa da Ciência no Hemisfério Sul** (evento `brz_hist.19`), para sempre, 618 pontos. Opção: "O saber elevará a nação.".
   - O que dá: Inovação +12; Investimento Máximo em Inovação +10; Rendimento da construção de Universidade +15%; Propagação de Tecnologia +15%; Prestígio +3%; Acesso à Educação +10%
   - Tempo: `events/zz_brz_events.txt:1213` · Valores: `brz_modifier_potencia_cientifica` em `common/static_modifiers/zz_brz_modifiers.txt:208`
4. **Do Império Bacharel à Ciência Nacional** (diário `je_brz_ensino_superior`), para sempre, 618 pontos.
   - O que dá: Inovação +12; Investimento Máximo em Inovação +10; Rendimento da construção de Universidade +15%; Propagação de Tecnologia +15%; Prestígio +3%; Acesso à Educação +10%
   - Tempo: `common/journal_entries/zz_brz_journal_entries.txt:463` · Valores: `brz_modifier_potencia_cientifica` em `common/static_modifiers/zz_brz_modifiers.txt:208`
5. **A Nova Capital no Planalto** (evento `brz_hist.20`), para sempre, 570 pontos.
   - O que dá: Infraestrutura +15; Eficiência das Obras do Estado +20%; Atração de Migração +30%; Qualificações +15%
   - Tempo: `events/zz_brz_events.txt:1247` · Valores: `brz_larp_nova_capital` em `common/static_modifiers/zz_brz_modifiers.txt:235`
6. **Navegação a Vapor dos Grandes Rios** (evento `brz_hist.13`), para sempre, 540 pontos. Opção: "Fomentar as companhias de navegação interior.".
   - O que dá: Infraestrutura +15; Rendimento da construção do Porto +15%; Rendimento da construção de Plantações de Seringueiras +10%; Velocidade de Incorporação +35%
   - Tempo: `events/zz_brz_events.txt:829` · Valores: `brz_modifier_navegacao_fluvial_state` em `common/static_modifiers/zz_brz_modifiers.txt:77`
7. **O Ocaso da Doutrina Monroe: A Doutrina do Sul** (evento `brz_v31_larp.13`), para sempre, 540 pontos. Opção: "Proclamar a hegemonia diplomática da Doutrina do Sul".
   - O que dá: Prestígio +18; Geração de Vantagem +35%; Geração de Vantagem +25%
   - Tempo: `events/zz_brz_v31_larp_events.txt:949` · Valores: `brz_mod_v31_doutrina_do_sul` em `common/static_modifiers/zz_brz_v31_larp_modifiers.txt:183`
8. **Frentes Civis de Integração Amazônica** (evento `brz_v31_meta.6`), 20 anos, 540 pontos. Opção: "Mobilizar frentes civis, escolas e linhas de navegação".
   - O que dá: Velocidade de Incorporação +75%; Assimilação +30%; Infraestrutura +10
   - Tempo: `events/zz_brz_v31_meta_events.txt:543` · Valores: `brz_mod_v31_frentes_civis_amazonia` em `common/static_modifiers/zz_brz_v31_meta_modifiers.txt:54`
9. **A Doutrina do Sul contra a Doutrina Monroe** (diário `je_brz_doutrina_do_sul`), para sempre, 540 pontos.
   - O que dá: Prestígio +18; Geração de Vantagem +35%; Geração de Vantagem +25%
   - Tempo: `common/journal_entries/zz_brz_v31_larp_jes.txt:70` · Valores: `brz_mod_v31_doutrina_do_sul` em `common/static_modifiers/zz_brz_v31_larp_modifiers.txt:183`
10. **O Arquiteto das Fronteiras Brasileiras** (evento `brz_hist.71`), para sempre, 504 pontos. Opção: "Consagrar a tradição jurídica e diplomática do Itamaraty.".
   - O que dá: Prestígio +4%; Influência +20%; Decadência da Infâmia +20%; Manobras por Jogada Diplomática +15; Vantagem Comercial +10%
   - Tempo: `events/zz_brz_events.txt:3592` · Valores: `brz_mod_legado_itamaraty` em `common/static_modifiers/zz_brz_modifiers.txt:718`
11. **A Diplomacia de Rio Branco & As Fronteiras do Brasil** (diário `je_brz_diplomacia_fronteiras`), para sempre, 504 pontos.
   - O que dá: Prestígio +4%; Influência +20%; Decadência da Infâmia +20%; Manobras por Jogada Diplomática +15; Vantagem Comercial +10%
   - Tempo: `common/journal_entries/zz_brz_journal_entries.txt:968` · Valores: `brz_mod_legado_itamaraty` em `common/static_modifiers/zz_brz_modifiers.txt:718`
12. **A Marcha para o Oeste e Rio Branco** (evento `brz_hist.11`), para sempre, 480 pontos. Opção: "Impulsionar o povoamento do Planalto Central.".
   - O que dá: Infraestrutura +15; Atração de Migração +25%; Rendimento de Agricultura +15%; Eficiência das Obras do Estado +10%
   - Tempo: `events/zz_brz_events.txt:748` · Valores: `brz_modifier_integracao_centro_oeste` em `common/static_modifiers/zz_brz_modifiers.txt:102`
13. **A Civilização Brasileira** (evento `brz_hist.78`), para sempre, 474 pontos. Opção: "Celebrar a alma criadora do Brasil moderno.".
   - O que dá: Prestígio +4%; Rendimento da construção de Academia de Artes +20%; Rendimento da construção de Indústrias Elétricas +10%; Propagação de Tecnologia +10%; Assimilação +20%; Lealistas de Movimentos Políticos +15%
   - Tempo: `events/zz_brz_events.txt:4014` · Valores: `brz_mod_alma_brasil_moderno` em `common/static_modifiers/zz_brz_modifiers.txt:822`
14. **Alma do Brasil Moderno: Cultura, Rádio & Cidadania** (diário `je_brz_brasil_moderno`), para sempre, 474 pontos.
   - O que dá: Prestígio +4%; Rendimento da construção de Academia de Artes +20%; Rendimento da construção de Indústrias Elétricas +10%; Propagação de Tecnologia +10%; Assimilação +20%; Lealistas de Movimentos Políticos +15%
   - Tempo: `common/journal_entries/zz_brz_journal_entries.txt:1187` · Valores: `brz_mod_alma_brasil_moderno` em `common/static_modifiers/zz_brz_modifiers.txt:822`
15. **Angiquinho e a Fábrica da Pedra** (evento `brz_hist.7`), para sempre, 459 pontos. Opção: "Amparar a usina de Angiquinho e a manufatura sertaneja.".
   - O que dá: Rendimento da construção de Usinas de Energia +25%; Rendimento da construção de Fábricas Têxteis +20%; Infraestrutura +10; Padrão de Vida +0,5
   - Tempo: `events/zz_brz_events.txt:491` · Valores: `brz_modifier_angiquinho_sertao` em `common/static_modifiers/zz_brz_modifiers.txt:94`
16. **Campeonato Sul-Americano de 1919: O País do Futebol** (evento `brz_v35_cult.3`), para sempre, 456 pontos. Opção: "Consagrar o futebol como paixão popular do povo brasileiro.".
   - O que dá: country_fervor_target_brazilian_add +10; Prestígio +8; Prestígio +2%; Aumento de Lealismo do Status de Aceitação Total +10%; Radicais de Movimentos Políticos -10%
   - Tempo: `events/zz_brz_v35_culture_events.txt:225` · Valores: `brz_v35_mod_pais_do_futebol` em `common/static_modifiers/zz_brz_v35_culture_modifiers.txt:23`
17. **O País do Futebol** (diário `je_brz_v35_futebol_brasileiro`), para sempre, 456 pontos.
   - O que dá: country_fervor_target_brazilian_add +10; Prestígio +8; Prestígio +2%; Aumento de Lealismo do Status de Aceitação Total +10%; Radicais de Movimentos Políticos -10%
   - Tempo: `common/journal_entries/zz_brz_v35_culture_jes.txt:52` · Valores: `brz_v35_mod_pais_do_futebol` em `common/static_modifiers/zz_brz_v35_culture_modifiers.txt:23`
18. **A Geração de Ouro da Ciência Brasileira** (evento `brz_hist.146`), para sempre, 450 pontos. Opção: "Consagrar a maturidade científica da universidade brasileira.".
   - O que dá: Inovação +8; Propagação de Tecnologia +12%; Rendimento da construção de Universidade +15%; Prestígio +8
   - Tempo: `events/zz_brz_events.txt:7672` · Valores: `brz_mod_missao_francesa_usp` em `common/static_modifiers/zz_brz_modifiers.txt:1556`
19. **O Retorno da Corte: O Reino Unido de Portugal, Brasil e Algarves** (evento `brz_v31_larp.6`), para sempre, 447 pontos. Opção: "Governar por meio de uma Corte Bicefálica entre Rio e Lisboa".
   - O que dá: Prestígio +14; Geração de Vantagem +30%; Vantagem Comercial +15%; Desejo de Liberdade Semanal para todos os Súditos -0,15
   - Tempo: `events/zz_brz_v31_larp_events.txt:446` · Valores: `brz_mod_v31_corte_bicefalica` em `common/static_modifiers/zz_brz_v31_larp_modifiers.txt:80`
20. **O Pacto Afro-Lusófono do Atlântico** (evento `brz_v31_larp.7`), 20 anos, 440 pontos. Opção: "Estender a cidadania plena e a integração às províncias africanas".
   - O que dá: Assimilação +40%; Velocidade de Incorporação +50%; Atração de Migração +20%
   - Tempo: `events/zz_brz_v31_larp_events.txt:519` · Valores: `brz_mod_v31_integracao_lusofona_africa` em `common/static_modifiers/zz_brz_v31_larp_modifiers.txt:88`
21. **A Fundação da USP e a Missão Francesa** (evento `brz_hist.18`), para sempre, 420 pontos. Opção: "Patrocinar a Missão Francesa e iniciar as obras da USP.".
   - O que dá: Propagação de Tecnologia +15%; Qualificações +25%; Acesso à Educação +10%; Rendimento da construção de Universidade +20%
   - Tempo: `events/zz_brz_events.txt:1160` · Valores: `brz_modifier_missao_francesa_usp` em `common/static_modifiers/zz_brz_modifiers.txt:200`
22. **O Novo Brasil Reconhecido no Concerto das Nações** (evento `brz_hist.112`), para sempre, 420 pontos. Opção: "Consagrar o novo destino histórico da nação.".
   - O que dá: Prestígio +5%; Influência +20%; Manobras por Jogada Diplomática +20; Lealistas de Movimentos Políticos +15%
   - Tempo: `events/zz_brz_events.txt:6009` · Valores: `brz_mod_novo_brasil_reconhecido` em `common/static_modifiers/zz_brz_modifiers.txt:1281`
23. **Prospecção do São Francisco & Pirita de Ouro Preto** (evento `brz_v31_meta.1`), para sempre, 420 pontos. Opção: "Financiar imediatamente a lavra estatal de pirita e salitre".
   - O que dá: Rendimento da construção de Minas de Enxofre +35%; Rendimento da construção de Fábricas de Fertilizantes +20%; Rendimento da construção Fábrica de Explosivos +15%
   - Tempo: `events/zz_brz_v31_meta_events.txt:53` · Valores: `brz_mod_v31_pirita_nacional_state` em `common/static_modifiers/zz_brz_v31_meta_modifiers.txt:4`
24. **Fronteiras do Prata & Guianas** (botão `brz_btn_reivindicar_cone_sul`), para sempre, 420 pontos.
   - O que dá: Geração de Infâmia -10%; Decadência da Infâmia +15%; Radicais da Conquista -15%; Manobras por Jogada Diplomática +15
   - Tempo: `common/scripted_buttons/zz_brz_buttons.txt:499` · Valores: `brz_larp_doutrina_continental` em `common/static_modifiers/zz_brz_modifiers.txt:227`
25. **A Escola Carioca de Arquitetura Moderna (1935)** (evento `brz_hist.120`), para sempre, 414 pontos. Opção: "Adotar o modernismo brasileiro nas grandes obras públicas da nação.".
   - O que dá: Eficiência das Obras do Estado +12%; Rendimento da construção de Fábricas de Vidro +12%; Prestígio +12; Inovação +5
   - Tempo: `events/zz_brz_events.txt:6468` · Valores: `brz_mod_escola_carioca_arquitetura` em `common/static_modifiers/zz_brz_modifiers.txt:1372`
26. **Esquadra Minas Geraes** (botão `brz_btn_dreadnoughts_minas_geraes`), para sempre, 414 pontos.
   - O que dá: Ataque em Terreno Aquático +10%; Defesa em Terreno Aquático +10%; Prestígio +8; Prestígio da Demonstração de Poder da Marinha +15%; Rendimento da construção de Estaleiros +10%
   - Tempo: `common/scripted_buttons/zz_brz_buttons.txt:576` · Valores: `brz_larp_dreadnoughts` em `common/static_modifiers/zz_brz_modifiers.txt:243`
27. **Explorando a Amazônia** (diário `je_amazonas`), para sempre, 390 pontos.
   - O que dá: Eficiência das Obras do Estado +10%; Infraestrutura +10%; Rendimento da construção da Ferrovia +15%; Rendimento da construção de Plantações de Seringueiras +15%; Atração de Migração +15%
   - Tempo: `common/journal_entries/02_amazonas.txt:73` · Valores: `brz_v32_amazon_rail_rubber_boom` em `common/static_modifiers/zz_brz_v32_vanilla_modifiers.txt:42`
28. **Poder Naval Brasileiro** (diário `je_brazil_navy`), 20 anos, 368 pontos.
   - O que dá: Prestígio da Demonstração de Poder da Marinha +20%; Prestígio +7; Rendimento da construção de Estaleiros +15%; Taxa de Treinamento de Administração Naval +20%; Ataque em Terreno Aquático +8%; Defesa em Terreno Aquático +8%
   - Tempo: `common/journal_entries/02_brazil_navy.txt:163` · Valores: `brz_v32_tradicao_almirantado` em `common/static_modifiers/zz_brz_v32_vanilla_modifiers.txt:60`
29. **A Ponte do Atlântico: Comunidade Lusófona** (evento `brz_hist.119`), para sempre, 360 pontos. Opção: "Fundar a Academia Científica e Literária dos Povos de Língua Portuguesa.".
   - O que dá: Inovação +8; Propagação de Tecnologia +12%; Prestígio +8
   - Tempo: `events/zz_brz_events.txt:6421` · Valores: `brz_mod_academia_lusofona` em `common/static_modifiers/zz_brz_modifiers.txt:1365`
30. **A Ex-Colônia no Terreiro do Paço** (evento `brz_v38.5`), para sempre, 360 pontos. Opção: "Proclamar a República Federativa Luso-Brasileira.".
   - O que dá: Vantagem Comercial +15%; Influência +15%; Prestígio +10
   - Tempo: `events/zz_brz_v38_reactive_events.txt:437` · Valores: `brz_v38_mod_republica_lusobrasileira` em `common/static_modifiers/zz_brz_v38_modifiers.txt:31`
31. **Explorando a Amazônia** (diário `je_amazonas`), para sempre, 360 pontos.
   - O que dá: Eficiência das Obras do Estado +10%; Infraestrutura +10%; Infraestrutura +10; Rendimento da construção do Porto +10%
   - Tempo: `common/journal_entries/02_amazonas.txt:60` · Valores: `brz_v32_amazon_river_logistics` em `common/static_modifiers/zz_brz_v32_vanilla_modifiers.txt:34`
32. **O Centenário do Século Brasileiro (1836–1936)** (evento `brz_hist.100`), para sempre, 348 pontos. Opção: "Consagrar o legado do Século Brasileiro.".
   - O que dá: Prestígio +5%; Inovação +10; Rendimento de Indústrias Manufatureiras +8%; Lealistas de Movimentos Políticos +15%
   - Tempo: `events/zz_brz_events.txt:5415` · Valores: `brz_mod_seculo_brasileiro` em `common/static_modifiers/zz_brz_modifiers.txt:1111`
33. **Povoando as Américas** (diário `je_south_america_migration`), para sempre, 342 pontos.
   - O que dá: Atração de Migração em Massa +25%; Assimilação +20%; Prestígio +4
   - Tempo: `common/journal_entries/02_south_america_migration.txt:152` · Valores: `brz_v32_diversidade_colonial_brz` em `common/static_modifiers/zz_brz_v32_vanilla_modifiers.txt:114`
34. **O Retorno dos Agudás** (evento `brz_v31_larp.16`), 20 anos, 340 pontos. Opção: "Apoiar os bairros agudás para pacificar e integrar a região".
   - O que dá: Assimilação +35%; Penalidades do Estado devido à Instabilidade -25%; Atração de Migração +25%
   - Tempo: `events/zz_brz_v31_larp_events.txt:1188` · Valores: `brz_mod_v31_agudas_costa_mina` em `common/static_modifiers/zz_brz_v31_larp_modifiers.txt:223`
35. **Guardião do Atlântico Sul** (evento `brz_hist.126`), para sempre, 336 pontos. Opção: "Celebrar a soberania militar e naval do Brasil.".
   - O que dá: Prestígio da Demonstração de Poder da Marinha +25%; Prestígio +3%; Ataque +8%; Defesa +8%; Influência +12%
   - Tempo: `events/zz_brz_events.txt:6706` · Valores: `brz_mod_guardiao_atlantico_sul` em `common/static_modifiers/zz_brz_modifiers.txt:1416`
36. **A Terra de Santa Cruz** (evento `brz_v38.10`), 20 anos, 336 pontos. Opção: "Rebatizar a nação como Terra de Santa Cruz.".
   - O que dá: Autoridade +100; Conversão +25%; Acesso à Educação +5%; Prestígio +8
   - Tempo: `events/zz_brz_v38_reactive_events.txt:765` · Valores: `brz_v38_mod_terra_santa_cruz` em `common/static_modifiers/zz_brz_v38_modifiers.txt:64`
37. **Soberania do Atlântico Sul: A Armada e o Exército** (diário `je_brz_armada_e_exercito`), para sempre, 336 pontos.
   - O que dá: Prestígio da Demonstração de Poder da Marinha +25%; Prestígio +3%; Ataque +8%; Defesa +8%; Influência +12%
   - Tempo: `common/journal_entries/zz_brz_journal_entries.txt:1409` · Valores: `brz_mod_guardiao_atlantico_sul` em `common/static_modifiers/zz_brz_modifiers.txt:1416`
38. **O Arquiteto das Fronteiras Brasileiras** (evento `brz_hist.71`), para sempre, 330 pontos. Opção: "Assumir o papel de colosso estratégico armado da América do Sul.".
   - O que dá: Prestígio +4%; Manobras por Jogada Diplomática +25; Ataque +6%; Prestígio da Demonstração de Poder da Marinha +15%
   - Tempo: `events/zz_brz_events.txt:3600` · Valores: `brz_mod_colosso_diplomatico` em `common/static_modifiers/zz_brz_modifiers.txt:727`
39. **O Retorno da Corte: O Reino Unido de Portugal, Brasil e Algarves** (evento `brz_v31_larp.6`), para sempre, 330 pontos. Opção: "Fixar a Capital Imperial única no Rio de Janeiro".
   - O que dá: Prestígio +18; Geração de Vantagem +25%
   - Tempo: `events/zz_brz_v31_larp_events.txt:438` · Valores: `brz_mod_v31_coroa_atlantico_pais` em `common/static_modifiers/zz_brz_v31_larp_modifiers.txt:74`
40. **O Grande Debate Monetário: Padrão-Ouro ou Encilhamento** (evento `brz_v34.10`), para sempre, 330 pontos. Opção: "Defender a ortodoxia fiscal e o lastro do Padrão-Ouro.".
   - O que dá: Taxa de juros de empréstimo -15%; Legitimidade +10; Cunhagem +10%
   - Tempo: `events/zz_brz_v34_overhaul_events.txt:620` · Valores: `brz_v34_mod_padrao_ouro` em `common/static_modifiers/zz_brz_v34_politics_modifiers.txt:123`

## Todos os que nunca acabam

- Integrando a Nação Brasileira (diário `je_brazilian_nation_building`): `brz_v32_integracao_pacifista_state` em `common/journal_entries/02_brazilian_nation_building.txt:100`
- A Comissão Rondon (evento `brz_hist.6`): `brz_modifier_comissao_rondon_state` em `events/zz_brz_events.txt:439`
- Casa da Ciência no Hemisfério Sul (evento `brz_hist.19`): `brz_modifier_potencia_cientifica` em `events/zz_brz_events.txt:1213`
- Do Império Bacharel à Ciência Nacional (diário `je_brz_ensino_superior`): `brz_modifier_potencia_cientifica` em `common/journal_entries/zz_brz_journal_entries.txt:463`
- A Nova Capital no Planalto (evento `brz_hist.20`): `brz_larp_nova_capital` em `events/zz_brz_events.txt:1247`
- Navegação a Vapor dos Grandes Rios (evento `brz_hist.13`): `brz_modifier_navegacao_fluvial_state` em `events/zz_brz_events.txt:829`
- O Ocaso da Doutrina Monroe: A Doutrina do Sul (evento `brz_v31_larp.13`): `brz_mod_v31_doutrina_do_sul` em `events/zz_brz_v31_larp_events.txt:949`
- A Doutrina do Sul contra a Doutrina Monroe (diário `je_brz_doutrina_do_sul`): `brz_mod_v31_doutrina_do_sul` em `common/journal_entries/zz_brz_v31_larp_jes.txt:70`
- O Arquiteto das Fronteiras Brasileiras (evento `brz_hist.71`): `brz_mod_legado_itamaraty` em `events/zz_brz_events.txt:3592`
- A Diplomacia de Rio Branco & As Fronteiras do Brasil (diário `je_brz_diplomacia_fronteiras`): `brz_mod_legado_itamaraty` em `common/journal_entries/zz_brz_journal_entries.txt:968`
- A Marcha para o Oeste e Rio Branco (evento `brz_hist.11`): `brz_modifier_integracao_centro_oeste` em `events/zz_brz_events.txt:748`
- A Civilização Brasileira (evento `brz_hist.78`): `brz_mod_alma_brasil_moderno` em `events/zz_brz_events.txt:4014`
- Alma do Brasil Moderno: Cultura, Rádio & Cidadania (diário `je_brz_brasil_moderno`): `brz_mod_alma_brasil_moderno` em `common/journal_entries/zz_brz_journal_entries.txt:1187`
- Angiquinho e a Fábrica da Pedra (evento `brz_hist.7`): `brz_modifier_angiquinho_sertao` em `events/zz_brz_events.txt:491`
- Campeonato Sul-Americano de 1919: O País do Futebol (evento `brz_v35_cult.3`): `brz_v35_mod_pais_do_futebol` em `events/zz_brz_v35_culture_events.txt:225`
- O País do Futebol (diário `je_brz_v35_futebol_brasileiro`): `brz_v35_mod_pais_do_futebol` em `common/journal_entries/zz_brz_v35_culture_jes.txt:52`
- A Geração de Ouro da Ciência Brasileira (evento `brz_hist.146`): `brz_mod_missao_francesa_usp` em `events/zz_brz_events.txt:7672`
- O Retorno da Corte: O Reino Unido de Portugal, Brasil e Algarves (evento `brz_v31_larp.6`): `brz_mod_v31_corte_bicefalica` em `events/zz_brz_v31_larp_events.txt:446`
- A Fundação da USP e a Missão Francesa (evento `brz_hist.18`): `brz_modifier_missao_francesa_usp` em `events/zz_brz_events.txt:1160`
- O Novo Brasil Reconhecido no Concerto das Nações (evento `brz_hist.112`): `brz_mod_novo_brasil_reconhecido` em `events/zz_brz_events.txt:6009`
- Prospecção do São Francisco & Pirita de Ouro Preto (evento `brz_v31_meta.1`): `brz_mod_v31_pirita_nacional_state` em `events/zz_brz_v31_meta_events.txt:53`
- Fronteiras do Prata & Guianas (botão `brz_btn_reivindicar_cone_sul`): `brz_larp_doutrina_continental` em `common/scripted_buttons/zz_brz_buttons.txt:499`
- A Escola Carioca de Arquitetura Moderna (1935) (evento `brz_hist.120`): `brz_mod_escola_carioca_arquitetura` em `events/zz_brz_events.txt:6468`
- Esquadra Minas Geraes (botão `brz_btn_dreadnoughts_minas_geraes`): `brz_larp_dreadnoughts` em `common/scripted_buttons/zz_brz_buttons.txt:576`
- Explorando a Amazônia (diário `je_amazonas`): `brz_v32_amazon_rail_rubber_boom` em `common/journal_entries/02_amazonas.txt:73`
- A Ponte do Atlântico: Comunidade Lusófona (evento `brz_hist.119`): `brz_mod_academia_lusofona` em `events/zz_brz_events.txt:6421`
- A Ex-Colônia no Terreiro do Paço (evento `brz_v38.5`): `brz_v38_mod_republica_lusobrasileira` em `events/zz_brz_v38_reactive_events.txt:437`
- Explorando a Amazônia (diário `je_amazonas`): `brz_v32_amazon_river_logistics` em `common/journal_entries/02_amazonas.txt:60`
- O Centenário do Século Brasileiro (1836–1936) (evento `brz_hist.100`): `brz_mod_seculo_brasileiro` em `events/zz_brz_events.txt:5415`
- Povoando as Américas (diário `je_south_america_migration`): `brz_v32_diversidade_colonial_brz` em `common/journal_entries/02_south_america_migration.txt:152`
- Guardião do Atlântico Sul (evento `brz_hist.126`): `brz_mod_guardiao_atlantico_sul` em `events/zz_brz_events.txt:6706`
- Soberania do Atlântico Sul: A Armada e o Exército (diário `je_brz_armada_e_exercito`): `brz_mod_guardiao_atlantico_sul` em `common/journal_entries/zz_brz_journal_entries.txt:1409`
- O Arquiteto das Fronteiras Brasileiras (evento `brz_hist.71`): `brz_mod_colosso_diplomatico` em `events/zz_brz_events.txt:3600`
- O Retorno da Corte: O Reino Unido de Portugal, Brasil e Algarves (evento `brz_v31_larp.6`): `brz_mod_v31_coroa_atlantico_pais` em `events/zz_brz_v31_larp_events.txt:438`
- O Grande Debate Monetário: Padrão-Ouro ou Encilhamento (evento `brz_v34.10`): `brz_v34_mod_padrao_ouro` em `events/zz_brz_v34_overhaul_events.txt:620`
- A Universidade do Rio de Janeiro (evento `brz_hist.17`): `brz_modifier_ufrj_rio` em `events/zz_brz_events.txt:1102`
- O Cristo Redentor no Alto do Corcovado (1931) (evento `brz_hist.139`): `brz_mod_cristo_redentor_corcovado` em `events/zz_brz_events.txt:7368`
- O Destino do Novo Brasil (evento `brz_hist.21`): `brz_larp_colosso_sul_mod` em `events/zz_brz_events.txt:1394`
- A Ponte do Atlântico: Comunidade Lusófona (evento `brz_hist.119`): `brz_mod_comunidade_lusofona` em `events/zz_brz_events.txt:6406`
- O Código Florestal e o Parque Nacional do Itatiaia (1934–1937) (evento `brz_hist.130`): `brz_mod_parque_itatiaia` em `events/zz_brz_events.txt:6909`
- Manguinhos e o Instituto Butantan (evento `brz_hist.15`): `brz_modifier_manguinhos_butantan` em `events/zz_brz_events.txt:977`
- Frota Mercante e Estaleiros do Atlântico Sul (decisão `brz_decision_marinha_mercante`): `brz_mod_frota_atlantica` em `common/decisions/zz_brz_decisions.txt:307`
- Café com Leite (diário `je_coffee_with_milk`): `brz_v32_equilibrio_paulista_mineiro` em `common/journal_entries/02_coffee_and_milk.txt:261`
- O Destino do Novo Brasil (evento `brz_hist.21`): `brz_larp_estado_supremo_mod` em `events/zz_brz_events.txt:1442`
- Escola de Minas de Ouro Preto (evento `brz_hist.3`): `brz_modifier_escola_de_minas_state` em `events/zz_brz_events.txt:213`
- Povoando as Américas (diário `je_south_america_migration`): `brz_v32_destino_imigrantes_sol` em `common/journal_entries/02_south_america_migration.txt:133`
- Corredor Ferroviário Bioceânico (decisão `brz_decision_corredor_bioceanico`): `brz_mod_corredor_bioceanico` em `common/decisions/zz_brz_decisions.txt:214`
- Integrando a Nação Brasileira (diário `je_brazilian_nation_building`): `brz_v32_unidade_nacional_pacifica` em `common/journal_entries/02_brazilian_nation_building.txt:48`
- O Destino do Novo Brasil (evento `brz_hist.21`): `brz_larp_imperio_cruzeiro_mod` em `events/zz_brz_events.txt:1350`
- Criar o Patrimônio Histórico Nacional (IPHAN) (decisão `brz_decision_patrimonio_iphan`): `brz_mod_patrimonio_iphan` em `common/decisions/zz_brz_decisions.txt:177`
- De Nísia Floresta às Cientistas do Século XX (1925) (evento `brz_hist.160`): `brz_mod_alianca_mulheres_ciencia` em `events/zz_brz_events.txt:8322`
- O Primeiro Censo Geral do Império (1872) (evento `brz_v34.8`): `brz_v34_mod_censo_geral_1872` em `events/zz_brz_v34_overhaul_events.txt:502`
- Do Oiapoque ao Chuí (evento `brz_hist.12`): `brz_modifier_oiapoque_chui` em `events/zz_brz_events.txt:778`
- O Grande Debate Monetário: Padrão-Ouro ou Encilhamento (evento `brz_v34.10`): `brz_v34_mod_encilhamento_credito` em `events/zz_brz_v34_overhaul_events.txt:628`
- Campanha 'O Petróleo é Nosso!' (decisão `brz_petroleo_e_nosso_decision`): `brz_modifier_petroleo_e_nosso` em `common/decisions/zz_brz_decisions.txt:32`
- Fundar o IBGE — Estatística & Geografia (decisão `brz_decision_instituto_ibge`): `brz_mod_instituto_ibge` em `common/decisions/zz_brz_decisions.txt:153`
- Do Oiapoque ao Chuí: Sertões e Fronteiras (diário `je_brz_sertoes_fronteiras`): `brz_modifier_oiapoque_chui` em `common/journal_entries/zz_brz_journal_entries.txt:746`
- Oficina do Atlântico Sul (evento `brz_hist.28`): `brz_mod_oficina_atlantico_sul` em `events/zz_brz_events.txt:1662`
- Gigante Industrial do Atlântico Sul (evento `brz_hist.10`): `brz_modifier_gigante_industrial` em `events/zz_brz_events.txt:686`
- A Era Mauá: Industrialização Nacional (diário `je_brz_era_maua`): `brz_modifier_gigante_industrial` em `common/journal_entries/zz_brz_journal_entries.txt:229`
- Consórcio Financeiro do Cruzeiro do Sul (evento `brz_v34.7`): `brz_v34_mod_consorcio_cruzeiro_sul` em `events/zz_brz_v34_overhaul_events.txt:458`
- Consórcio Financeiro do Cruzeiro do Sul (evento `brz_v34.7`): `brz_v34_mod_camara_sul_americana` em `events/zz_brz_v34_overhaul_events.txt:466`
- A Era de Ouro do Rádio e das Escolas de Samba (1932–1935) (evento `brz_hist.140`): `brz_mod_era_ouro_carnaval_radio` em `events/zz_brz_events.txt:7411`
