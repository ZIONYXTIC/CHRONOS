# CHRONOS 047 — DTC-05: base espacial conforme localizada
Data: 2026-12-12. Evidência: derivação matemática local e varredura algébrica V8 double; não é evolução dinâmica.
Hipótese: curvatura espacial conforme pode compensar a NEC no ponto crítico de DTC-04 sem remover CTC.
Em G=c=R=1, ds²=−(dt−A dφ)²+exp(2ψ)(dr²+r²dφ²+dz²), A=αr² exp(−r²−z²/λ²), ψ=β exp(−r²−z²/λ²), λ=L/R. Eixo regular em cartesiano, decaimento espacial, assinatura lorentziana, ∂t temporal unitário. Círculos com |A|/(r exp ψ)>1 são CTC orientadas pelo sinal de dφ; varredura equatorial fornece testemunha, não máximo global. 
No ponto (1,0), F=d(A dφ)=0. Ricci temporal diagonal é zero; Ricci espacial coincide com Ricci da base h. Para h=e^{2ψ}δ em 3 dimensões, Ric_h=−Hessψ+dψ⊗dψ−δ(Δψ+|∇ψ|²). Ricci misto tem módulo metade da divergência de F, que nesse ponto escala e^(−3ψ) em referencial ortonormal, pois F=0. Com p=β/e, contrações nulas normalizadas 8πR²Tkk nas direções radial, axial e mínimo das duas azimutais:
rad=e^(−2p)(−2+2/λ²)p;
ax=e^(−2p)(4p/λ²−4p²);
az=e^(−2p)[(2+2/λ²)p−4p²]−e^(−3p)|α|(4+2/λ²)/e.
β=0 recupera 046. β<0 implica ax<0. β>0 e λ>1 implica rad<0. Para λ≤1 e β>0 não há conclusão universal por este teste. Não negatividade das três direções não garante NEC completa.
Grade α=0,1,3,6,12; β=−3,−1,0,1,3; λ=.5,1,2. 75 configurações, 6000 pontos equatoriais por configuração, 39 testemunhas CTC, 39 com violação direcional no ponto, 0 sem violação nas três direções no ponto. Código e dados no JSON. Não foi calculado erro de discretização ou validação tensorial independente; não há prova de NEC global, estabilidade, ANEC, tensor quântico renormalizado, formação causal ou fonte material. Bianchi garante conservação formal do tensor efetivo. Originalidade bibliográfica não verificada. Referências de contexto já cadastradas, não relidas: https://doi.org/10.1103/PhysRevD.46.603 ; https://doi.org/10.1007/s002200050042.
Próximo: testar NEC completa fora do ponto, incluindo caudas e direções mistas, para candidatos sobreviventes. Barreira: fonte física estável e formação a partir de dados causais.
