# CHRONOS 057 — 2026-12-16
Hipótese DTC-11: escalas independentes de lapse e conformal podem preservar CTC sem testemunha NEC negativa. Protocolo, escopo, README, hipóteses e índices consultados; listagem runs falhou. Comparação: 056 usou escalas iguais e seis direções.
## Método
G=c=R=1, assinatura -+++, coordenadas (t,r,z,phi), phi periódico. ds²=-N²(dt-A dphi)²+B(dr²+dz²+r²dphi²), A=alpha r² exp(-r²-z²), N=exp(gamma exp(-r²/U²-z²/V²)), B=exp(2 beta exp(-r²/S²-z²/H²)). Parâmetros p=[alpha,beta,gamma,U,S,V,H]. Eixo regular por A=O(r²), perfis pares, N positivo; decaimento gaussiano assintoticamente plano. CTC explícita a t,r,z fixos quando g_phi_phi<0, orientação escolhida pelo sinal de A. Ricci por diferenças centrais de Christoffel, passos 1e-4 e 5e-5; 512 direções Fibonacci e seis eixos, k=(1/N+A*w/(r sqrt(B)),x/sqrt(B),y/sqrt(B),w/(r sqrt(B))). NEC equivale a Rkk>=0 em Einstein clássico. Não é minimização certificada. Limiar de diagnóstico -1e-5.
## Resultados
{
  "cases": 54,
  "ctc": 30,
  "negative": 30,
  "mixedOnly": 0,
  "maxDelta": 0.00021517531104109366,
  "flat": 2.16761044669056e-8,
  "best": {
    "p": [
      6,
      1,
      1,
      0.5,
      2,
      2,
      0.5
    ],
    "min": -4.8614771151206,
    "axis": -4.8614771151206
  }
}
Dados e código JS V8 no JSON. Controle plano e diferença entre passos reportados; não prova convergência formal. Não foi calculada ANEC, estabilidade, fonte material, retroação ou junção temporal Morris–Thorne. Identidade de Bianchi formal não equivale a teste numérico de conservação. Sem evidência experimental. Próximo: otimização angular certificada e perfis não gaussianos; barreira: fonte autoconsistente. Referências de contexto já cadastradas, não relidas: https://doi.org/10.1103/PhysRevD.46.603 ; https://doi.org/10.1007/s002200050042 ; https://doi.org/10.1103/PhysRevD.53.5496 .
