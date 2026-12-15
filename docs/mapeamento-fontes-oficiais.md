# Mapeamento das fontes oficiais — MiraPOA

**Escopo:** somente conteúdo público disponibilizado pela Câmara Municipal de Porto Alegre em `camarapoa.rs.gov.br` e seus subdomínios institucionais. Links para domínios externos não serão usados como fontes de dados sem autorização expressa.

**Levantamento inicial:** 14/12/2026. Este documento registra o que foi observado na navegação; não significa que a extração automatizada já esteja validada.

## Inventário por módulo

| Módulo MiraPOA | Fonte oficial identificada | Dados observados | Situação técnica |
|---|---|---|---|
| Vereadores | https://www.camarapoa.rs.gov.br/vereadores | Relação de parlamentares, partido, indicação de substituição e seção de licenciados; perfis individuais | Página acessível. Validar campos e histórico de mandato antes de armazenar |
| Perfil parlamentar | https://www.camarapoa.rs.gov.br/vereadores/aldacir-oliboni (exemplo) | Nome, partido, biografia, fotografia, projetos associados e notícias | Página acessível. Excluir e-mail e telefones do conjunto de dados do MiraPOA |
| Projetos | https://www.camarapoa.rs.gov.br/projetos | Busca por número/ano/autor/palavra-chave, tipo, autor, situação; listagem com processo, ementa, autoria e última tramitação | Página acessível. Necessário testar paginação, filtros e detalhes do processo |
| Detalhe de processo | https://www.camarapoa.rs.gov.br/processos/141242 (exemplo) | Rota oficial de detalhe do processo legislativo | Rota identificada; campos ainda não validados nesta leitura |
| Votações | https://votacoes.camarapoa.rs.gov.br/votacoes | Lista de votações, data, proposição, sim/não/abstenções e resultado; filtros Todas/Nominais/Simbólicas | Página acessível. O portal informa que não atualiza em tempo real; conferir atualidade de cada registro |
| Detalhe de votação | https://votacoes.camarapoa.rs.gov.br/votacoes/18989 (exemplo) | Rota de detalhe individual da votação | Rota identificada; validar lista nominal de votos e vínculo com processo |
| Sessões plenárias | https://www.camarapoa.rs.gov.br/sessoes_plenarias | Sessões realizadas, data, tipo, legislatura, documentos, ordem do dia, registros de pronunciamentos e link para votações | Página acessível; 3.147 registros exibidos na consulta observada |
| Reuniões de comissões | https://www.camarapoa.rs.gov.br/reunioes_de_comissoes | Data, título, pauta/descrição, proponente, reuniões futuras e realizadas | Página acessível; 4.638 registros exibidos na consulta observada |
| Despesas / transparência | https://transparencia.camarapoa.rs.gov.br/ | Portal Transparência vinculado pela página principal | O navegador de pesquisa retornou apenas estrutura parcial/área dinâmica. Categorias, filtros e arquivos ainda precisam ser identificados |
| Legislação | https://www.camarapoa.rs.gov.br/legislativo/legislacao | Página institucional de legislação; também há documentos PDF oficiais | Rota identificada; inventariar normas e metadados se necessário |
| Comissões / composição | Página de reuniões e páginas institucionais de comissões | Reuniões, pautas, proponentes e documentos/atas | Reuniões confirmadas; composição atual e histórico de integrantes ainda não mapeados |

## Canais e URLs oficiais adicionais observados

- Portal principal: https://www.camarapoa.rs.gov.br/
- Agenda institucional: https://agenda.camarapoa.rs.gov.br/ — subdomínio oficial vinculado pelo portal; utilizar somente após confirmar quais registros são pertinentes à atividade parlamentar.
- Votações: https://votacoes.camarapoa.rs.gov.br/
- Transparência: https://transparencia.camarapoa.rs.gov.br/
- Arquivos institucionais: links PDF em `camarapoa.rs.gov.br/draco/` e `camarapoa.rs.gov.br/site/`.

## API de vereadores — pendência de validação

Foi anteriormente identificado o endereço `https://portal-api.camarapoa.rs.gov.br/v1/vereadores.json` como possível endpoint oficial. A ferramenta de navegação não conseguiu abri-lo nesta verificação. O repositório contém um script de diagnóstico que consulta esse endereço sem imprimir valores de registros. Portanto, **não considerar a API validada nem consumir o JSON integral** até confirmar resposta, estrutura e campos.

Se a API responder, a extração deverá aplicar allowlist de campos públicos necessários (por exemplo: nome parlamentar, partido e situação/mandato, se esses campos existirem). Não armazenar CPF, e-mail, telefone, matrícula ou outros identificadores/contatos pessoais.

## Regras de qualidade e publicação

1. Registrar URL de origem, data/hora da coleta, período de referência e método de extração.
2. Preservar o identificador oficial do processo/votação/sessão quando disponível.
3. Distinguir projeto de lei, requerimento, indicação, moção, emenda e outros tipos de proposição.
4. Distinguir ausência de dado de valor zero; usar “não publicado”, “não localizado” ou “indisponível”.
5. Respeitar o período efetivo de exercício do titular e do suplente; não atribuir atividades fora do mandato.
6. Não inferir presença a partir de pronunciamento, nem execução de serviço a partir de pedido protocolado.
7. Não publicar dados pessoais desnecessários; filtrar no coletor antes de persistir os dados.
8. Não chamar a coleta de tempo real se a fonte não garantir atualização em tempo real.

## Próximas verificações técnicas

1. Abrir perfis de diferentes vereadores e comparar campos; identificar como o site indica titulares, suplentes, substituições e licenças.
2. Testar detalhes de processo e votação; localizar votos nominais, documentos e datas.
3. Mapear a estrutura do Portal Transparência manualmente e identificar relatórios/exportações oficiais de despesas.
4. Identificar páginas de composição das comissões e eventuais atas/relatórios.
5. Executar o script de diagnóstico da API de vereadores e revisar os logs do GitHub Actions.
6. Implementar primeiro a coleta sanitizada de vereadores; depois avançar módulo a módulo.

## Limitações deste levantamento

As páginas dinâmicas podem carregar dados por JavaScript e não expor toda a estrutura na visualização textual. A existência de uma página ou rota não prova que haja API pública estável. Cada fonte deve ser validada por teste automatizado antes de ser integrada.


## Aprofundamento: vereadores, perfis e processos (14/12/2026)

### Lista de vereadores
URL: https://www.camarapoa.rs.gov.br/vereadores

A página lista parlamentares com nome parlamentar, partido e, em alguns casos, a indicação textual de substituição de outro vereador. Mantém uma seção separada intitulada “Atualmente em Licença”. Na consulta realizada, foram exibidos nomes de titulares, substitutos e licenciados na mesma página.

**Implicação para o modelo de dados:** não tratar a lista como uma tabela simples de “vereadores ativos”. É necessário modelar:
- pessoa parlamentar;
- partido informado na página;
- condição no momento da coleta (em exercício, substituindo, em licença, quando explicitamente indicado);
- parlamentar substituído, quando indicado;
- intervalo de exercício, somente quando houver datas oficiais disponíveis.

A listagem consultada não mostrou datas de início/fim das substituições. Não inferir esses períodos apenas pela presença na lista.

### Perfil individual
Exemplo examinado: https://www.camarapoa.rs.gov.br/vereadores/aldacir-oliboni

Campos/áreas observados:
- nome parlamentar e partido;
- fotografia institucional;
- biografia e texto de apresentação;
- abas/áreas de perfil, projetos e notícias;
- lista paginada de registros associados ao parlamentar.

O perfil também publica e-mail e telefones institucionais do gabinete. **Esses campos serão deliberadamente excluídos da base do MiraPOA**, conforme a política de minimização de dados definida para o projeto.

O texto biográfico informa que é de responsabilidade do vereador e/ou gabinete. Portanto, o MiraPOA deve identificá-lo como apresentação institucional fornecida pelo gabinete, não como verificação independente.

Na amostra examinada, o perfil exibiu 1.141 registros associados, com diferentes tipos identificáveis nos títulos (PLL, REQ, PR, IND, PELO etc.). Isso demonstra que a área não deve ser rotulada genericamente como “projetos de lei”: é necessário classificar cada tipo de proposição conforme o código oficial exibido.

### Detalhe de processo
Exemplo examinado: https://www.camarapoa.rs.gov.br/processos/141242

Campos observados:
- número do processo e espécie/tipo da proposição;
- número de protocolo administrativo;
- ementa;
- data de abertura;
- autoria;
- situação;
- situação plenária;
- localização atual;
- data da última tramitação;
- documentos anexos;
- área/aba de votações;
- histórico de tramitações com setor, chegada, saída e situação.

A tela apresenta cabeçalhos para votação (data, título, sim, não, abstenções e resultado), mas na amostra consultada não foram exibidas linhas de votação. A presença do cabeçalho não prova que todos os processos tenham votação registrada nem que os votos individuais estejam disponíveis nessa tela.

### Limitações e riscos confirmados
1. A lista de vereadores é um retrato da página no momento da coleta; não fornece, na amostra visível, histórico temporal completo de exercício.
2. Perfis individuais podem misturar proposições de naturezas diferentes. A classificação deve preservar a sigla/tipo oficial.
3. Biografias são conteúdo de apresentação de autoria do gabinete/vereador.
4. Dados de contato institucional existentes na página não serão armazenados pelo MiraPOA.
5. O histórico de tramitação não deve ser confundido com votação nominal.
6. A ausência de uma linha de votação não deve ser convertida em zero votos ou “não votou”.

### Próxima validação prioritária
- Examinar os detalhes de votação nominais e verificar se cada voto individual está ligado a uma votação/processo e a um parlamentar identificável.
- Testar paginação e filtros das listas de vereadores e processos.
- Mapear a fonte oficial de presença por sessão; não usar pronunciamento como substituto de presença.
- Identificar exportações oficiais de despesas no Portal Transparência.


## Validação de votações nominais e comparecimento (14/12/2026)

### Portal de votações — lista e filtros
URL: https://votacoes.camarapoa.rs.gov.br/votacoes

A página oficial apresenta:
- lista de votações com data, título da proposição, totais de Sim/Não/Abstenções e resultado;
- filtros “Todas”, “Nominais” e “Simbólicas”;
- navegação por páginas;
- acesso ao detalhe de cada votação.

A própria página informa expressamente que as votações não são atualizadas em tempo real. O portal exibiu registros recentes de dezembro de 2026, mas o MiraPOA deverá registrar a data de coleta e nunca prometer atualização em tempo real.

### Detalhe de votação nominal
Exemplo validado: https://votacoes.camarapoa.rs.gov.br/votacoes/18987

O detalhe apresenta sessão, proposição, ementa, autoria, tipo de votação, totais, resultado, horários de início/fim e uma tabela nominal com vereador, partido e voto. A amostra incluiu valores como “Sim”, “Não”, “Não votou”, “Justificado” e “Representação externa”. Esses estados precisam ser preservados como categorias distintas; não converter “Não votou” em voto “Não”, nem converter justificativa/representação em ausência.

A página oferece exportação CSV. O coletor deverá verificar se a exportação corresponde ao mesmo registro e validar o cabeçalho antes de processá-la.

### Presença e comparecimento por sessão
URL de exemplo: https://votacoes.camarapoa.rs.gov.br/assiduidades?sessao_plenaria_id=84817

No detalhe de votação foi encontrado um link explícito “Ver registros de presença e comparecimento na sessão plenária”. A rota de comparecimento lista vereador, partido e situação, e oferece um relatório para download. Na amostra consultada, a página indicou data/hora de geração do relatório (11/12/2026 01h17min25s), enquanto o registro referia-se à sessão de 09/12/2026.

**Conclusão:** há uma fonte oficial direta para comparecimento por sessão, independente de pronunciamentos. O coletor deve armazenar separadamente a data da sessão e a data/hora de geração do relatório. Não assumir que a listagem é atualizada imediatamente após cada sessão. A rota de exemplo usa um identificador de sessão na query string; descobrir esse identificador por navegação oficial, sem adivinhar ou fabricar IDs.

### Limites e cautelas
1. A presença em sessão e a participação em uma votação são dimensões diferentes. Um vereador pode estar presente e não votar em determinada matéria.
2. A tabela de votos pode conter “Não votou”, “Justificado” e “Representação externa”; não reduzir esses estados a Sim/Não.
3. Uma votação simbólica não deve ser representada como votação nominal individual.
4. Os dados observados comprovam disponibilidade de registros nominais e de comparecimento em exemplos concretos, mas ainda falta testar paginação integral, exportações CSV, cobertura histórica e estabilidade das rotas.
5. O portal de votações declara que não atualiza em tempo real.

### Situação revisada dos módulos
- **Votações nominais:** fonte e estrutura individual validadas em exemplo real; falta teste de cobertura/paginação e CSV.
- **Presença/comparecimento:** fonte oficial por sessão localizada e validada em exemplo; falta teste de cobertura histórica e momento de atualização.
- **Despesas:** ainda sem rota/relatório de dados financeiros confirmados; continuar investigação dentro do Portal Transparência oficial.
- **Integração automática:** não iniciar até concluir os testes de cobertura, exportação, estabilidade e sanitização.


## Atualização técnica do MiraPOA (15/12/2026)

### Cadastro de vereadores
- A captura inicial publicada em `data/vereadores.json` contém 39 registros conforme a listagem oficial consultada, identificada como captura manual e datada.
- A rotina automática em `scripts/coletar_vereadores.py` recebeu tentativas progressivas de conexão e timeout ampliado.
- Foi corrigida a expressão regular que interpreta nome, partido e indicação de substituição. Antes da correção, as barras invertidas duplicadas impediam a identificação correta de espaços e parênteses.
- Foram adicionados testes automatizados para nome/partido/substituição, seção de licença e descarte de links não reconhecidos. A execução no GitHub Actions confirmou os testes como sucesso.
- A coleta real ainda falha por timeout ao conectar ao domínio oficial; a captura manual não deve ser confundida com atualização automática.

### Páginas de consulta criadas
- `vereadores.html`: cadastro inicial e filtros.
- `votacoes.html`: estrutura de consulta de votos individuais; sem registros até integração.
- `projetos.html`: estrutura de consulta de proposições; sem registros até integração.
- `presenca.html`: estrutura de consulta de comparecimento; sem registros até integração.
- `comissoes.html`: estrutura de consulta de reuniões; sem registros até integração.
- `painel.html`: navegação para os módulos e fontes oficiais.

As páginas de consulta não representam integração de dados. A coleta automática de cada módulo depende de validação de conectividade, paginação, campos, período e cobertura da fonte oficial.


## Despesas e gastos por favorecido

- Consulta oficial localizada: https://transparencia.camarapoa.rs.gov.br/despesas/gastos_por_favorecido
- Status: endereço institucional identificado; extração e semântica dos campos ainda precisam ser validadas antes da publicação de valores no MiraPOA.
- O diagnóstico automático também verificará o acesso e a estrutura dessa página. Não utilizar dados de portais de terceiros para completar a base.


## Diagnóstico de conectividade automatizada (15/12/2026)

Execução do workflow “Diagnosticar fontes oficiais de votações e presença”, run 49595473046, commit 0a8297ff486443efcd2561ebb20b014f657689f4, concluída com sucesso na execução do script.

O diagnóstico técnico verificou DNS, conexão TCP na porta 443 e requisição HTTPS para quatro endereços institucionais:

| Fonte | DNS | TCP 443 | HTTP |
|---|---|---|---|
| Lista de vereadores (www.camarapoa.rs.gov.br) | Resolvido para 200.169.22.216 | Timeout | Não obtido |
| Votações (votacoes.camarapoa.rs.gov.br) | Resolvido para 200.169.22.216 | Timeout | Não obtido |
| Assiduidade (votacoes.camarapoa.rs.gov.br) | Resolvido para 200.169.22.216 | Timeout | Não obtido |
| Transparência (transparencia.camarapoa.rs.gov.br) | Resolvido para 200.169.22.216 | Timeout | Não obtido |

### Interpretação correta

- A resolução DNS funcionou para todos os endereços.
- A conexão TCP com a porta HTTPS falhou por timeout em todos os quatro endereços.
- Não houve resposta HTTP; portanto, não foi possível inspecionar HTML, formulários, links ou exportações nesta execução.
- Como até o site principal de vereadores falhou no mesmo ambiente, o resultado aponta para uma limitação de conectividade entre o runner do GitHub Actions e o endereço institucional, e não para um problema exclusivo da aplicação de votações.
- Este diagnóstico não prova que o portal esteja fora do ar para usuários comuns. Também não permite concluir se há bloqueio de rede, firewall, rota, proteção institucional ou indisponibilidade do servidor.

O relatório técnico foi anexado à execução como artefato diagnostico-fontes-oficiais, com retenção de 14 dias.

### Decisão técnica

Não implementar raspagem, API alternativa ou coleta indireta enquanto a conectividade não for restabelecida ou enquanto não houver outro canal oficial validado. Não usar serviços de terceiros para substituir a fonte. Próxima investigação: comparar o acesso pelo navegador do usuário com a execução automatizada e, se o acesso local funcionar, avaliar uma rotina de exportação iniciada pelo usuário ou outra integração oficial permitida, com validação e registro de origem.


## Presença e comparecimento — preparação da validação de dados (15/12/2026)

Fonte institucional identificada: `https://votacoes.camarapoa.rs.gov.br/assiduidades?sessao_plenaria_id=84817`. O detalhe de uma votação nominal também apresenta o link “Ver registros de presença e comparecimento na sessão plenária”. A consulta automatizada pelo GitHub Actions não conseguiu estabelecer conexão HTTPS com o subdomínio institucional; isso não demonstra indisponibilidade para o público.

### Modelo mínimo previsto para cada registro

- `session_id`: identificador da sessão no sistema oficial;
- `session_date`: data da sessão;
- `session`: denominação oficial da sessão;
- `parliamentarian`: nome como publicado no relatório;
- `status`: texto de comparecimento tal como publicado, sem converter categorias;
- `report_url`: URL do relatório institucional.

Metadados da base: `source`, `collected_at`, `collection_method` e `period`.

Foi criado `scripts/validar_presenca.py` e seus testes em `tests/test_validar_presenca.py`. O validador exige URL institucional HTTPS, datas ISO, campos mínimos e unicidade de parlamentar por sessão. Não impõe categorias presumidas de presença: o valor de `status` deve preservar o texto oficial. Não infere presença ou falta a partir de votos, pronunciamentos ou ausência de registro.

**Limitação atual:** ainda não foi possível inspecionar a estrutura do relatório de assiduidade pelo ambiente de execução. Portanto, `data/presenca.json` permanece ausente e nenhum registro de presença foi publicado. Antes de construir um importador específico, é necessário validar um relatório real e verificar se existe exportação CSV ou PDF, bem como o significado exato das categorias exibidas.
