# DTC-20 — Conformal peripheral compensation
Date: 2026-12-20. JavaScript V8 binary64. G=c=R=1.
Hypothesis: a conformal factor exp(2 b ((r²-r0²)²+z²)² exp(-((r²-r0²)²+z²))) can improve sampled NEC of DTC-19 candidate a=-2,d=2. It is positive, smooth in Cartesian coordinates, decays to unity, and its first and second derivatives vanish on the reference orbit. Thus causal cones and closed timelike curves are unchanged, as are local geodesic and linear stability equations, conditional on the original metric. No formation or accessibility demonstrated. Eight spatial points, 3280 angular evaluations per point per step (duplicates at poles), two steps. Angular sampling is not certified minimization. Results:

|b|minimum sampled|orbit|
|---|---|---|
|-1|-30.685002793280763|0.9244293996710049|
|-0.5|-11.027352203530782|0.924429399665814|
|-0.2|-4.566883766506029|0.9244293996586224|
|-0.1|-3.2046112509742226|0.9244293996768669|
|0|-3.181348944854747|0.924429399663771|
|0.1|-3.1582332629213843|0.9244293996655693|
|0.2|-3.1352635802754296|0.9244293996720128|
|0.5|-3.0672242580531317|0.9244293996656259|
|1|-3.994245703264827|0.924429399664374|

All negative witnesses refute NEC for the respective sampled configurations only. Reuses DTC-19 finite difference Ricci implementation; no independent tensor or flat control, ANEC, semiclassical backreaction or Morris–Thorne matching. Hawking https://doi.org/10.1103/PhysRevD.46.603 and Kay et al. https://arxiv.org/abs/gr-qc/9603012 apply under specific Cauchy horizon assumptions not established here. Next: independent Ricci implementation and angular minimization, then optimize multiple peripheral modes. No experimental evidence.
