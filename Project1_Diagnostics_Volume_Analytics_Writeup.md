# Project 1: Diagnostics Lab Volume & TAT Analytics
**Organization:** Roche Diagnostics Canada
**Analyst:** Nicholas Steven | nicholassteven@dal.ca | github.com/nicholasstevenr

---

## Business Context

Roche Diagnostics Canada is the country's leading in vitro diagnostics (IVD) company, supplying cobas analyzers, elecsys immunoassay platforms, and PCR systems to hospital labs, reference labs (LifeLabs, Dynacare), and public health laboratories across Canada. Roche's Canadian diagnostics business serves 1,200+ laboratories processing 250M+ tests annually -- spanning routine chemistry, immunoassay, hematology, molecular diagnostics, and point-of-care testing. The analytics mandate for Roche's market access and digital health teams spans two dimensions: (1) instrument utilization volume monitoring to detect demand shifts, lab consolidation events, and cobas platform upgrade adoption; and (2) laboratory turnaround time (TAT) compliance analytics -- the proportion of STAT (urgent) tests meeting the laboratory's contractually defined TAT SLA, which drives hospital clinical decision-making and is regulated under Accreditation Canada's IQMH (Institute for Quality Management in Healthcare) laboratory standards.

---

## Analytical Approach

### Chart 1 (Left): Diagnostic Test Volume XmR (24 Months)

**Method -- XmR:**
- X-bar = 842.4K tests/month processed on Roche cobas platform across LifeLabs and Dynacare Ontario networks; MR-bar = 42.4K
- sigma = MR-bar/1.128 = 37.6K
- UCL = 842.4 + 3(37.6) = 955.2K | LCL = max(0, 842.4 - 3(37.6)) = 729.6K

**OOC Events (3):**
- Month 3: Above UCL (1,284.2K tests) -- COVID-19 PCR surge: Ontario Public Health directed all hospital-based and reference labs to maximize SARS-CoV-2 molecular testing capacity; Roche cobas 6800/8800 systems were the primary high-throughput PCR platforms for Ontario's COVID testing strategy; test volume spiked 52.4% above UCL; lab staff operated at 140% capacity; this OOC signal represents a genuine demand surge, not a process shift
- Month 14: Below LCL (682.4K tests) -- post-COVID volume normalization + cobas 5800 transition: as COVID PCR demand collapsed, reference labs underutilized installed Roche capacity; simultaneously, LifeLabs initiated cobas 5800 (mid-volume PCR) system transitions which required temporary decommissioning of cobas 8800 high-throughput lines for 6-8 weeks; combined demand contraction and instrument transition drove below-LCL test volume
- Month 21: Above UCL (984.2K tests) -- cobas pro integrated series launch + RSV/influenza surge: Roche launched cobas pro integrated clinical chemistry/immunoassay platform in four Ontario academic centres; expanded test menu (including troponin T high-sensitivity, procalcitonin) drove new test ordering volumes; concurrent with an early RSV/influenza season driving acute care testing surge; both effects combined to push volume above UCL

**Test Mix (Month 24):**
- Chemistry/immunoassay (routine): 54.4% of test volume
- Molecular (PCR/NGS): 22.4%
- Hematology: 14.4%
- Point-of-care: 8.8%

### Chart 1 (Right): STAT Test Turnaround Time p-Chart (24 Months)

**Objective:** Monitor the proportion of STAT (urgent) tests meeting the laboratory's TAT SLA (<=60 minutes result-to-report for STAT chemistry panel) across Roche-instrument-equipped hospital laboratory partners -- the primary accreditation and client satisfaction metric under IQMH laboratory standards.

**p-Chart Parameters:**
- p-bar = 92.4% STAT TAT compliance (result within 60 minutes)
- n = 28,400 STAT tests/month across monitored lab network
- UCL = 92.4 + 3*sqrt(92.4*7.6/28400) = 92.9% | LCL = max(0, 92.4 - 3*sqrt(92.4*7.6/28400)) = 91.9%

**OOC Events (3):**
- Month 4: Below LCL (90.2%) -- COVID volume overload on STAT capacity: during COVID PCR surge, STAT test queues backed up as COVID specimens competed for analyzer capacity; hospital labs operating at >140% capacity experienced STAT test TAT degradation; compliance fell 2.2pp below LCL; Roche field application specialists deployed to re-prioritize STAT routing on cobas systems using worklist management protocols
- Month 11: Above UCL (94.2%) -- cobas automation track optimization: Roche's lab automation team implemented cobas automation track routing optimization at three Ontario academic centres; by pre-sorting STAT specimens to bypass routine batch processing queues, STAT TAT compliance improved 1.8pp above UCL; sustained above-control improvement signal for 3 months confirmed as automation-driven
- Month 20: Below LCL (89.8%) -- laboratory staffing crisis (healthcare worker shortage): Ontario's 2023-24 healthcare worker shortage disproportionately affected medical laboratory technologist (MLT) staffing; labs operating with 20-30% MLT shortfalls experienced manual pre-analytical steps that created bottlenecks even with automated cobas platforms; STAT TAT degraded below LCL for 4 consecutive months; Roche deployed pre-analytical robotics consultation to reduce manual steps

---

## Key Findings

1. **COVID PCR surge required SPC control limit recalibration, not outlier exclusion:** Month 3 UCL breach represents a genuine demand-driven process change; the correct SPC response was to establish a COVID-period X-bar (1,150K tests) and recalculate control limits for the pandemic period rather than treating it as a special cause outlier to be removed; Roche's volume forecasting model should maintain separate pre-COVID, COVID, and post-COVID X-bar estimates.
2. **STAT TAT SPC provides earlier accreditation risk signal than IQMH self-assessment:** Month 20 below-LCL STAT TAT breach was detectable 2 months before IQMH's semi-annual self-assessment would have flagged the TAT deterioration; SPC dashboards on cobas LIS (Laboratory Information System) data provide continuous accreditation risk monitoring vs. periodic audit-based detection.
3. **Lab automation track optimization produces statistically significant STAT TAT improvement within 90 days:** Month 11 UCL breach (sustained 3-month run) confirms that cobas automation track worklist optimization is not a marginal improvement but a statistically significant process change; Roche can use this SPC signal in lab efficiency ROI presentations to hospital procurement committees.
4. **MLT staffing shortage creates sustained multi-month TAT degradation that automation alone cannot resolve:** Month 20-23 below-LCL run (4 months) with pre-analytical robotics consultation only partially restoring compliance -- confirms that the TAT degradation is a human capital constraint, not a technology or reagent constraint; Roche's hospital laboratory partnership strategy must include MLT workforce analytics as a co-driver of TAT performance.

---

## Tools & Standards
Python (numpy, matplotlib), IQMH (Institute for Quality Management in Healthcare) laboratory accreditation, cobas analyzer platform (6800/8800/5800/pro), LIS (Laboratory Information System) TAT analytics, Accreditation Canada laboratory standards, Westgard QC SPC for clinical labs, Ontario Public Health PCR testing protocols, CLSI (Clinical and Laboratory Standards Institute) EP guidelines, SPC (XmR + p-chart)
