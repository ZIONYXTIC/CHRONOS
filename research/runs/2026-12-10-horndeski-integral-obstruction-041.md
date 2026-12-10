# CHRONOS 041 — 2026-12-10 — Obstrução integral Horndeski
Escopo, README, hipóteses, índices e diretório runs consultados. Última rodada indexada: 037; 040 relatada na conversa, não confirmada no repositório.
## Método
Evseev e Melichev, equações 28–30: com y=1/Q, a condição necessária de estabilidade implica y(r')-y(r)> (1/2) integral_r^r' F(s) ds. Se F>=f>0, y inicial negativo deve atingir zero (ou perder regularidade antes) no sentido crescente em distância inferior ou igual a 2|y0|/f; para y inicial positivo, no sentido decrescente. Zero de y implica Q divergente se a parametrização for válida. O teorema publicado trata gargantas estáticas esféricas assintoticamente planas em Horndeski; não interpretar singularidade de variável isolada como singularidade física sem verificar gauge. A cota é condicional, não uma integração das equações de campo.
## Cálculo
JavaScript V8, precisão dupla, coordenada e coeficientes normalizados abstratamente. 16 pares f,y0; cotas 1–80. f=0.1,0.5,1,2 e |y0|=1,4 produzem respectivamente cotas (20,80),(4,16),(2,8),(1,4). Ambos os sinais testados. Código: for(const F of [0.1,0.5,1,2]) for(const y0 of [-4,-1,1,4]) console.log({F,y0,direction:y0<0?1:-1,bound:2*Math.abs(y0)/F});
## Interpretação
Revisão bibliográfica e cálculo algébrico, não simulação gravitacional. A restrição estende a discussão conforme da rodada 040 (relatada, não versionada). NEC material não calculada; em gravidade modificada não confundir tensor efetivo com matéria. Condições de contorno: dois extremos regulares, integral divergente em ambos; a grade usa limite inferior constante. Não foram calculados espectro completo, velocidades, tensor quântico renormalizado, junção temporal ou CTC. Nenhuma evidência experimental. Beyond Horndeski não está excluída por este argumento; artigo 1812.07022 apresenta condições parciais de estabilidade, não prova completa.
## Próximo
Selecionar ação beyond Horndeski explícita, verificar equações de fundo e setores de perturbação, incluindo monopolo, dipolo e modos angulares. Barreira: estabilidade global e controle de acoplamento forte antes de qualquer identificação temporal.
## Referências consultadas (2026-12-10)
https://doi.org/10.1103/PhysRevD.97.124040
https://doi.org/10.3390/universe5020052
https://arxiv.org/abs/1812.07022
