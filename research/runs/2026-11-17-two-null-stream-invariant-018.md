# CHRONOS 018 — Invariante local de duas correntes nulas
**Data:** 2026-11-17. **Classe:** álgebra exata + varredura numérica de tensor de energia-momento; **não é solução das equações dinâmicas de Einstein**. **Software:** Python 3.13.5 stdlib e recomputação independente ECMAScript V8.

## Motivação e distinção de 017
017 utilizou uma única corrente nula entrante em Vaidya carregada. 018 adiciona uma segunda corrente *local* e mede um invariante tensorial de interação. Não afirma ter integrado as equações duplo-nulas ou reproduzido inflação de massa.

## Modelo, contorno e causalidade
Assuma assinatura (-,+,+,+), dois vetores nulos futuros l e n, l·l=n·n=0, -l·n=b>0, e densidades não negativas x e y. T_ab=x l_a l_b+y n_a n_b. Logo **T_ab T^ab=2xyb²**. Este invariante é escalar sob mudança de coordenadas para um tensor físico fixo; variar b enquanto x,y permanecem fixos descreve **diferentes estados físicos**, não mera mudança de gauge. Fixar normalizações de l,n e perfis de fluxo é indispensável antes de interpretar b como blueshift físico.

A NEC é T_ab k^a k^b=x(l·k)²+y(n·k)²≥0 para qualquer k nulo. O valor mínimo zero na grade é limite inferior analítico, não uma otimização numérica. O tensor é local e não define métrica, condições de contorno globais, horizonte ou CTC.

## Resultados reproduzíveis
Grade x,y∈{0,10⁻⁶,10⁻⁴,10⁻²}, b∈{1,10,100,1000}: **64 configurações**. Para x=10⁻⁴, y=10⁻², b=100, o invariante vale 0,02; para x=y=0,01 e b=1000, vale 200. Quando qualquer fluxo zera, o invariante zera. **Cinco verificações** (64 casos, positividade, fluxo único, ponto 0,02 e escala quadrática) foram aprovadas na geração do registro; script Python também fornecido, sem afirmar que foi executado no GitHub.

## Limites físicos
A interação de duas correntes produz invariante de matéria não nulo, mas **não prova singularidade**, crescimento de massa de Misner–Sharp, instabilidade de horizonte, solução Einstein–Maxwell–escalar, ou proteção cronológica. Nenhum tensor quântico renormalizado ou desigualdade quântica em espaço curvo foi calculado. Kerr–Newman e Morris–Thorne permanecem geometrias distintas; o resultado local não constrói duas bocas temporalmente defasadas.

## Comparação, hipótese e próxima etapa
015: amplificação cinemática. 016: fundo RN exato, curvatura finita no horizonte interno. 017: uma corrente entrante com massa prescrita. **018: interação local de duas correntes com NEC satisfeita e invariante 2xyb²**, ainda sem retroação gravitacional. Próximo: implementar sistema esfericamente simétrico Einstein–Maxwell–campo escalar duplo-nulo com dados característicos consistentes, restrições e convergência de malha; calcular massa de Misner–Sharp e invariantes de curvatura antes de qualquer inferência sobre inflação de massa.

**Barreira principal:** estabelecer geometria global estável e regular, incluindo efeitos semiclássicos, capaz de suportar CTC fisicamente acessível; nenhum resultado aqui demonstra viagem ao passado.

## Referências
- Poisson & Israel (1989): https://doi.org/10.1103/PhysRevLett.63.1663
- Hawking (1992): https://doi.org/10.1103/PhysRevD.46.603
- Kay, Radzikowski & Wald (1997): https://doi.org/10.1007/s002200050042
