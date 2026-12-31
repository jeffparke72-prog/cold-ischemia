#!/usr/bin/env python3
"""Renumber 'Source Notes S#' in reading order, then write the appendices (source notes + references)."""
import re, glob, os
HERE=os.path.dirname(os.path.abspath(__file__)); SPL=HERE+'/ms_split'
SN={ # old code: (grade, what it supports and where it was found, still to confirm)
1:('A†','Online survey of 359 in-center hemodialysis patients (Kidney Medicine, 2020): median recovery 3 h; 40% at least 4 h; washed-out 62%, cramps 44%, low-BP symptoms 42%.','Title, authors, volume'),
2:('B†','Small cross-sectional studies of caregivers of hemodialysis patients from several countries (e.g., Indonesia 2022, Greece, India 2025): hours of care linked to depression and strain.','Pick one or two primary papers to cite'),
3:('B','Live Donor Champion program (Johns Hopkins): pilot of 15 vs 15 matched candidates; 163-candidate follow-up with 81 referrals and 5.5-fold odds; conference abstracts and registry entry NCT03435510; no randomized trial found.','Published paper(s)'),
4:('A†','CKDopps analysis (Kidney Medicine, 2023): 1,018 people with CKD, 7% planning conservative management; 18% of 407 surveyed had discussed forgoing dialysis; no provider had a dedicated clinic or protocol.','Title, authors'),
5:('B†','Qualitative study of 20 Veterans Affairs nephrologists on conservative management.','Title, authors'),
6:('B†','Editorial and observational literature on conservative management in adults 75 and older (survival and quality of life, hospitalization, willingness to trade life expectancy).','Primary papers'),
7:('B†','Reviews reporting dialysis withdrawal as a cause of death in 20 to 30% of patients in Western countries.','Primary reviews'),
8:('B†','Single-center Midwestern cohort 2001 to 2015: 1,226 patients, 536 deaths, 262 after withdrawal; death-form sensitivity about 73%.','Title, authors'),
9:('B†','Italian program joining nephrology and palliative care (Giornale Italiano di Nefrologia, 2022).','Title, authors'),
10:('C','Australian conference abstract (ASN Kidney Week, 2023): typical survival about a week after stopping dialysis; most die in acute care.','Full paper if published'),
11:('C','American Kidney Fund page (updated 2025): 35.5 million Americans; nine in ten unaware. The underlying calculation was not found.','Primary CDC source for the nine-in-ten figure'),
12:('B†','Study of awareness among adults with CKD stages 3 and 4 (about half unaware).','Title, authors'),
13:('B†','Analyses of preemptive transplantation: 17% of recipients and 31% of living-donor recipients (2003 to 2012); 2.5% of patients with incident kidney failure in 2015; 2025 UNOS study on benefit.','Primary papers'),
14:('B','JAMA Internal Medicine analysis of the waiting-time modification policy (more than 181,000 adults; more than 21,000 candidates; 5.3 more transplants per 1,000 listings), via a March 2026 trade report.','Journal article'),
15:('A†','Registry-based study of home dialysis uptake among incident patients (6.8% in 2010 to 13.3% in 2020).','Title, authors'),
16:('A†','JCI Insight report of the wearable artificial kidney trial (NCT02280005), stopped after the seventh participant for device problems.','Title, authors'),
17:('C','A 2026-dated university web page describing the Kidney Project as in animal testing with human trials expected 2026 or 2027; not verified.','Project website or trial registry'),
18:('B','National Kidney Foundation letter (October 2023): about 170 dialysis facilities closed in a year; median one-way travel increase of 6.6 miles in small-town and rural areas, from older data.','Original letter and cited study'),
19:('A†','Registry-based study of dialysis facility closures in remote areas, 2001 to 2015: more hospitalizations, missed treatments, marginal mortality increase.','Title, authors'),
20:('B','Trade-press report of the 2025 nephrology fellowship match (about 73% fill).','Original match data'),
21:('B†','USRDS-based analysis of rural patients with kidney failure (about 240,000); tele-nephrology case report from a rural critical-access hospital (more than 100 patients in 12 months).','Primary papers'),
23:('B','National Kidney Registry reports of chain no. 124 (2008): 30 transplants, 17 hospitals, 11 states, four months.','Original report'),
24:('B/C','University of Alabama at Birmingham announcements of its long kidney chain (74 donors and 74 recipients; later 100 or more recipients); current total not confirmed.','Current UAB figure'),
25:('B','Older analysis of living kidney donation declining after a 2004 peak, most among men, Black adults, and younger and lower-income adults.','Primary analysis'),
26:('B','2026 article in the Medical Journal of Australia: 253 living-donor kidney transplants in 2024 against 354 in 2008.','Article'),
27:('A/B','Honor Our Living Donors Act (Consolidated Appropriations Act, 2026, P.L. 119-75, enacted 3 February 2026); Federal Register notices 2026-13250 and 2026-19911; 21% cap figure from a physicians’ group letter.','Text of law, final notice, source of 21%'),
28:('B','Private living-donor protection programs (wage reimbursement, life insurance) described by the National Kidney Registry and the American Kidney Fund.','Program terms'),
29:('C','Policy-tracker and campaign figures on the End Kidney Deaths Act (cosponsors, chance of passage).','Congress.gov'),
30:('B†','Australian interview study of 49 potential donor families; literature review on donor-family grief and satisfaction.','Titles, authors'),
31:('B†/C','Fifteen-country European inventory of donor-family aftercare; analysis of 1,613 donor-family and recipient letters (conference abstract); Southern California aftercare department abstract.','Primary papers'),
32:('B','Department of Health and Human Services summary (July 2025): concerns in 103 of 351 cases.','HHS announcement text'),
33:('B','Literature on offer decisions: median seven offers per kidney; 68-physician study with greater within-center variation; survey with kappa 0.13.','Primary papers'),
34:('A†','Transplant International, June 2026 (doi 10.3389/ti.2026.15840): 74 kidney pairs from older donors; cold ischemia over 12 h vs under 8 h, odds ratio 6.30 for delayed graft function.','Title, authors'),
35:('A/B','HRSA organ-transport page; McDermott+ 2024 briefing; UNOS tracking tool (16 OPOs); HRSA monitoring report on the 2021 kidney allocation change (nonuse 21% to 26%); OPTN Kidney Committee summary (28 July 2025, continuous distribution paused).','Current status of each'),
36:('C','HEMO2life first study (60 grafts, six French centers; 48-month survival 98.3% vs 86%; manufacturer delayed-graft-function figures); registry entries NCT05050513 and NCT04181710.','Journal publication; reconcile registry numbers'),
37:('A†/B','American Journal of Transplantation (2021) registry analysis of median graft survival; American Transplant Congress abstract with projected half-lives and 5- and 10-year survival.','Titles, authors'),
38:('A/B','Medeor MDR-101 phase 3 (American Journal of Transplantation, July 2025; ATC 2023 interim): 20 treated, 10 control; about 95% off immunosuppression at one year; 75% for more than two years.','Journal article'),
39:('B','Medicare Part B-ID (since December 2022; $97.10 per month in 2023); 2019 HHS analysis; cost-effectiveness analysis; congressional testimony citing a 2012 report.','Primary documents'),
40:('B','Review statement that typical post-dialysis recovery is 2 to 4 hours and about a quarter report more than 6 hours; French cohort of 536 patients (15% over 12 hours; sodium drop and lower frequency associated with longer recovery).','Primary papers'),
41:('B†','Cooler dialysate studies: 2024 Pakistani quasi-experimental study (92 patients, 36 vs 37 degrees); older crossover study (50 patients, 35 vs 37 degrees, 76% more energetic); registered Iranian and Turkish trials without published results.','Primary papers'),
42:('B','Trade report of a prescription-change study: median recovery fell from 210 to 60 minutes at six months and 105 at twelve.','Primary paper'),
43:('A†','FHN Daily Trial (245 patients): left-ventricular mass reduced by 13.1 g (95% CI 5.0 to 21.3); nocturnal trial not significant but better phosphate and blood pressure control.','NEJM papers'),
44:('A†','Danish registry study (2005 to 2019) of employment before and after dialysis or transplantation: 11% vs 61% at dialysis start; 20% vs 67% after transplant.','Title, authors'),
45:('B†','Meta-analysis of employment in dialysis and transplant patients (26.3%; 36.9% before and 38.2% after transplant); US cohort of dialysis starters 1996 to 2013 (23 to 24%).','Primary papers'),
46:('B†','2025 cross-sectional study of 94 transplant recipients in Poland: 66% resumed work; 41.9% within six months.','Title, authors'),
47:('A/B','Emory patient-navigation randomized trial (401 patients; 32% vs 26% waitlisted; 126 days longer to waitlisting) and RaDIANT dialysis-facility trial (more than 9,000 patients, 134 facilities, Georgia; improved referral, narrowed racial disparity).','Journal papers'),
48:('B','Peer mentoring: transplant-candidate program (no difference in time to listing or quality of life); 200-patient hemodialysis trial (JASN, April 2025; incidence rate ratio 0.60 vs 0.85, overall not significant); registered feasibility studies.','Journal papers'),
49:('B†','Disaster literature: 2019 systematic review (Americas); Hurricane Katrina survey (16.8% missed 3 or more sessions; 23% hospitalized); Hurricane Maria mortality study.','Primary papers'),
50:('A†','Cervantes et al., JAMA Internal Medicine (2018): 211 undocumented patients; emergency-only vs standard dialysis.','Confirm authors and article'),
51:('A†','Nguyen et al., JAMA Internal Medicine (2018): 181 adults; scheduled vs emergency-only dialysis (one-year mortality 3% vs 17%; $5,768 less per month).','Confirm authors and article'),
52:('B','Published account of Colorado’s 2019 change to emergency Medicaid for kidney failure (per-patient monthly spending about $20,000 before, $5,574 after); totals not reconciled.','Primary state data'),
53:('A†/B','JAMA Internal Medicine (2013) registry analysis of graft loss by age (ages 14 to 16 highest); English national registry study of young adults.','Titles, authors'),
54:('A†/B','TransNephro randomized trial (Germany, 2025; 102 participants; no difference in adherence); Stanford single-center transition program abstract.','Titles, authors; graft-survival results'),
}
REFS="""
American Kidney Fund. (2026, May). *Sixth annual living donor protection report card* [News report]. https://www.bakersfield.com/ap/news/american-kidney-funds-sixth-annual-living-donor-protection-report-card-shows-progress/article_2a0c0a4e-f605-59f0-a4f2-eacb06f0bd88.html

American Society of Nephrology. (2025, September). *Kidney News*. https://www.asn-online.org/publications/kidneynews/archives/2025/KN_2025_09_sep.pdf

Artificial kidney breakthrough as bioreactor survives in pig model without immune response. (n.d.). *Renal Interventions*. https://renalinterventions.net/artificial-kidney-breakthrough-as-bioreactor-survives-in-pig-model-without-immune-response/

Association of social isolation and loneliness with the incidence and life expectancy of chronic kidney disease: A population-based cohort study. (2026)†. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12825595/

Associated Press. (2024, October 28). People opt out of organ donation programs after reports of a man mistakenly declared dead. https://www.bangordailynews.com/2024/10/28/nation/people-opt-out-of-organ-donation-programs-after-reports-of-a-man-mistakenly-declared-dead/

6 month waiting time modification and 1 year race-neutral eGFR monitoring report. (n.d.). *Organ Procurement and Transplantation Network*. https://hrsa.unos.org/media/k24brtvh/6-month-waiting-time-modification_1-year-race-neutral-egfr-monitoring-report.pdf

Burke, E. (1790). *Reflections on the revolution in France*. J. Dodsley.

Centers for Disease Control and Prevention. (2026, March). *Chronic kidney disease in the United States*. https://www.cdc.gov/kidney-disease/php/data-research

Centers for Medicare & Medicaid Services. (n.d.). *Increasing Organ Transplant Access (IOTA) model fact sheet*. https://www.cms.gov/priorities/innovation/files/iota-model-fs.pdf

Centers for Medicare & Medicaid Services. (2025). *ESRD Treatment Choices (ETC) model third evaluation report: Annual evaluation at a glance*. https://www.cms.gov/priorities/innovation/data-and-reports/2025/etc-3rd-eval-aag-rpt

Chesterton, G. K. (1908). *Orthodoxy*. John Lane.

Chesterton, G. K. (1929). *The thing*. Sheed & Ward.

ClinicalTrials.gov. (n.d.). *Evaluation of HEMO2Life for kidney graft preservation (OXYOP): 4 years follow-up* (NCT05050513). https://clinicaltrials.gov/study/NCT05050513

CMS releases first-year results of ESRD Treatment Choices model. (2023, August 16). *Healio*. https://www.healio.com/news/nephrology/20230816/cms-releases-firstyear-results-of-esrd-treatment-choices-model

Cold Ischemia Foundation. (n.d.-a). *BHOC: The technology nobody's explaining to patients*. https://coldischemia.foundation/bhoc.html

Cold Ischemia Foundation. (n.d.-b). *The evidence behind BHOC*. https://coldischemia.foundation/bhoc-evidence.html

Debout, A., et al. (2015)†. Each additional hour of cold ischemia time significantly increases the risk of graft failure and mortality following renal transplantation. *Kidney International, 87*(2), 343–349.

Developing a set of core outcomes for trials in hemodialysis: An international Delphi survey. (2017)†. https://mdanderson.elsevierpure.com/en/publications/developing-a-set-of-core-outcomes-for-trials-in-hemodialysis-an-i

Diabetic kidney disease therapies keep flowing. (n.d.). *The Hospitalist*. https://blogs.the-hospitalist.org/content/diabetic-kidney-disease-therapies-keep-flowing

Dialysis care and death following Hurricane Sandy. (n.d.)†. https://pubmed.ncbi.nlm.nih.gov/25156306/

Effects of semaglutide with and without concomitant SGLT2 inhibitor use in participants with type 2 diabetes and chronic kidney disease in the FLOW trial. (2024)†. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11485243/

eGenesis. (2026, September)†. *Patient update on EGEN-2784 expanded-access recipients* [Company press release]. https://egenesisbio.com/news-media

Emergence of an Israel faith-based community organization facilitating live donor kidney transplantation. (2018)†. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5992728/

End Kidney Deaths Act, H.R. 2687, 119th Cong. (2025). https://legiscan.com/US/drafts/HB2687

ESRD facility characteristics by rurality and risk of closure. (2017)†. South Carolina Rural Health Research Center. https://caravel.sc.edu/study/colleges_schools/public_health/research/research_centers/sc_rural_health_research_center/documents/161esrdfacilitycharacteristicsbyruralityandriskofclosure.pdf

FDA clears Quanta home hemodialysis system. (n.d.). *MassDevice*. https://www.massdevice.com/fda-clears-quanta-home-hemodialysis-system/

Fierce Healthcare. (2025). *HHS moves to decertify Miami organ transplant group amid efforts to reform organ donation system*. https://www.fiercehealthcare.com/regulatory/hhs-moves-decertify-miami-organ-transplant-group-it-seeks-reform-organ-donation-system

Gigafact. (2026, August 25). *Fact brief on Medicaid work requirements and eligibility redeterminations*†. https://gigafact.org/?p=18047

Health Resources and Services Administration. (n.d.). *Organ transport*. https://www.hrsa.gov/optn/professionals/resources/organ-transport

Health Resources and Services Administration. (2026a, July 1)†. *Notice requesting comment on living organ donor reimbursement* (Federal Register public inspection document 2026-13250). https://public-inspection.federalregister.gov/2026-13250.pdf

Health Resources and Services Administration. (2026b, August). *Building a safer, more accountable transplant system*. https://www.hrsa.gov/optn-modernization/updates/august-2026

Health Resources and Services Administration. (2026c, May). *OPTN board updates: New director, extensions for president and vice president, membership status*. https://www.hrsa.gov/optn/news-events/news/may-2026-board-of-director-updates

Health Resources and Services Administration. (2026d, September). *Advancing a safer, more transparent organ donation, procurement, and transplantation system*. https://www.hrsa.gov/optn-modernization/updates/september-2026

Health Resources and Services Administration, Division of Transplantation. (2025, March 24). *Information memo to the Associate Administrator: Kentucky Organ Donor Affiliates*. https://d1dth6e84htgma.cloudfront.net/Attachment_1_Information_Memo_to_the_Associate_Administrator_KYDA_8939df6443.pdf

Holland & Knight LLP. (2026, March). *CMS issues additional guidance on the organ donation process*. https://www.hklaw.com/en/insights/publications/2026/03/cms-issues-additional-guidance-on-the-organ-donation-process

Hosgood, S. A., et al. (2023)†. Normothermic machine perfusion versus static cold storage in donation after circulatory death kidney transplantation: A randomized controlled trial. *Nature Medicine, 29*, 1511–1519. https://doi.org/10.1038/s41591-023-02376-7

Immune profiling in a living human recipient of a gene-edited pig kidney. (2025). *Nature Medicine*. https://www.nature.com/articles/s41591-025-04053-3

Kidney disease affects 1 in 7 Americans, says CDC. (n.d.). *Becker's Hospital Review*. https://www.beckershospitalreview.com/quality/kidney-disease-affects-1-in-7-americans-says-cdc/

La Moncloa. (2025, January 16). *Spain, with over 6,400 transplants, exceeds forecasts for 2024*. https://www.lamoncloa.gob.es/lang/en/gobierno/news/paginas/2025/20250116-transplant-figures.aspx

Matthews. (2025). *Dialysis centers: 2025 update* [Market insight]. https://www.matthews.com/market_insights/dialysis-centers-2025-update

Ministerio de Sanidad. (2026, January). *España vuelve a superar los 6.300 trasplantes en 2025*. https://www.sanidad.gob.es/va/gabinete/notasPrensa.do?id=6828

Moers, C., et al. (2009). Machine perfusion or cold storage in deceased-donor kidney transplantation. *New England Journal of Medicine, 360*(1), 7–19. https://doi.org/10.1056/NEJMoa0802289

Nation's longest single-site kidney chain reaches 100. (n.d.). *Newswise*. https://www.newswise.com/articles/nation’s-longest-single-site-kidney-chain-reaches-100

National Kidney Foundation. (2025, July). *Big Beautiful Bill is downright ugly for kidney patients*. https://www.kidney.org/press-room/big-beautiful-bill-downright-ugly-kidney-patients

National Kidney Registry. (n.d.). *National Kidney Registry facilitates 10,000th living donor kidney transplant*. https://kidneyregistry.com/news/national-kidney-registry-facilitates-10000th-living-donor-kidney-transplant

National Organ Transplant Act, Pub. L. No. 98-507, 98 Stat. 2339 (1984).

*Nature Reviews Nephrology*. (2025)†. Review of kidney preservation methods and outcomes. https://doi.org/10.1038/s41581-025-00993-8

Normothermic versus hypothermic machine perfusion in kidney transplantation: A randomized controlled trial. (2026)†. *American Journal of Transplantation*. https://www.amjtransplant.org/article/S1600-6135(25)03191-0/fulltext

Older patients and conservative kidney management. (2026)†. *JAMA Network Open*. https://doi.org/10.1001/jamanetworkopen.2026.36332

Organ Procurement and Transplantation Network. (n.d.). *OPTN Board approves waiting time adjustment for kidney transplant candidates affected by race-based calculation*. https://optn.transplant.hrsa.gov/news/optn-board-approves-waiting-time-adjustment-for-kidney-transplant-candidates-affected-by-race-based-calculation

Organ Recovery Systems. (2025, November 5). *Organ Recovery Systems announces publication of 10-year follow-up data of landmark hypothermic machine perfusion study featuring LifePort Kidney Transporter in the New England Journal of Medicine* [Press release]. Business Wire. https://www.businesswire.com/news/home/20251105409077/en

Patient who received pig kidney becomes first to progress to human kidney transplant. (2026). *Harvard Medical School News*. https://hms.harvard.edu/news/patient-who-received-pig-kidney-becomes-first-progress-human-kidney-transplant

PhillyVoice. (2026)†. *Article on living organ donors and 2025 registry figures*. https://www.phillyvoice.com/daryl-hall-kidney-transplant-living-organ-donors/

Prevalence of depression in hemodialysis patients: A meta-analysis. (2025)†. *Seminars in Dialysis*. https://doi.org/10.1111/sdi.70043

Quantifying center-level aggressiveness in transplanting suboptimal, deceased donor kidneys in the United States. (n.d.)†. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12795041/

Rees, M. A., et al. (2009)†. A nonsimultaneous, extended, altruistic-donor chain. *New England Journal of Medicine, 360*(11), 1096–1101.

Scientific Registry of Transplant Recipients, & Organ Procurement and Transplantation Network. (2025). *OPTN/SRTR 2023 annual data report: Introduction*. https://srtr.hrsa.gov/adr/2023/Introduction

Scientific Registry of Transplant Recipients, & Organ Procurement and Transplantation Network. (2026a). *OPTN/SRTR 2024 annual data report: Overview of US solid organ transplantation*. https://srtr.hrsa.gov/adr/2024/Overview/

Scientific Registry of Transplant Recipients, & Organ Procurement and Transplantation Network. (2026b). OPTN/SRTR 2024 annual data report: Kidney. *American Journal of Transplantation*. https://www.amjtransplant.org/article/S1600-6135(26)00985-8/fulltext

Strathern, M. (1997). "Improving ratings": Audit in the British university system. *European Review, 5*(3), 305–321.

The pediatric nephrology workforce is in crisis. (2025). *Healio*. https://cm.healio.com/news/nephrology/20250207/nni0325weidemannfirstwordfinal

The rural nephrology workforce shortage is already here. (2026, September). *National Rural Health Association*. https://www.ruralhealth.us/blogs/2026/09-september/the-rural-nephrology-workforce-shortage-is-already-here

The Spanish model. (2025). *Healthcare in Europe*. https://healthcare-in-europe.com/en/news/the-spanish-model.html

They counted on a rural dialysis unit to keep them alive. Then it closed. (2026, April 15). *KFF Health News*. https://www.vpm.org/2026-04-15/they-counted-on-a-rural-dialysis-unit-to-keep-them-alive-then-it-closed

Transplant tolerance: The frontier of kidney care. (2026, April 23)†. *HCPLive*. https://www.hcplive.com/view/transplant-tolerance-frontier-kidney-care-joseph-leventhal

Tushla, L., et al. (2015)†. Living-donor kidney transplantation: Reducing financial barriers to live kidney donation. *Clinical Journal of the American Society of Nephrology, 10*(9), 1696–1702.

United States Renal Data System. (2014). *2014 annual data report, chapter 5: Mortality*. National Institute of Diabetes and Digestive and Kidney Diseases. https://www.niddk.nih.gov/-/media/Files/USRDS/2014-Previous-ADR/Volume-2/Chapters/v2_ch_05_mortality_14.pdf

United Therapeutics Corporation. (2025, November 3). *United Therapeutics Corporation announces first transplant in EXPAND clinical trial of UKidney in patients with end stage renal disease* [Press release]. Business Wire. https://www.businesswire.com/news/home/20251103435431/en

What nephrologists learned from Hurricane Sandy. (2015, July 9)†. *AJKD Blog*. https://ajkdblog.org/2015/07/09/what-nephrologists-learned-from-hurricane-sandy

Wolfe, R. A., et al. (1999). Comparison of mortality in all patients on dialysis, patients on dialysis awaiting transplantation, and recipients of a first cadaveric transplant. *New England Journal of Medicine, 341*(23), 1725–1730.

Xenotransplantation in living human recipients: Where we stand in 2026. (2026). *American Journal of Transplantation*. https://www.amjtransplant.org/article/S1600-6135(26)00130-9/fulltext
"""
PUBDOM="""All epigraphs are quotations from works in the public domain. Pascal, B. (1908 translation by W. F. Trotter). *Pensées*, no. 139. The Holy Bible, King James Version (1611): Psalms 90:12 and 127:2; Ecclesiastes 1:18, 3:1, 3:22, 7:2 and 11:9; Proverbs 22:3 and 22:7. Eliot, G. (1872). *Middlemarch*, Finale. Florio, J. (1603 translation). Montaigne, M. de, *Essays*, I.20. Frost, R. (1914). The death of the hired man, in *North of Boston*. Cather, W. (1913). *O pioneers!* Dante Alighieri (1867 translation by H. W. Longfellow). *Inferno*, Canto I. Emerson, R. W. (1844). Gifts, in *Essays: Second series*. Thoreau, H. D. (1854). *Walden*; (1851). *Journal*. James, W. (1890). *The principles of psychology*. Johnson, S. (1750). *The Rambler*, no. 2. Peabody, F. W. (1927). The care of the patient. *JAMA, 88*(12), 877–882. Chesterton, G. K. (1929). *The thing*. Hippocratic Oath (1923 translation by W. H. S. Jones). Virgil (29 BCE). *Georgics*, II.490."""

def main():
    files=sorted(glob.glob(SPL+'/*.md'))
    order=[f for f in files if not os.path.basename(f).startswith('appendix')]
    # first-appearance renumbering in reading order
    mapping={}; nxt=1
    texts={f:open(f).read() for f in order}
    for f in order:
        for m in re.finditer(r'Source Notes S(\d+)',texts[f]):
            o=int(m.group(1))
            if o not in mapping: mapping[o]=nxt; nxt+=1
    # any S in the table never cited
    for o in SN:
        if o not in mapping: print('WARNING never cited: S%d'%o)
    for f in order:
        t=texts[f]
        t=re.sub(r'Source Notes S(\d+)',lambda m:'Source Notes S%d'%mapping[int(m.group(1))],t)
        # figure captions mention 'Source Notes S12'? handled by same regex
        open(f,'w').write(t)
    inv=sorted(mapping.items(),key=lambda kv:kv[1])
    rows=['| Note | Grade | What it supports and where it was found | Still to confirm |','|---|---|---|---|']
    for o,n in inv:
        g,w,c=SN[o]; rows.append(f'| S{n} | {g} | {w} | {c} |')
    app=f"""# Appendix A: Source Notes

Sources cited in the text as "Source Notes S" and a number are described here, with the grade I assigned. Grade A is a primary document or registry whose key figures I confirmed. Grade B is a credible secondary account. Grade C is a single-source figure or one from a party with a stake in the result. A dagger (†) means that some bibliographic detail, such as a complete author list, should be completed from the original before any future edition. The research tools used for this manuscript returned summaries and bibliographic details and not the full text of every paper, and every figure in the book should be read with that in mind.

""" + '\n'.join(rows) + """

## What is thin or unfinished

A few matters deserve a plain statement. The ten-year follow-up of the machine-perfusion trial reached me only through the device maker's announcement. The oxygen-carrier figures are preliminary. The count of living donors in 2025 comes from one news report. The 2026 outcomes of the organ-procurement tiers and the first-year results of the transplant-hospital payment model had not been published. The Medicaid provisions are described by advocacy organizations and a fact brief, and the enacted text should be read directly. The pig-kidney figures after the first formal trial transplant come from companies and the press, apart from the peer-reviewed report of a single patient.

# Appendix B: References

Entries marked † have bibliographic details that are partly confirmed and should be completed from the original before any future edition. Works cited in the text only by author and year, such as the epigraph sources, appear at the end.

""" + REFS.strip() + """

## Sources of the epigraphs

""" + PUBDOM + """

# About the Author

Jeff Parke is the founder of the Cold Ischemia Foundation, an independent advocacy organization based in Ellenton, Florida, for patients, living donors, and care partners in the kidney and transplant communities. The Foundation accepts donations only from individual people, never from organizations. It accepts no grants or sponsorships, and it charges posted fees only for services that individuals request. The author has spent the better part of two decades inside the transplant system, in more than one role, and writes from the conviction that the people in these rooms deserve to be counted.
"""
    open(SPL+'/zz-appendices.md','w').write(app)
    print('renumbered',len(mapping),'source notes; backmatter written')
if __name__=='__main__': main()
