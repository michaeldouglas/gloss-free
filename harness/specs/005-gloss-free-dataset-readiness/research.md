# Parte 1 — Definição operacional preliminar das dimensões

**Feature**: `005-gloss-free-dataset-readiness`  
**Estado**: Parte 1 aprovada em revisão humana condicionada; correções solicitadas incorporadas em 2026-12-06. Parte 2 aprovada pelo usuário em 2026-12-06; Partes 3–8 avançaram por checkpoints internos.  
**Data da elaboração**: 2026-12-06  
**Escopo**: tarefas T005–T006. Este documento não executa análise de dados, cálculo de métricas, anotação audiovisual, inferência, treinamento, fine-tuning, criação de splits ou decisão de readiness.

## Interpretação e proveniência

Esta matriz é uma definição operacional preliminar, não um método validado. A revisão humana de 2026-12-06 aprovou a estrutura metodológica condicionada às correções descritas neste documento; a aprovação não valida métricas, thresholds, pesos, modelos ou decisões de readiness. “Evidência disponível” significa evidência documental já registrada nas projeções rastreadas das Etapas 1 e 2, conforme [spec.md](spec.md), [readiness-contract.md](contracts/readiness-contract.md), os closeouts da Etapa 1 e o closeout Stage 2. Nenhum dataset ou artefato bruto/local ignorado foi aberto ou recalculado para este trabalho.

As dimensões só têm significado sob o contexto `dataset × tarefa × perfil de modelo/arquitetura × protocolo`. As métricas listadas são candidatas a especificação futura: denominadores, validade, thresholds e regras de interpretação ainda dependem de revisão e evidência. “Critério candidato” descreve uma condição qualitativa a avaliar, não um threshold ou gate aprovado.

## Matriz das dez dimensões

### 1. Integridade e proveniência

- **Definição operacional**: rastreabilidade entre unidade de dado, arquivo/fonte, versão, anotação, fingerprint e artefato derivado, junto da verificação de consistência/reconciliação no escopo declarado.
- **Pergunta científica**: é possível identificar e reproduzir exatamente quais unidades e versões sustentam uma alegação sobre o dataset e a tarefa?
- **Finalidade aplicável**: requisito transversal a todas as finalidades; não demonstra validade linguística nem utilidade para treinamento.
- **Métricas candidatas**: cobertura de proveniência; proporção de itens reconciliados; contagens de ausências, extras e duplicatas; completude de campos requeridos; consistência dos fingerprints. Fórmulas e denominadores precisam ser definidos por inventário.
- **Evidências necessárias**: manifests versionados, hashes, inventário, logs, regras de reconciliação, fonte dos rótulos e escopo do que foi verificado.
- **Evidência disponível das Etapas 1/2**: Stage 1 registra fechamento global `GO`, manifests validados de 4.086 itens V-LIBRASIL e 800 MINDS-Libras e fingerprints no contrato; closeouts registram reconciliação e limites. Stage 2 identifica run canônico `20261107T190651Z-bacdbe5`, provenance e outputs descritivos.
- **Lacunas**: verificar correspondência atual de cada artefato/fingerprint ao avaliar; completar proveniência de anotações e de associações vídeo–target por tarefa; evidência histórica não equivale a inventário completo de todos os materiais associados.
- **Limitações**: consistência técnica do inventário não prova correção de rótulo, conteúdo em Libras, qualidade do vídeo ou adequação para uma tarefa.
- **Critérios candidatos**: bloquear interpretação dependente de fonte ausente, escopo não coberto ou fingerprint divergente; não converter contagens herdadas em gate universal.

### 2. Qualidade técnica

- **Definição operacional**: propriedades de arquivo/formato e propriedades visuais perceptuais que afetam a observabilidade do vídeo, avaliadas separadamente da qualidade linguística do conteúdo. A adequação depende da tarefa, do protocolo e da versão do método.
- **Pergunta científica**: os vídeos satisfazem requisitos técnicos explicitamente justificados para a unidade e o uso pretendidos?
- **Finalidade aplicável**: representação visual, reconhecimento isolado/contínuo e tradução; perfil multimodal pode adicionar requisitos específicos.
- **Métricas candidatas — propriedades técnicas**: distribuição/cobertura de resolução, proporção, codec, taxa de quadros, número de quadros, duração, legibilidade/decodificação e compatibilidade com requisitos versionados.
- **Métricas candidatas — qualidade perceptual**: nitidez e desfoque; iluminação/exposição; enquadramento; oclusão; visibilidade de mãos, rosto e corpo; continuidade visual entre quadros/trechos; estabilidade de imagem e artefatos de compressão perceptualmente observáveis. Candidatos computacionais e escalas humanas ainda precisam ser especificados e validados; não se presume métrica ou limiar aprovado.
- **Métricas candidatas — qualidade linguística**: não pertence à dimensão técnica; sinalização, identidade Libras, legibilidade linguística, conteúdo dentro do domínio e adequação de tradução são avaliados nas dimensões 6, 8 e 9, com evidência linguística própria.
- **Evidências necessárias**: metadados versionados, documentação dos requisitos de aquisição/modelo, medições reproduzíveis e protocolo de avaliação perceptual validado com referência humana quando necessário. Para avaliação linguística, usar protocolo e anotação separados.
- **Evidência disponível das Etapas 1/2**: Stage 1 registra validação técnica dos arquivos e metadados; Stage 2 publica distribuições de resolução, aspecto, FPS, codec, duração e quadros.
- **Lacunas**: metadados não avaliam nitidez/desfoque, iluminação, enquadramento, oclusão, visibilidade de mãos/rosto/corpo, continuidade visual, compressão perceptual ou decodificação integral de todos os frames.
- **Limitações**: limites técnicos dependem do modelo, tarefa e protocolo; heterogeneidade não é automaticamente defeito.
- **Critérios candidatos**: comparar requisitos explícitos com medições versionadas; classificar como insuficiente quando requisito necessário ou sua evidência não estiver especificado. Não reutilizar tolerância operacional de FPS como readiness threshold.

### 3. Adequação temporal

- **Definição operacional**: cobertura e resolução temporal do vídeo em relação aos fenômenos/signos e ao sampling que a tarefa e o protocolo precisam observar.
- **Pergunta científica**: a sequência temporal disponível permite observar os movimentos, transições e pistas não manuais relevantes à finalidade?
- **Finalidade aplicável**: reconhecimento contínuo, tradução gloss-free e representação visual temporal; pode não ser central para tarefa estritamente estática ou classificador de frame, cuja definição exige justificativa.
- **Métricas candidatas**: FPS, duração, quadros por clipe, cobertura temporal, proporção retida sob sampling candidato e intervalos observáveis. A preservação de mãos, transições e pistas não manuais exige validação de conteúdo/percepção, não apenas estatística de metadados.
- **Evidências necessárias**: timestamps/frames com origem, protocolo de sampling, fenômenos linguísticos relevantes e protocolo de inspeção ou anotação validado.
- **Evidência disponível das Etapas 1/2**: distribuições de FPS, duração e número de quadros por dataset; Stage 1 documenta como `fps` foi interpretado operacionalmente.
- **Lacunas**: nenhuma evidência rastreada nesta formalização demonstra que um sampling preserva formas de mão, movimento, transição, expressão facial ou componentes não manuais.
- **Limitações**: estatísticas agregadas ocultam trechos críticos; adequação depende da tarefa, câmera, sujeito e método de amostragem.
- **Critérios candidatos**: avaliar requisitos temporais por protocolo e verificar preservação em amostras anotadas por especialistas; resultados e thresholds precisam de validação, sem assumir FPS mínimo universal.

### 4. Cobertura

- **Definição operacional**: representação observada de classes, combinações, sinalizadores, domínios e targets requeridos pela tarefa, em relação a um universo explicitamente definido.
- **Pergunta científica**: que partes do universo de uso/tarefa estão presentes, ausentes ou não documentadas na população avaliada?
- **Finalidade aplicável**: reconhecimento isolado/contínuo, tradução, adaptação/fine-tuning e avaliação; para representação visual, descrever o universo amostrado sem afirmar cobertura semântica não medida.
- **Métricas candidatas**: frequência e proporção por classe/combinação; cobertura `class × signer`; contagem de categorias/targets e missingness sob denominador declarado. Representatividade populacional não deve ser inferida destas quantidades sozinhas.
- **Evidências necessárias**: taxonomia e população-alvo versionadas, inventário de rótulos e unidade, contagens por estratos justificáveis e registro de itens ausentes.
- **Evidência disponível das Etapas 1/2**: Stage 2 documenta classes observadas, sinalizadores e cruzamentos `class × user_id`; MINDS-Libras tem cobertura publicada de `20 × 8 × 5 = 800`; V-LIBRASIL tem 1.364 classes observadas contra 1.366 declaradas no card e seis lacunas descritas com causas distintas.
- **Lacunas**: relação entre universo observado e finalidade futura; targets para tradução; cobertura linguística/pragmática e de contextos de uso.
- **Limitações**: frequência não define balanceamento desejável, suficiência amostral nem representatividade; IDs e fontes de datasets diferentes não são combináveis sem evidência.
- **Critérios candidatos**: declarar cobertura/missingness somente com denominador e universo; distinguir ausência verificada de campo ausente ou inventário incompleto; sem percentuais mínimos presumidos.

### 5. Diversidade

- **Definição operacional**: variação documentada nas condições que possam afetar o uso pretendido, incluindo sinalizadores, execução, conteúdo, captura e propriedades técnicas, sempre por atributos efetivamente observados.
- **Pergunta científica**: quais variações observadas estão representadas e quais dimensões relevantes à população-alvo permanecem desconhecidas?
- **Finalidade aplicável**: todas as finalidades de treinamento e avaliação; o sentido de diversidade depende do estimando de generalização e população-alvo.
- **Métricas candidatas**: número/frequência de sinalizadores e categorias documentadas; dispersão entre categorias; cobertura cruzada; diversidade de condições de captura somente quando etiquetadas com provenance. Não propor proxy demográfico sem fonte.
- **Evidências necessárias**: atributos autorizados e relevantes, definições estáveis, provenance, consentimento/uso aplicável e descrição da população-alvo.
- **Evidência disponível das Etapas 1/2**: variação de cobertura por classe/sinalizador e distribuições técnicas; comparação descritiva entre corpora separados.
- **Lacunas**: evidência insuficiente sobre demografia, proficiência, dialeto/região, condições de captura e fatores culturais; identidades de sinalizadores são locais a cada corpus.
- **Limitações**: número de categorias não mede diversidade linguística ou demográfica; não inferir atributos sensíveis, ambiente ou causa a partir de vídeo/metadados sem fundamento.
- **Critérios candidatos**: relatar separadamente cada atributo observável e sua missingness; relacionar variação ao estimando de generalização somente após revisão científica e ética.

### 6. Sign Language Content Validity

- **Definição operacional**: evidência humana rastreável, no nível vídeo e intervalo temporal, que separa (a) atividade de sinalização, (b) identidade linguística, (c) relevância/domínio para a tarefa e (d) existência e adequação da supervisão necessária à tradução gloss-free.
- **Pergunta científica**: quais intervalos contêm atividade de sinalização; que evidência permite identificar Libras; quais trechos são relevantes ao domínio; e há ligação supervisora legítima entre Libras contínua e texto-alvo em português para a tarefa definida?
- **Finalidade aplicável**: sinalização e identidade são relevantes a reconhecimento de língua de sinais; domínio é dependente da tarefa; adequação gloss-free exige evidência adicional específica de tradução contínua e alvo em português. Não há aprovação automática por detecção ou identificação de Libras.
- **Métricas candidatas**: cobertura e qualidade da segmentação temporal; distribuição de rótulos humanos `PRESENT/ABSENT/MIXED/UNKNOWN`, identidade (`LIBRAS/OTHER_SIGN_LANGUAGE/GESTURE_OR_MIME/UNKNOWN`) e domínio; concordância entre anotadores e adjudicação. Para um futuro avaliador automático, medir falsos positivos e falsos negativos contra referência humana, calibração de confiança, taxa de abstenção/revisão, taxa de aceitação indevida de vídeos inadequados, desempenho por tipo de conteúdo e incerteza, e generalização para vídeos não vistos. Todas são candidatas; definições operacionais, denominadores e thresholds ainda não foram validados para estes corpora.
- **Evidências necessárias**: para validação científica do futuro avaliador, protocolo versionado e anotações humanas independentes ou adjudicadas para treinamento e avaliação científica, feitas por pessoas com competência apropriada em Libras e no domínio, com exemplos positivos/negativos/mistos, timestamps, proveniência e conjunto de avaliação não visto. Separadamente, o produto futuro poderá usar predições automáticas por vídeo novo; cada predição deve identificar modelo/versão, confiança/abstenção e evidência determinística associada. Incerteza acima das condições empiricamente validadas pode encaminhar para revisão humana; não se exige avaliação manual de cada vídeo novo por princípio. Para tradução: vídeo contínuo linguisticamente relevante, alvo em português e alinhamento/proveniência verificados.
- **Evidência disponível das Etapas 1/2**: Stage 1/2 demonstram inventário técnico e descrições de classes/sinalizadores, mas não incluem anotação validada de atividade, identidade linguística, intervalos, domínio, targets alinhados ou validade de tradução gloss-free.
- **Lacunas**: atividade pode ser gesto, mímica ou outra língua; idioma pode ser desconhecido; rótulo lexical isolado não demonstra sentença contínua; não há nesta etapa anotação humana de conteúdo nem target português alinhado avaliado.
- **Limitações**: detecção de atividade não identifica a língua; identificação de Libras não prova conteúdo dentro do domínio nem adequação à tradução gloss-free; predição automática não é referência científica; rótulos humanos de referência validam o avaliador, mas não precisam ser produzidos para cada inferência futura. Calibração, abstenção, erros, segmentação e generalização precisam de validação independente antes de delimitar decisões automatizadas.
- **Critérios candidatos**: permitir `UNKNOWN`, `REVIEW` e `INSUFFICIENT EVIDENCE`; manter evidência por intervalo; separar (1) atividade de sinalização, (2) identificação de Libras e (3) adequação para tradução gloss-free. Distinguir anotação humana de referência, predição do modelo avaliador, evidência determinística (p.ex., integridade, metadados e associação explícita de alvo), decisão automatizada conforme protocolo validado e encaminhamento humano de incerteza. Só automatizar dentro dos limites demonstrados em avaliação experimental. Não definir proporções, threshold ou decisão de dataset.

### 7. Leakage readiness

- **Definição operacional**: disponibilidade de informação e de um plano auditável para reconhecer dependências entre unidades que possam atravessar partições futuras e invalidar o estimando declarado.
- **Pergunta científica**: quais relações entre vídeo, repetição, sinalizador, classe, origem, sessão e versão podem fazer o conjunto de avaliação deixar de ser independente para a generalização pretendida?
- **Finalidade aplicável**: reconhecimento e tradução avaliados em dados particionados; necessidade de isolamento de sinalizadores depende de estimando (sinalizadores conhecidos ou novos), e sentenças/vídeos podem exigir grupos próprios.
- **Métricas candidatas**: incidência de IDs repetidos/agrupamentos conhecidos; pares exatos/quase duplicados sob método a validar; proporção de unidades com agrupamento desconhecido; auditoria de overlap de conteúdo e target. Threshold de similaridade não estabelecido.
- **Evidências necessárias**: chaves de unidade/sinalizador/sessão/origem/versão, algoritmo auditável para duplicatas e protocolo de generalização explicitado.
- **Evidência disponível das Etapas 1/2**: manifests documentam IDs e contagens de sinalizadores/classes; Stage 1 reporta unicidade/reconciliação de identificadores sob seu contrato; Stage 2 observa estruturas class–sinalizador. Isto não é auditoria de dependência visual entre vídeos.
- **Lacunas**: quase duplicatas visuais, sobreposição de sentenças/roteiros, origem de gravação e identidade cruzada entre corpora não foram auditadas como leakage de modelagem.
- **Limitações**: identificador ausente não prova independência; split aleatório pode não corresponder ao uso científico; esta definição não cria splits.
- **Critérios candidatos**: declarar dependências conhecidas/desconhecidas relativamente ao estimando; antes de qualquer split, revisar unidade/grupo e método de deduplicação; sem threshold de similaridade adotado.

### 8. Adequação à tarefa

- **Definição operacional**: compatibilidade semântica entre a finalidade de treinamento, a unidade de observação, o tipo de supervisão, a sequência linguística e o resultado esperado.
- **Pergunta científica**: os exemplos e anotações supervisionam a tarefa especificada ou apenas uma tarefa relacionada?
- **Finalidade aplicável**: separar representação visual, classificação de sinais isolados, reconhecimento contínuo de gloss/sinais, tradução contínua vídeo→português e fine-tuning multimodal.
- **Métricas candidatas**: contagem/proporção de exemplos com unidade e target definidos; cobertura de rótulos por tarefa; alinhamento vídeo–target com denominadores; evidência de sequência/segmentação. Não há score resumido.
- **Evidências necessárias**: definição operacional da tarefa/estimando, schema e inventário de annotations/targets, alinhamento e julgamento linguístico apropriado.
- **Evidência disponível das Etapas 1/2**: os manifests e closeouts caracterizam corpus de vídeos e rótulos; as evidências relatadas para V-LIBRASIL/MINDS-Libras sustentam registros de sinais/classe, não estabelecem corpus contínuo de tradução vídeo→português.
- **Lacunas**: inventário completo de anotações e targets por corpus e validação da unidade e significado dos labels para cada tarefa futura.
- **Limitações**: relação lexical não representa necessariamente sentença, ordem, morfologia ou significado discursivo; ausência de target num manifest não prova ausência em outras fontes ainda não inventariadas.
- **Critérios candidatos**: explicitar unidade e target por tarefa; declarar `NOT APPLICABLE` somente após inventário suficiente; mismatch comprovado pode ser considerado candidato a gate contextual, com escopo, fonte e checkpoint interno rastreados; interpretação linguística requer especialista.

### 9. Qualidade do alvo textual

- **Definição operacional**: qualidade e adequação linguística dos targets textuais pareados, considerando idioma, conteúdo, normalização, integridade e alinhamento à unidade de vídeo e à tarefa.
- **Pergunta científica**: targets verificados expressam adequadamente o conteúdo da unidade sinalizada no idioma e forma requeridos pelo estimando?
- **Finalidade aplicável**: tradução gloss-free vídeo→português e tarefas multimodais que usem texto; `NOT APPLICABLE` apenas quando inventário suficiente estabelecer que a tarefa corrente não usa target textual.
- **Métricas candidatas**: presença/cobertura, língua verificada, duplicatas, comprimento, consistência de normalização, alinhamento temporal/semântico e julgamento humano de adequação. Métricas automáticas de sobreposição são candidatas de avaliação, não ground truth isolado.
- **Evidências necessárias**: pares vídeo–texto versionados, idioma confirmado, regras de normalização, anotação/proveniência, alinhamento e avaliação humana cega ou adjudicada quando apropriado.
- **Evidência disponível das Etapas 1/2**: nenhuma evidência Stage 1/2 indicada nos closeouts citados demonstra inventário validado de sentença-alvo em português alinhada a vídeos contínuos.
- **Lacunas**: existência e cobertura de targets, língua, qualidade, procedência e alinhamento permanecem não estabelecidos para o escopo completo.
- **Limitações**: qualidade de texto não pode ser pontuada sem tarefa e referências adequadas; gloss não é automaticamente tradução portuguesa ou sentença natural.
- **Critérios candidatos**: (a) se o alvo está comprovadamente ausente em uma tarefa que exige tradução supervisionada, requisito não atendido (`FAIL`/`TASK MISMATCH` no contexto); (b) se a existência do alvo é desconhecida ou o inventário é incompleto, `INSUFFICIENT EVIDENCE`; (c) `NOT APPLICABLE` somente quando a tarefa comprovadamente não exige alvo textual. Ausência de tradução nunca aprova corpus destinado à tradução supervisionada.

### 10. Compatibilidade com modelo

- **Definição operacional**: correspondência documentada entre versão/perfil de modelo, representação de entrada, limites de processamento, objetivo de saída e o protocolo pretendido.
- **Pergunta científica**: o modelo versionado aceita tecnicamente a modalidade e o formato deste conjunto para a finalidade declarada, sem inferir desempenho?
- **Finalidade aplicável**: somente tarefas que selecionem arquitetura/perfil de modelo específico, incluindo fine-tuning multimodal.
- **Métricas candidatas**: matriz de requisitos atendidos/não documentados por versão, suporte à modalidade e compatibilidade de resolução/duração/sampling/contexto. Resultado é compatibilidade de especificação, não qualidade nem desempenho.
- **Evidências necessárias**: documentação técnica autoritativa, versionada e datada; inventário técnico do corpus; formato de entrada/saída e protocolo de treinamento/inferência pretendido.
- **Evidência disponível das Etapas 1/2**: metadados de vídeo existem; nenhum perfil de modelo foi fixado ou avaliado nesta formalização.
- **Lacunas**: requisitos versionados do modelo, versão selecionada e limites aplicáveis à tarefa; nenhuma inferência foi executada.
- **Limitações**: documentação pode não cobrir comportamento real; compatibilidade de formato não garante capacidade linguística, desempenho, licença adequada ou segurança de uso.
- **Critérios candidatos**: requisito só recebe status quando a documentação da versão e o atributo correspondente do corpus forem rastreáveis; lacuna fica `INSUFFICIENT EVIDENCE`; Qwen3-VL permanece exemplo de perfil possível, não método validado.

## Fundamentação científica e hipóteses metodológicas

As referências abaixo foram conferidas em registros/editoriais primários. Elas sustentam distinções e práticas nos contextos descritos pelos próprios trabalhos; não estabelecem thresholds universais nem validam readiness de V-LIBRASIL/MINDS-Libras. Toda extensão ao avaliador proposto é hipótese metodológica.

1. **Amanda Duarte, Shruti Palaskar, Lucas Ventura, Deepti Ghadiyaram, Kenneth DeHaan, Florian Metze, Jordi Torres & Xavier Giro-i-Nieto (2021), “How2Sign: A Large-Scale Multimodal Dataset for Continuous American Sign Language”**, CVPR, pp. 2735–2744, DOI `10.1109/CVPR46437.2021.00276`. Descreve recurso contínuo em ASL com modalidades e sentenças associadas; pertinência: exemplo de estrutura de dado para tradução contínua, sem transferência de métrica para Libras. [CVF Open Access](https://openaccess.thecvf.com/content/CVPR2021/html/Duarte_How2Sign_A_Large-Scale_Multimodal_Dataset_for_Continuous_American_Sign_Language_CVPR_2021_paper.html).
2. **Dongxu Li, Cristian Rodriguez Opazo, Xin Yu & Hongdong Li (2020), “Word-level Deep Sign Language Recognition from Video: A New Large-scale Dataset and Methods Comparison”**, WACV, pp. 1459–1469, DOI `10.1109/WACV45572.2020.9093512`. WLASL aborda reconhecimento ASL em nível de palavra; pertinência: contraste de tarefa lexical isolada com tradução sentencial, não benchmark equivalente para Libras. [CVF Open Access PDF](https://openaccess.thecvf.com/content_WACV_2020/papers/Li_Word-level_Deep_Sign_Language_Recognition_from_Video_A_New_Large-scale_Dataset_and_Methods_Comparison_WACV_2020_paper.pdf).
3. **Necati Cihan Camgöz, Oscar Koller, Simon Hadfield & Richard Bowden (2020), “Sign Language Transformers: Joint End-to-End Sign Language Recognition and Translation”**, CVPR, pp. 10023–10033, DOI `10.1109/CVPR42600.2020.01004`. O trabalho relaciona reconhecimento contínuo e tradução no modelo, com supervisão de gloss; pertinência: explicita objetivos/saídas distintos e não deve ser chamado de gloss-free. [CVF Open Access](https://openaccess.thecvf.com/content_CVPR_2020/html/Camgoz_Sign_Language_Transformers_Joint_End-to-End_Sign_Language_Recognition_and_Translation_CVPR_2020_paper.html).
4. **Kezhou Lin, Xiaohan Wang, Linchao Zhu, Ke Sun, Bang Zhang & Yi Yang (2023), “Gloss-Free End-to-End Sign Language Translation”**, ACL 2023, pp. 12904–12916, DOI `10.18653/v1/2023.acl-long.722`. Estuda tradução sem anotações de gloss e utiliza informação semântica derivada do texto como representação intermediária fraca; portanto, gloss-free não significa sem alvo textual. [ACL Anthology](https://aclanthology.org/2023.acl-long.722/).
5. **Keren Artiaga, Sabyasachi Kamila, Haithem Afli, Conor Lynch & Mohammed Hasanuzzaman (2025), “Rethinking Sign Language Translation: The Impact of Signer Dependence on Model Evaluation”**, Findings of EMNLP 2025, pp. 18379–18391, DOI `10.18653/v1/2025.findings-emnlp.997`. Analisa dependência de sinalizador e sobreposição de sentenças em modelos/corpora específicos; pertinência: justifica explicitar estimando e generalização, sem transportar resultados nem impor split aos datasets atuais. [ACL Anthology](https://aclanthology.org/2025.findings-emnlp.997/).
6. **Timnit Gebru, Jamie Morgenstern, Briana Vecchione, Jennifer Wortman Vaughan, Hanna Wallach, Hal Daumé III & Kate Crawford (2021), “Datasheets for Datasets”**, Communications of the ACM 64(12), pp. 86–92, DOI `10.1145/3458723`. Pertinência: documentação de composição, coleta, uso e limites; não constitui escala de readiness. [ACM DOI](https://doi.org/10.1145/3458723).
7. **Ailton José Rodrigues (2021), “V-LIBRASIL: uma base de dados com sinais na língua brasileira de sinais (Libras)”**, dissertação de mestrado, UFPE (nenhum DOI identificado). Fonte primária sobre o recurso e sua finalidade declarada; não substitui a evidência documental Stage 1/2 nem prova adequação para tradução contínua. [Registro BDTD/UFPE](https://bdtd.ibict.br/vufind/Record/UFPE_31d9fe04d736d94a77ba46882449f348?print=1). **Rodrigues & Zanchettin (2024)**, “V-Librasil - A New Dataset with Signs in Brazilian Sign Language (Libras)”, IEEE DataPort, DOI `10.21227/V589-HN68`: registro de artefato de dataset, não artigo revisado por pares. [IEEE DataPort DOI](https://doi.org/10.21227/V589-HN68).
8. **Tamires Martins Rezende, Sílvia Grasiella Moreira Almeida & Frederico Gadelha Guimarães (2021), “Development and validation of a Brazilian sign language database for human gesture recognition”**, Neural Computing & Applications 33(16), pp. 10449–10467, DOI `10.1007/s00521-021-05802-4`. Artigo sobre a base MINDS-Libras e reconhecimento de gestos/sinais isolados conforme o escopo publicado; não validar tradução contínua. A contagem publicada no artigo não substitui a população local de 800 vídeos registrada nos manifests Stage 1/2. [Springer DOI](https://doi.org/10.1007/s00521-021-05802-4).
9. **Mark Borg & Kenneth P. Camilleri (2019), “Sign language detection ‘in the wild’ with recurrent neural networks”**, ICASSP, pp. 1637–1641, DOI `10.1109/ICASSP.2019.8683257`. Pertinência: detecção de presença/atividade em vídeo não equivale a identificação da língua nem adequação para tradução. [University of Malta repository](https://www.um.edu.mt/library/oar/handle/123456789/144073).

10. **Tongfeng Sun, Shifei Ding & Wei Chen (2021), “Blind video quality assessment based on multilevel video perception”**, Signal Processing: Image Communication, article 116485, DOI `10.1016/j.image.2021.116485`. Propõe avaliação no-reference de qualidade de vídeo com estatísticas de cenas naturais, movimento e correlação temporal, comparada a avaliações perceptuais em seu contexto experimental. Relevância: sustenta que qualidade perceptual e temporal exigem validação própria; o modelo/artigo não fornece thresholds para vídeo de Libras nem métricas específicas de visibilidade de mãos. [ScienceDirect / DOI](https://doi.org/10.1016/j.image.2021.116485).
11. **Oğulcan Özdemir, İnci M. Baytaş & Lale Akarun (2023), “Multi-cue temporal modeling for skeleton-based sign language recognition”**, Frontiers in Neuroscience 17:1148191, DOI `10.3389/fnins.2023.1148191`. Avalia reconhecimento isolado em benchmarks de língua de sinais turca e relata contribuição de pistas manuais e não-manuais (corpo, mãos e face). Relevância: apoia separar visibilidade dessas regiões e contexto temporal; não transfere desempenho ou critérios de validade a Libras ou tradução contínua. [Frontiers, artigo primário](https://www.frontiersin.org/journals/neuroscience/articles/10.3389/fnins.2023.1148191/full).
12. **Nguyen Son Dinh, Tuan Dung Nguyen, Duc Tri Tran, Nguyen Dang Huy Pham, Thuan Hieu Tran, Ngoc Anh Tong, Quang Huy Hoang & Phi Le Nguyen (2025), “Sign Language Recognition: A Large-Scale Multi-View Dataset and Comprehensive Evaluation”**, WACV 2025, DOI `10.1109/WACV61041.2025.00766`. O estudo trabalha com reconhecimento lexical de língua de sinais vietnamita, anotações/splits por sinalizador e avaliação de visões múltiplas. Relevância: demonstra que protocolo de captura/visão e unidade lexical afetam estudos naquele corpus; é evidência específica da língua e do desenho avaliados, não uma prescrição para Libras. [CVF Open Access, artigo primário](https://openaccess.thecvf.com/content/WACV2025/papers/Dinh_Sign_Language_Recognition_A_Large-Scale_Multi-View_Dataset_and_Comprehensive_Evaluation_WACV_2025_paper.pdf).
### Evidência vs. hipótese

- **Evidência científica publicada**: as fontes acima descrevem desenhos e diferenças de tarefas em datasets/estudos específicos. Não validam as definições como preditoras de sucesso de treinamento para estes corpora.
- **Evidência documental local**: os closeouts Stage 1/2 registram integridade/proveniência e características técnicas/descritivas segundo seus próprios escopos; não registram juízo linguístico ou de tradução.
- **Hipótese metodológica nesta matriz**: métricas candidatas, usos por finalidade e critérios candidatos são propostas para revisão. Nenhuma delas tem threshold, peso, combinação ou gate validado.

## Resultado da revisão humana e correções condicionais

Em 2026-12-06, a revisão humana aprovou a estrutura da Parte 1 condicionada às correções listadas pelo usuário. As correções foram incorporadas nesta matriz, no contrato e na especificação: separação entre propriedades técnicas/perceptuais/linguísticas; avaliação automática limitada à validade experimental e revisão humana em incerteza; métricas candidatas de erros, calibração, abstenção, aceitação indevida, segmentação e generalização; semântica explícita dos estados de alvo textual; referências bibliográficas corrigidas e conferidas. Esta aprovação documental não valida cientificamente esses candidatos nem aprova thresholds ou decisões.

## Questões que permanecem para validação científica futura

1. Definir protocolo, classes e competência dos anotadores para referência humana de atividade, identidade Libras, domínio e intervalos.
2. Especificar e validar operacionalmente medidas de nitidez, desfoque, iluminação, enquadramento, oclusão, visibilidade e continuidade visual.
3. Estimar desempenho, calibração, abstenção, falsos positivos/falsos negativos, aceitação indevida e generalização em vídeos não vistos antes de automatizar decisões.
4. Inventariar fontes de alvos por escopo suficiente antes de classificar a dimensão textual.
5. Definir métricas, denominadores e gates a partir de evidência; nenhum threshold/peso está aprovado.

## Referências locais das Etapas 1 e 2

- `artifacts/reports/executions/v-librasil-stage1_20261028T234556Z.md` — validação local V-LIBRASIL; closeout reporta revisão humana ainda pendente para a decisão global Stage 1.
- `artifacts/reports/executions/minds-libras-raw_20261025_193252.md` — resumo de execução/validação local MINDS-Libras.
- `artifacts/reports/executions/stage2-eda-documentation-closeout-2026-11-17.md` — síntese e limites da etapa descritiva; aprovação humana do closeout em 2026-11-17.
- `app/data/processed/metadata-validation/` e `app/data/processed/eda/` são caminhos das fontes técnicas locais; para a Parte 2 foram consultados somente os closeouts rastreados, sem abrir dados brutos, reler artefatos canônicos ignorados ou recalcular resultados.

## Perfil tecnológico consultado para la Parte 6

- **QwenLM (2025), “Qwen3-VL Technical Report”**, arXiv:2511.21631, DOI `10.48550/arXiv.2511.21631`. Relatório técnico do fornecedor, não tratado como validação independente nem como evidência de desempenho em Libras. A descrição da modalidade/vídeo só informa escopo técnico geral. [arXiv primário](https://arxiv.org/abs/2511.21631).
- **Qwen/Qwen3-VL-8B-Instruct**, revisão `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`, metadados do checkpoint indicam Apache-2.0; a identidade e a licença são propriedades do modelo, não dos datasets. [Model card e revisão fixada](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b).
- **QwenLM/Qwen3-VL README**, documentação de processamento de vídeo, amostragem e backends. Repositório upstream consultado em 2026-12-06. [README primário](https://github.com/QwenLM/Qwen3-VL/blob/main/README.md).

Essas fontes são documentação técnica primária; não são artigos revisados por pares que validem o modelo para Libras. Compatibilidade linguística e operacional local permanecem `INSUFFICIENT EVIDENCE`.

