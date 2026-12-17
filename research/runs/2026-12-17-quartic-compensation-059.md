# CHRONOS 059 — 2026-12-17
DTC-13: compensação quartica fora do equador. Protocolo, escopo, README, hipóteses, índices e 057 MD/JSON consultados; listagem runs falhou, 058 não encontrado no caminho consultado.
## Método
G=c=R=1, assinatura -+++, phi periódico. Reutiliza algoritmo Ricci de 057 (não validação independente), acrescentando a psi o termo d*z^4*exp(-r²/P²-z²/Q²). Base p=[6,1,1,.5,2,2,.5] na ordem alpha,beta,gamma,U,S,V,H. Hipótese: melhorar pior NEC amostrada sem alterar Ricci equatorial. Todas derivadas até ordem 2 do termo são zero em z=0, logo Ricci e causalidade equatorial invariantes exatamente. Eixo regular, decaimento gaussiano, N positivo. CTC azimutal explícita quando g_phi_phi<0, orientada pelo sinal de A. Grade d=-2,-1,-.5,0,.5,1,2; P=.5,2; Q=.5,1; r=.5,1,2,4; z=0,.25,.5,1,2. 518 direções nulas por ponto, passos 1e-4 e 5e-5. NEC negativa se Rkk<-1e-5. Controle d=0 e invariância equatorial; não minimização certificada.
## Resultados
{
  "cases": 28,
  "ctc": 28,
  "negative": 28,
  "best": {
    "p": [
      6,
      1,
      1,
      0.5,
      2,
      2,
      0.5,
      2,
      2,
      0.5
    ],
    "min": -4.011470094435833
  },
  "base": -4.8614771151206,
  "maxDelta": 0.000001539816688378437,
  "equatorialDelta": 1.019525730505677e-8
}
Todos os candidatos têm testemunha negativa na grade. Quatro controles d=0 duplicados por desenho. Diferença entre passos não prova convergência. Não calculados ANEC, conservação numérica, estabilidade, fonte material, junções Morris–Thorne ou retroação. Sem evidência física. KRW (1997) exige horizonte de Cauchy compactamente gerado e campo escalar linear com estado Hadamard inicial; aplicabilidade não demonstrada aqui: https://arxiv.org/abs/gr-qc/9603012 ; https://doi.org/10.1007/s002200050042. Próximo: otimizar perfis de ordem 2 e 4 conjuntamente, com validação independente e domínio ampliado. Barreira: fonte material autoconsistente.
