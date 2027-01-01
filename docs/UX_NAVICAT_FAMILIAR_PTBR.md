# OpenNavicat: experiência familiar ao Navicat Premium 17

Referência funcional: guia Navicat Premium 17 para Windows enviado pelo usuário.
As páginas indicadas são as páginas impressas do manual, não necessariamente as posições do arquivo PDF.

## Princípios

- Reaproveitar **fluxos familiares**, sem copiar imagens, ícones, textos longos, marcas, telas proprietárias ou código do Navicat.
- Preservar uma identidade visual própria e o código aberto do OpenNavicat.
- Garantir que ações comuns continuem disponíveis diretamente; organizar ações avançadas sem removê-las.
- Preferir componentes Qt nativos, com layout responsivo e acessível a teclado.
- Oferecer Português (Brasil); manter fallback para inglês durante a tradução parcial.
- Não alterar SQL, operações perigosas nem a lógica dos drivers nesta etapa.

## Alterações implementadas no protótipo desta branch

| Área | Descrição | Referência do guia |
| --- | --- | --- |
| Janela principal | Painéis de navegação/editor/IA redimensionáveis e persistentes | Cap. 2, pp. 27–29 |
| Painel de informações | Dock ajustável com metadados do objeto selecionado; opção Exibir → Informações agora funciona | Cap. 2, pp. 28–29 |
| Modo de foco | Oculta/restaura navegação, informações e IA sem perder a disposição anterior | Cap. 2 / 23 |
| Abas | Abas de documento com botões de rolagem e título completo como dica | Cap. 2, pp. 27–29 |
| Menu Ferramentas | Submenus de transferência, sincronização, modelagem e administração | Cap. 2 e 14 |
| Barra principal | Ações frequentes visíveis; secundárias sob Mais ferramentas | Cap. 2, p. 27 |
| Navegação | F5 atualiza o banco/conexão selecionados; Ctrl+F foca filtro | Cap. 2 e 23 |
| Editor de dados | Barra condensada por tarefa e ações avançadas no menu | Cap. 6, pp. 93–118 |
| Editor de dados | F5, Insert, Ctrl+Delete, Ctrl+S e Ctrl+R, com foco no editor | Cap. 23, pp. 379–380 |
| Editor SQL | Executar, formatar, abrir, salvar, trechos e Ferramentas SQL organizados | Cap. 8, pp. 124–136 |
| Editor SQL | Separação entre código e resultado ajustável e persistente | Cap. 8 |
| Editor SQL | Indicador de linha/coluna do cursor | Usabilidade |
| Designer de tabela | Campos em grade ampla; DDL em painel inferior sempre visível | Cap. 5/23 |
| Designer de tabela | Botões essenciais e menu das ações de ordenação dos campos | Cap. 5/23 |
| Tradução | Locale pt_BR com fallback; cobertura parcial verificada por testes | Configurações |

## Atalhos relevantes

| Ação | Atalho nesta branch |
| --- | --- |
| Nova conexão | Ctrl+N |
| Nova consulta | Ctrl+Q (Ctrl+T também) |
| Executar SQL no editor | Ctrl+R (Ctrl+Enter também) |
| Executar todas as instruções | Ctrl+Shift+Enter |
| Salvar consulta | Ctrl+S |
| Localizar no editor SQL | Ctrl+F |
| Filtrar conexões (navegação) | Ctrl+F quando a navegação tem foco |
| Atualizar item na árvore | F5 quando a navegação tem foco |
| Modo de foco | F11 |
| Tela cheia | Ctrl+Shift+F11 |
| Próxima aba | Ctrl+Tab |
| Atualizar registros | F5 com foco na tabela |
| Adicionar registro | Insert com foco na tabela |
| Excluir registros | Ctrl+Delete com foco na tabela |
| Salvar alterações na tabela | Ctrl+S com foco na tabela |
| Aplicar filtro na tabela | Ctrl+R com foco na tabela |

**Atenção:** o manual usa outras combinações para certos modos do editor (por exemplo, executar instrução corrente), que ainda precisam de correspondência funcional exata.

## Checklist de verificação manual

- [ ] Abrir o aplicativo sem conexões e alternar idioma para pt-BR.
- [ ] Testar 1280×720, 1366×768, 1920×1080 e escalonamento Windows 125%/150%.
- [ ] Arrastar divisores de navegação, workspace e editor SQL; reiniciar e verificar persistência.
- [ ] Abrir múltiplas abas e conferir rolagem e dicas de títulos.
- [ ] Verificar menu Ferramentas e barra Mais ferramentas sem perder ações.
- [ ] Alternar Exibir → Painel de informações e conferir metadados ao selecionar tabelas e bancos.
- [ ] Ativar F11, conferir modo de foco e retorno do estado anterior dos painéis.
- [ ] Confirmar que Ctrl+Q abre consulta (não fecha o aplicativo).
- [ ] Testar editor de dados com a base `loja_teste`, incluindo atualização, filtro, desfazer, edição e menu avançado.
- [ ] Conferir SQL em SELECT e DML; os comandos de escrita devem manter confirmação de segurança.
- [ ] Conferir novo designer de tabela: campo novo, edição, ALTER no painel inferior e cópia de DDL.
- [ ] Conferir atalhos apenas quando a área correspondente está ativa.
- [ ] Testar pt-BR e fallback inglês nas telas ainda sem tradução.
- [ ] Verificar que o aplicativo continua funcional em en-US.

## Build

A build Windows desta branch é **manual** em
`.github/workflows/windows-gui-preview.yml`: GitHub Actions → Windows GUI preview (pt-BR) → Run workflow,
selecionando a branch `feat/interface-navicat-ptbr`. O fluxo só deve ser executado após um lote
significativo de alterações, não a cada pequeno commit.

Esta branch é experimental. Não mesclar na `master` antes de validar a interface real e os testes.
