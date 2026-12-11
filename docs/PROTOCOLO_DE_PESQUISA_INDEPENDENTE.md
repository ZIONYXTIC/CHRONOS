# CHRONOS — Protocolo de Exploração Científica Independente
**Adotado:** 2026-12-11  
**Natureza:** orientação metodológica; **não** é relatório de simulação, prova ou descoberta física.

## Princípio
Priorizar hipóteses originais, caminhos próprios, experimentos numéricos reproduzíveis e soluções que transcendam o repertório já explorado. O insucesso de uma configuração específica não elimina automaticamente todas as configurações alternativas.

A literatura externa é consultada como **conhecimento, comparação, referência de conceitos, validação e contraste** — não como roteiro obrigatório, limite à criatividade ou argumento de autoridade. Teoremas, resultados experimentais e identidades matemáticas bem estabelecidos devem ser respeitados nas suas condições de validade; se uma hipótese desafiar um resultado, explicitar exatamente qual premissa é modificada e qual previsão testável resultaria. Não apresentar mera discordância como evidência.

## Procedimento de cada rodada
1. **Pergunta original.** Registrar pelo menos uma hipótese própria com mecanismo explícito, novidade frente às nossas rodadas e condições de contorno.
2. **Construção.** Derivar equações ou algoritmo sem copiar conclusões; explicitar unidades, assinatura métrica, coordenadas, parâmetros, hipóteses de campo e domínio de validade.
3. **Varredura.** Amostrar cenários variados incluindo controles positivos/negativos e limites assintóticos; preferir cálculos computacionais reproduzíveis, sem inventar execuções.
4. **Validação independente.** Conferir conservação, NEC/ANEC quando aplicável, equações de Einstein/teoria escolhida, limites quânticos aplicáveis, causalidade global e convergência; reportar o que não pôde ser verificado.
5. **Falsificação delimitada.** Um resultado negativo elimina somente a hipótese e a região de parâmetros realmente testadas; um resultado favorável não prova realizabilidade física.
6. **Rastreabilidade.** Arquivos novos imutáveis em `research/runs/` com JSON e MD, código reprodutível, fontes DOI/URL, data real da execução, versionamento e atualizações em `FINDINGS.md`, `HYPOTHESES.md`, `REFERENCES.md`. Se não houver acesso de escrita, identificar explicitamente como não publicado.
7. **Classificação de evidência.** Separar derivação matemática, teste numérico, simulação gravitacional autoconsistente, observação física e demonstração de curva temporal fechada. Nenhuma destas categorias é inferida automaticamente da anterior.

## Rotas de exploração paralelas (sem pré-aprovação de viabilidade)
- **Geometrias candidatas:** procurar métricas regulares, alternativas de topologia e condições de junção; testar se qualquer CTC é globalmente consistente, orientada no tempo e acessível.
- **Fontes de curvatura:** derivar distribuições de tensão/energia incluindo anisotropia, campos clássicos e acoplamentos modificados; não confundir uma fonte formal com matéria realizável.
- **Dinâmica e estabilidade:** integrar perturbações gravitacionais/materiais com condições iniciais, controle de convergência e conservação.
- **Setor quântico:** distinguir efeitos semiclassicos calculados de meras analogias ou desigualdades substitutas; avaliar retroação e fronteiras de validade.
- **Prototipagem:** criar analogias, sensores e experimentos de bancada para fenômenos mensuráveis, sem apresentar óptica ou magnetismo de laboratório como viagem temporal.

## Regras contra vieses
- Não descartar um caminho apenas porque outra equipe encontrou um obstáculo em modelo diferente.
- Não escolher apenas valores que confirmam a hipótese; registrar cenários contraditórios.
- Não confundir "matematicamente permitido em extensão idealizada" com "fabricável, estável, alcançável".
- Não repetir varreduras anteriores sem nova pergunta ou novo observável.
- Não inflar a novidade: se a ideia for análoga a modelo já publicado, reconhecê-lo na discussão posterior à formulação.
- Não afirmar que impossibilidades físicas conhecidas foram superadas sem identificação e demonstração do pressuposto anteriormente ausente.

## Indicadores de qualidade
Cada rodada declara: hipótese; alterações em relação às rodadas anteriores; número e natureza dos testes realmente executados; maior resíduo ou medida de erro relevante; resultados refutadores; limites não avaliados; próximo experimento de maior poder discriminativo.

## Observação
A expressão "o impossível é apenas uma palavra grande" orienta a perseverança criativa. Ela não substitui evidências, equações nem verificações experimentais.
