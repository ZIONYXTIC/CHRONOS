# CHRONOS — Rodada 004: identificação temporal imposta entre bocas

**Data:** 2026-11-04. **Nível de evidência:** cálculo numérico em modelo de identificação temporal idealizado. **Não é uma métrica global resolvida.**

## Objetivo e novidade
A rodada 003 integrou trajetórias nulas numa garganta estática sem defasagem. Aqui é testada uma **perna exterior temporal** com velocidade subluminal e uma **identificação temporal imposta** entre bocas, diferenciando o critério nulo da possibilidade de um percurso temporal (timelike). Não é integração de geodésicas globais, nem prova de existência física da identificação.

## Modelo e condições
- Distância externa `L` (anos-luz), velocidade exterior `v=βc`, duração de travessia do túnel `τ_tunel` (anos), translação entre bocas `Δ` (anos).
- Tempo de retorno idealizado: `T_loop=L/β + τ_tunel − Δ` (anos, com `c=1` em anos-luz/ano).
- Critério para percurso timelike fechado **somente no quociente imposto**: `T_loop<0`, com `0<β<1`. A igualdade é fronteira degenerada neste esquema; o teste nulo `Δ>L+τ_tunel` é mais fraco e não assegura o percurso timelike para um β escolhido.
- As duas regiões exteriores, a travessia e a identificação temporal são pressupostas; não foram derivadas de uma solução global das equações de Einstein. Não se calcularam condições de junção de Israel, dinâmica das bocas, nem estrutura de causalidade do espaço-tempo completo.

## Grade e resultados
- `β=[0.5, 0.8, 0.99]`, `L=[0.1, 1.0, 5.0] anos-luz`, `Δ=[0.5, 2.0, 8.0, 12.0] anos`, `τ_tunel=[0.01, 0.1, 1.0] anos`.
- Total **108** casos; **70** com `T_loop<0` no modelo imposto; **38** sem.
- Exemplo: β=0.8, L=1 ano-luz, Δ=2 anos, τ_tunel=0.1 ano → T_loop=1/0.8+0.1−2 = **−0.65 ano** (somente identificação imposta).
- A NEC radial da geometria estática separada `Φ=0,b=r0²/r`, `r0=1m`, é **-9.63090777e+42 J/m³**; ela não valida a fonte para o quociente temporal.
- Verificações computacionais: 108 casos únicos, equivalência booleana entre desigualdade e sinal, exterior sempre subluminal; sem integração de EFE ou teste semiclássico.

## Classificação
**Achado matemático condicional**, não curva temporal fechada demonstrada em espaço-tempo físico, nem evidência experimental. O modelo não constrói uma métrica global suave e não demonstra orientação temporal consistente nos pontos de colagem. Nenhuma conclusão sobre estabilidade ou desigualdades quânticas pode ser extraída.

## Comparação
001: 27 desigualdades cinemáticas (21 positivas); 002: 16 geometrias estáticas com NEC radial negativa; 003: 12 integrações nulas em geometria estática sem CTC; 004: 108 percursos timelike **em quociente imposto**. Nenhuma rodada demonstrou uma CTC em uma solução global fisicamente admissível.

## Reproduzir
`python scripts/chronos004.py` a partir da raiz do repositório, com saída em diretório novo ou ID novo para não sobrescrever resultados. Os arquivos desta rodada são imutáveis.

## Próxima hipótese e barreira
Construir cartas locais e identificação suave, verificar junções (inclusive superfícies de colagem), causalidade global e se o tensor de energia-momento resultante admite fontes físicas. **Barreira principal:** existência e estabilidade de um espaço-tempo global consistente que suporte a defasagem sem violar restrições quânticas.

## Referências
- Morris, Thorne & Yurtsever (1988): https://doi.org/10.1103/PhysRevLett.61.1446
- Hawking (1992): https://doi.org/10.1103/PhysRevD.46.603
- Ford & Roman (1996): https://doi.org/10.1103/PhysRevD.53.5496
- Kay, Radzikowski & Wald (1997): https://doi.org/10.1007/s002200050042