# Pauta editorial

Arquivo lido e atualizado pela rotina semanal de publicação. Mantenha-o em dia:
é ele que evita tema repetido.

## Publicados

| Data | Artigo | Arquivo |
|---|---|---|
| 2026-12-16 | Herdeiro menor no inventário: o que o art. 12-A permitiu e quando o juízo continua obrigatório | `herdeiro-menor-inventario-extrajudicial-art-12-a.html` |
| 2026-12-09 | Exercício provisório e licença para acompanhar cônjuge: quando cabe cada um | `licenca-afastamento-conjuge-exercicio-provisorio.html` |
| 2026-12-02 | Inventário extrajudicial quando há testamento: o que mudou e o que ainda exige juízo | `inventario-extrajudicial-com-testamento.html` |
| 2026-11-25 | Prescrição da ação disciplinar: quando o processo não pode mais punir | `prescricao-acao-disciplinar.html` |
| 2026-11-23 | Agravo interno no STJ e a Instrução Normativa 47/2026 | `agravo-interno-stj-instrucao-normativa-47-2026.html` |
| 2026-11-18 | Sindicância e PAD: a diferença que define o alcance da punição | `sindicancia-e-pad-diferenca.html` |
| 2026-11-17 | O que o STJ decidiu sobre remoção por motivo de saúde (REsp 2.151.392) | `stj-remocao-motivo-de-saude-resp-2151392.html` |
| 2026-11-11 | Cerceamento de defesa em PAD: as falhas que comprometem o processo | `cerceamento-de-defesa-pad.html` |
| 2026-11-04 | O que fazer ao ser notificado de um processo administrativo disciplinar | `notificado-processo-administrativo-disciplinar.html` |
| 2026-10-28 | Remoção por motivo de saúde quando a junta médica oficial diverge do laudo particular | `remocao-motivo-de-saude-junta-medica-oficial.html` |
| 2026-10-21 | Fiança locatícia: o que o fiador assume e como se exonerar | `fianca-locaticia-fiador-exoneracao.html` |
| 2026-10-20 | Cobrança por estimativa: o STJ, o Ecad e os hotéis | `cobranca-por-estimativa-ecad-hoteis-stj.html` |
| 2026-10-15 | Despejo por falta de pagamento: o procedimento e a purgação da mora | `despejo-por-falta-de-pagamento-purgacao-da-mora.html` |
| 2026-10-13 | Guia do locador: como alugar seu imóvel com segurança | `guia-do-locador.html` |
| 2026-10-13 | Guia do locatário: o que verificar antes de assinar | `guia-do-locatario.html` |
| 2026-10-08 | Remoção negada por "ausência de interesse da Administração" | `remocao-negada-interesse-da-administracao.html` |
| 2026-10-08 | Pagamento do imposto no inventário judicial e extrajudicial | `pagamento-itcmd-inventario-judicial-extrajudicial.html` |
| 2026-10-08 | Perdi o prazo do inventário no DF: ainda existe multa de 20%? | `prazo-inventario-multa-itcd-df.html` |

## Fila (próximos temas, em ordem)

1. Remoção por processo seletivo: como atacar critérios de edital
2. Sobrepartilha: bens descobertos depois de encerrado o inventário
3. Cessão de direitos hereditários: o que é, quando serve e os efeitos tributários
4. Redistribuição, cessão e remoção: três institutos que não se confundem
5. Inventário negativo: para que serve e quando é exigido
6. Alvará judicial para levantamento de FGTS, PIS e pequenas quantias

## Regras de redação

Valem para todo artigo publicado neste site.

**Tom e conformidade (Provimento nº 205/2021 do CFOAB)**

- caráter informativo; nunca oferta de serviço nem captação;
- sem promessa ou garantia de resultado, ainda que implícita;
- sem valores de honorários, preços, promoções ou descontos;
- sem a palavra "especialista" e sem superlativos sobre o escritório;
- sem nome de cliente e sem caso concreto identificável.

**Precisão jurídica**

- citar a norma pelo nome e número, para que o leitor confira na fonte;
- preferir temas de legislação estável (CPC, Lei 8.112/1990, Lei 9.784/1999)
  aos de legislação local volátil;
- **não publicar percentual, alíquota, prazo local ou valor que não tenha sido
  confirmado em fonte primária acessível.** Não sendo possível confirmar,
  descrever o mecanismo sem o número e orientar o leitor a conferir no ente
  competente;
- deixar explícito quando o texto trata do regime federal e não do estadual
  ou municipal;
- encerrar com a nota informativa padrão, no bloco `.note`.

**Forma**

- 1.000 a 1.400 palavras;
- português do Brasil, frases diretas, sem jargão desnecessário;
- estrutura igual à dos artigos existentes: `page-head`, índice lateral `.toc`
  com âncoras, `.prose`, bloco final de contato e CTA;
- JSON-LD de `Article` e de `BreadcrumbList`;
- registro nos cinco lugares da lista abaixo.

## Ao publicar: os cinco registros

Todo artigo novo precisa ser registrado em cinco lugares. Os quatro primeiros
são rotina. **O quinto é o que mais se esquece, e é o que mais importa.**

1. **`artigos.html`** — no topo da lista `<ul class="artigos">`.
2. **`sitemap.xml`** — com `<lastmod>` na data de publicação. Rodar
   `python3 sitemap.py` faz isso e regenera as demais datas a partir do
   `dateModified` de cada página. Sitemap sem `lastmod` é sinal que o Google
   usa para decidir se vale rastrear de novo; sem ele a página entra na fila
   e fica em "Descoberta: no momento, não indexada".
3. **`llms.txt`** — na seção `## Artigos`, no mesmo formato das outras linhas:
   título, URL, data e descrição.
4. **Este arquivo** — na tabela "Publicados", removendo o tema da fila e
   renumerando-a.
5. **A página-pilar da área** — como mais um card na seção de artigos
   relacionados.

### Por que o quinto

É o que sustenta a ligação interna do site. Sem ele o artigo nasce órfão, com
um único link de entrada vindo de `artigos.html`, e tende a não ser indexado.
As páginas-pilar são as que concentram autoridade: `inventario.html` tem 75
links de entrada e a capa, 125.

Em 16/12/2026 o artigo sobre herdeiro menor foi publicado e registrado nos
quatro primeiros lugares, mas não no quinto. Foi corrigido à mão no dia
seguinte. É exatamente esse o erro que esta seção existe para evitar.

### Onde fica o card

A seção é `<section class="section section--sand artigos-da-area">`. Dentro
dela há um `<div class="cards">` com um `<article class="card">` por artigo:
`h3` com o título, `p` com a descrição e `p.card__link` com o link
"Ler o artigo". O card novo entra no **início** da grade.

A página-pilar conforme o tema:

| Tema | Página-pilar |
|---|---|
| Remoção de servidor, exercício provisório, licença para acompanhar cônjuge | `remocao-servidor-publico.html` |
| Inventário, partilha, ITCMD, sucessões | `inventario.html` |
| Locação, despejo, fiança, Lei do Inquilinato | `locacao.html` |
| PAD, sindicância, prescrição disciplinar, defesa de servidor | `pad-sindicancia-defesa-servidor.html` |

Não cabendo em nenhuma, diga isso no relatório em vez de forçar.

## Antes do commit

- **`python3 versao.py`** — recarimba as versões de CSS e JS. Sem isso a
  página nova sai com carimbo velho e o visitante pega folha de estilo
  desatualizada.
- **Validação em navegador** — sem rolagem horizontal nem erro de JS em 390,
  768 e 1440px. Use o caminho estável **`/opt/pw-browsers/chromium`**, que é
  um link simbólico. O diretório com número de versão muda entre contêineres
  e **não deve ser escrito no código**: até 17/12/2026 o roteiro da rotina
  apontava para `chromium-1194`, que já não existia, e a validação vinha
  sendo pulada em silêncio. Se o link não existir, descubra o caminho com
  `ls -d /opt/pw-browsers/chromium*` em vez de desistir da validação, e lance
  com `args: ['--no-sandbox']`.
- **Push rejeitado por não ser fast-forward** significa que outra sessão
  trabalhou no mesmo repositório. Não force o push nem reescreva histórico:
  `git fetch origin claude/magical-dirac-u1kbuf && git merge --no-edit FETCH_HEAD`,
  resolva o que conflitar, rode `versao.py` de novo e publique.

## Convenções que não devem ser reinventadas

- O escritório se chama **Soares e Ribeiro Advocacia** em todo lugar, inclusive
  no JSON-LD. Nunca "Advogados", nunca só "Soares e Ribeiro": três grafias
  diferentes dividem a entidade e nenhuma acumula autoridade.
- A autoria em JSON-LD é um **array com as duas pessoas**, cada uma com
  `identifier` da OAB, foto e `worksFor` — não uma `Organization` genérica.
- O `section.page-head` leva o botão de WhatsApp em `div.hero__actions`, com
  `data-wa-origem` da área (`remocao_topo`, `inventario_topo`, `locacao_topo`,
  `pad_topo`) e o rótulo correspondente.
- Marcação `FAQPage` só com seção de perguntas **visível** na página. Schema
  que não corresponde ao conteúdo é penalizado.
