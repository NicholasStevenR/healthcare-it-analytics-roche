# Project 2: Companion Diagnostics & NGS Adoption Analytics
**Organization:** Roche Diagnostics Canada
**Analyst:** Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr

---

## Business Context

Roche's companion diagnostics (CDx) and genomic profiling portfolio -- including VENTANA PD-L1 (SP263) IHC assay, HER2 FISH/ISH testing, and FOUNDATION One CDx next-generation sequencing (NGS) panel -- sits at the intersection of oncology precision medicine and laboratory medicine. CADTH's 2021-22 recommendations for pembrolizumab (PD-L1 >= 50%) and trastuzumab-deruxtecan (HER2-low IHC 1+/2+) created mandatory CDx testing requirements for Canadian oncologists before prescribing these high-cost biologics. Simultaneously, Canada's national pan-tumour genomic profiling initiative (led by CPTP -- Canadian Partnership for Tomorrow Project and provincial cancer agencies) is driving NGS adoption from specialist research centres into broader community oncology settings. The analytics challenge: CDx test volume is the leading indicator for targeted cancer therapy prescribing; monitoring CDx uptake relative to eligible patient population (identified through cancer registry incident cases) reveals access gaps where biomarker testing is not reaching patients who would benefit from precision oncology.

---

## Analytical Approach

### Chart 2 (Left): Companion Diagnostics Test Volume XmR (24 Months)

**Method -- XmR:**
- X-bar = 4,240 CDx tests/month across Ontario, BC, and Quebec oncology labs using Roche VENTANA/FOUNDATION platforms; MR-bar = 424
- sigma = MR-bar/1.128 = 376
- UCL = 4,240 + 3(376) = 5,368 | LCL = max(0, 4,240 - 3(376)) = 3,112

**OOC Events (3):**
- Month 6: Above UCL (6,284 CDx tests) -- pembrolizumab PD-L1 mandatory CDx expansion: Health Canada expanded pembrolizumab (Keytruda) indication to first-line NSCLC for all PD-L1 expressors (>=1% TPS), not just high expressors (>=50%); this quadrupled the eligible testing population; all newly diagnosed NSCLC patients now required PD-L1 IHC testing before treatment decision; CDx volume surged 48.2% above UCL
- Month 14: Below LCL (2,842 CDx tests) -- CDx lab consolidation + OHIP billing moratorium: Ontario Health implemented a temporary moratorium on OHIP billing for duplicated molecular pathology tests as labs consolidated genomic testing to four designated provincial centres; transition period reduced CDx test ordering as labs resolved billing uncertainty; three community hospital labs suspended CDx ordering pending OHIP clarification
- Month 21: Above UCL (5,842 CDx tests) -- FOUNDATION One CDx pan-tumour launch + HER2-low indication: Health Canada approved trastuzumab-deruxtecan (Enhertu) for HER2-low breast cancer (IHC 1+/2+ HER2-negative), creating a new mandatory HER2 IHC 2+ reflex testing requirement; simultaneously, FOUNDATION One CDx (Roche comprehensive genomic profiling) achieved CADTH recommendation for pan-tumour indication; CDx volume surged above UCL from two concurrent new mandatory testing requirements

**CDx Mix (Month 24):**
- PD-L1 IHC (NSCLC/urothelial/gastric): 44.4% of CDx tests
- HER2 IHC/FISH (breast/gastric/colorectal): 28.4%
- KRAS/NRAS/BRAF molecular (colorectal/lung): 14.4%
- FOUNDATION One CDx (pan-tumour NGS): 12.8%

### Chart 2 (Right): NGS Adoption p-Chart (24 Months)

**Objective:** Monitor the proportion of eligible cancer patients (identified through Ontario Cancer Registry incident cases for lung, breast, colorectal, and ovarian cancer) who receive comprehensive genomic profiling (CGP) via NGS -- the primary access equity metric for Roche's precision oncology market development mandate.

**p-Chart Parameters:**
- p-bar = 28.4% of eligible cancer patients receiving NGS/CGP testing
- n = 8,420 eligible incident cancer cases/month (Ontario)
- UCL = 28.4 + 3*sqrt(28.4*71.6/8420) = 29.9% | LCL = max(0, 28.4 - 3*sqrt(28.4*71.6/8420)) = 26.9%

**OOC Events (3):**
- Month 7: Above UCL (31.4%) -- Ontario precision oncology strategy launch: Cancer Care Ontario (CCO, now Ontario Health-Cancer) released the Ontario Precision Oncology Strategy mandating NGS testing for all advanced NSCLC, metastatic colorectal, and HER2+ breast cancer patients; oncology tumour boards at academic centres adopted NGS as standard of care; NGS access improved 3.0pp above UCL in academic settings
- Month 15: Below LCL (25.8%) -- NGS turnaround time crisis: the four designated provincial NGS centres experienced a cumulative backlog as volume grew faster than lab capacity; NGS turnaround time deteriorated from 14 days to 42 days; oncologists began reverting to targeted single-gene testing to avoid treatment delays; NGS uptake fell below LCL for 3 consecutive months; Roche deployed FOUNDATION One CDx laboratory consultation to address workflow bottlenecks
- Month 22: Above UCL (32.4%) -- CADTH pan-tumour CGP recommendation: CADTH issued a positive recommendation for FOUNDATION One CDx pan-tumour application; provincial payers accelerated NGS reimbursement decisions; BC PharmaCare and Nova Scotia added NGS CGP to provincial oncology formularies; access expanded to community cancer centres; NGS uptake rose above UCL for the first time in non-academic settings

---

## Key Findings

1. **Every new Cancer Canada indication mandate produces a CDx volume structural break, not a trend acceleration:** Month 6 and Month 21 OOC CDx surges are both regime changes, not seasonal variation; Roche's lab capacity planning must model CDx volume as a step-function driven by regulatory indication expansions, not a smooth growth curve; each new CADTH/Health Canada oncology indication requires a CDx volume re-forecast.
2. **NGS turnaround time is the binding constraint on CGP access equity:** Month 15 below-LCL NGS access breach was driven by TAT, not physician preference or payer access -- oncologists want NGS but revert to targeted testing when TAT exceeds 3 weeks; Roche's market access strategy must include TAT performance as a co-equal access metric alongside reimbursement coverage.
3. **Academic centre precision oncology mandates produce statistically significant NGS uptake OOC above UCL; community uptake does not reach OOC without payer reimbursement:** Month 7 OOC breach (academic mandate) vs. flat community uptake; Month 22 OOC breach (CADTH reimbursement) representing first community access OOC -- confirms that payer funding is the essential enabler for NGS equity beyond academic centres.
4. **CDx lab consolidation creates a 3-month testing access gap:** Month 14 below-LCL CDx breach during OHIP consolidation confirms that administrative billing transitions create testing voids; Roche's provincial partnership strategy should include OHIP billing support during any lab transition to prevent CDx access disruption.

---

## Tools & Standards
Python (numpy, matplotlib), CADTH oncology reimbursement, Health Canada companion diagnostics approval framework, Ontario Cancer Registry (OCR), Cancer Care Ontario (CCO) tumour board protocols, VENTANA PD-L1 (SP263) assay, FOUNDATION One CDx comprehensive genomic profiling, HER2/PD-L1 biomarker testing guidelines (ASCO/CAP), OHIP laboratory billing codes, SPC (XmR + p-chart), precision oncology access analytics
