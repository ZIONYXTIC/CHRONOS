# CHRONOS LAB-01 — Protótipo de bancada em escala de maquete
**Estado:** projeto técnico de maquete planejada, **não construída ou medida**. Versão inicial 2026-11-11.

## Objetivo e limites
Construir um demonstrador físico seguro de (1) refração da luz como **analogia** para lente gravitacional, (2) detecção de campo magnético real e (3) visualização de dilatação temporal calculada em software. Nenhuma dessas três partes dobra mensuravelmente o espaço-tempo ou produz viagem temporal. A maquete não é uma máquina do tempo em miniatura; a gravitação não pode ser reduzida de escala dessa maneira.

## Disposição proposta
Base 40×30 cm em MDF ou acrílico:
- Zona A, 15×20 cm: fonte LED difusa, lente acrílica plástica e anteparo/câmera para registrar deflexão óptica por refração. Uma lente esférica comum demonstra **refração**, não garante reproduzir arcos/anéis de lente gravitacional. Para anéis, exige-se lente específica de laboratório.
- Zona B, 10×20 cm: ESP32 a 5 V por USB, sensor Hall de campo magnético de baixa intensidade (faixa e calibração compatíveis), pequeno ímã educacional, indicação no OLED.
- Zona C: tela ou notebook exibindo `B, u_B, 8πGu_B/c⁴` do sensor, e sliders independentes de relatividade. A velocidade do tempo exibida é **simulada**, sem relógios realmente desacelerados.

## Materiais não especificados por marca
Base 40×30 cm; LED difuso de baixa tensão; lente plástica/acrílica e suportes; tela branca; microcontrolador ESP32; sensor Hall; display OLED opcional; resistores/fios; cabo USB/fonte 5 V; celular ou webcam para registrar o experimento; régua e suporte de fixação.

## Segurança
Usar apenas alimentação USB de 5 V e LED não laser, sem alta tensão, sem capacitores de grande energia, sem magnetos superfortes, sem bobinas de grande corrente, sem lasers potentes. Não construir sistemas de campo magnético de 1–10 T; estes valores foram calculados somente como referência teórica. Manter ímãs afastados de implantes médicos e eletrônicos sensíveis.

## Plano de teste e critérios de aceite
1. **Óptica:** fotografar anteparo com/sem lente na mesma montagem, medir deslocamento/distorsão e classificar como efeito de refração. Uma lente comum pode apenas alterar foco; qualquer afirmação de anel exige imagem e lente adequadas.
2. **Hall:** registrar média/erro em campo ambiente, aproximar ímã educacional de forma controlada, registrar o desvio e retirar para retornar ao valor-base. Conversão para tesla exige especificação/calibração do sensor.
3. **Software:** demonstrar para B=0.01 T u_B≈39.7887 J/m³; para 0.1 T u_B≈3978.87 J/m³; razão 100. Para β=0.8, γ=1.6666667 (movimento inercial idealizado).
4. **Relatório:** fotografias datadas, posição dos componentes, modelo do sensor, dados CSV/JSON, incerteza e falhas. Não confundir imagens, números simulados e alterações reais do tempo.

## Fases subsequentes
V1: integração Hall -> software; V2: painel de rastreabilidade e visualização óptica; V3: investigação de soluções Einstein–Maxwell em simulações (separada da maquete). Nenhuma etapa promete construir máquina do tempo.

## Referência de analogia óptica
Harvard Natural Sciences Lecture Demonstrations: https://sciencedemonstrations.fas.harvard.edu/presentations/gravitational-lens
