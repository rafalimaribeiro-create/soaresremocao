# Soares e Ribeiro — site institucional

Site estático (HTML, CSS e JavaScript puros, sem build) de escritório de advocacia com atuação
em **remoção de servidor público** e **inventário extrajudicial e judicial**.

## Estrutura

```
index.html                     Página inicial (áreas, método, FAQ, contato)
remocao-servidor-publico.html  Remoção: modalidades, requisitos, prova, via judicial
inventario.html                Inventário: vias, prazos, documentos, ITCMD, comparativo
politica-de-privacidade.html   LGPD
robots.txt / sitemap.xml       SEO
assets/css/styles.css          Folha de estilos única
assets/js/main.js              Menu, FAQ, validação e envio do formulário
assets/img/favicon.svg         Ícone
```

## Como visualizar localmente

Abrir `index.html` no navegador já funciona. Para servir por HTTP:

```bash
python3 -m http.server 8000
# http://localhost:8000
```

## O que personalizar antes de publicar

Os dados abaixo estão como **espaços reservados** e aparecem em todas as páginas.
Um `grep` localiza cada ocorrência:

| Item | Situação | Onde |
|---|---|---|
| Nome do escritório | `Soares e Ribeiro` — confirmar com o contrato social | todas as páginas |
| Sócios e OAB | preenchidos (OAB/DF 33.915 e 35.840) | seção "Sócios" e rodapé |
| Telefones | preenchidos | páginas + `assets/js/main.js` |
| Domínio | `soareseribeiro.adv.br` | `CNAME`, `canonical`, Open Graph, `sitemap.xml`, `robots.txt` |
| **E-mail institucional** | **pendente** — sem caixa postal ainda | `CONFIG.email` em `assets/js/main.js` e comentário no HTML |
| **Endereço profissional** | **pendente** — hoje só "Brasília/DF" | coluna de contato e rodapé |

O arquivo `CNAME` na raiz é o que informa o domínio ao GitHub Pages — não o apague.

## Formulário de contato

Sem back-end, o formulário valida os campos e monta a mensagem:

- **Enviar por e-mail** — abre o cliente de e-mail do visitante com o texto pronto (`mailto:`);
- **Enviar por WhatsApp** — abre o WhatsApp com a mesma mensagem.

Para receber as mensagens direto na caixa de entrada, preencha `endpoint` em
`assets/js/main.js` com a URL de um serviço de formulários (Formspree, Basin, Netlify Forms etc.).
Com o `endpoint` definido, o envio passa a ser feito por `fetch` em segundo plano, com mensagem de
confirmação na própria página.

```js
var CONFIG = {
  email: 'contato@seudominio.com.br',
  whatsapp: '5511999999999',
  endpoint: 'https://formspree.io/f/xxxxxxx',
  analytics: 'G-XXXXXXXXXX'
};
```

## Medição de audiência

Preencha `analytics` em `assets/js/main.js` com o ID de medição do Google Analytics 4
(formato `G-XXXXXXXXXX`), obtido em analytics.google.com. **Com o campo vazio, nada é
carregado e nenhum cookie é gravado** — o site funciona normalmente sem medição.

Com o ID preenchido, o visitante vê um aviso no primeiro acesso e escolhe:

- **Aceitar** → o Analytics é carregado, com IP anonimizado, e a escolha fica no navegador dele;
- **Recusar** → nenhum script de terceiro é baixado e o aviso não volta a aparecer.

Eventos registrados automaticamente:

| Evento | Quando dispara | Parâmetros |
|---|---|---|
| `contato_whatsapp` | botão flutuante ou envio do formulário pelo WhatsApp | `origem`, `assunto` |
| `envio_formulario` | envio por e-mail ou por endpoint | `canal`, `assunto` |
| `contato_telefone` | clique em qualquer telefone do site | `numero` |

No GA4, marque esses eventos como conversão em *Administrador → Eventos* para medir
quantos contatos o site gera.

## Publicação

O site é publicado automaticamente no **GitHub Pages** pelo workflow `.github/workflows/pages.yml`:
todo push na branch de trabalho republica em cerca de um minuto. O domínio é `soareseribeiro.adv.br`,
apontado por registros A no Registro.br para os IPs do GitHub Pages.

Por ser estático, também funciona em qualquer outra hospedagem (Netlify, Vercel, Cloudflare Pages
ou FTP tradicional), bastando subir os arquivos preservando a estrutura de pastas.

## Design

Paleta sóbria, apropriada ao setor:

| Token | Cor | Uso |
|---|---|---|
| `--ink` | `#0f1b26` | azul-petróleo escuro: topo, rodapé, títulos |
| `--graphite` | `#33414f` | textos de apoio |
| `--bronze` | `#8a6f45` | acento discreto (fios, ícones, foco) |
| `--sand` | `#f0ece4` | faixa alternada |
| `--bg` | `#f6f7f9` | fundo de seções |

Tipografia: *Source Serif 4* nos títulos e *Inter* no texto corrido, com fallback para fontes do
sistema. Sem animações chamativas, sem carrossel e sem imagens de banco de imagens — a sobriedade
é o próprio recurso visual.

Acessibilidade: navegação por teclado, link de pulo para o conteúdo, foco visível, rótulos
associados, `aria-live` no retorno do formulário e respeito a `prefers-reduced-motion`.

## Conformidade com as normas da OAB

O conteúdo foi redigido em tom informativo, sem promessa de resultado, sem menção a valores de
honorários e sem elementos de captação de clientela, observando o Código de Ética e Disciplina da
OAB e o Provimento nº 205/2021 do Conselho Federal da OAB. Os textos jurídicos são de caráter
geral — **revise-os com o advogado responsável antes de publicar**, especialmente os trechos sobre
regimes estaduais e municipais, alíquotas e prazos, que variam por localidade e mudam com
frequência.

## Cache do navegador

`assets/css/styles.css` e `assets/js/main.js` são servidos com um carimbo de
versão no endereço (`?v=` + hash do conteúdo). Sem ele, o navegador continua
usando a versão antiga depois de um deploy, porque o nome do arquivo não muda.

**Ao alterar o CSS ou o JS, rode `python3 versao.py` antes do commit.** O script
recalcula o hash e reescreve o `?v=` nas 14 páginas. É idempotente: rodar duas
vezes não faz diferença.

## Sitemap e IndexNow

`sitemap.py` regenera o `sitemap.xml` com `lastmod` tirado do `dateModified`
do JSON-LD de cada página — a data em que o conteúdo mudou, não a do carimbo
de cache. Rodar depois de publicar artigo:

    python3 sitemap.py

A chave do IndexNow fica num arquivo `<chave>.txt` na raiz. Para avisar o
Bing e o Yandex de uma página nova:

    curl -s -X POST https://api.indexnow.org/IndexNow \
      -H 'Content-Type: application/json' \
      -d '{"host":"soareseribeiro.adv.br","key":"<chave>","urlList":["https://soareseribeiro.adv.br/nova-pagina.html"]}'
