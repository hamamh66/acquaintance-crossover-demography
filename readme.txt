# Acquaintance formation and mortality

Habib Hamam • Version 1.2.0 • [Zenodo](https://doi.org/10.5281/zenodo.25614411)

This software estimates when deaths first outnumber survivors among lifetime acquaintances. It separates cohort timing from observer survival, simulates individual first passage and evaluates the stability of group comparisons under bounded errors. The extended analyses include an explanation of where the crossover falls: a median representation based on the age gap at first meeting, four further contact surveys, 1,180 national mortality schedules, the influence of a single encounter, the components of group differences, contact types and individual lives by sex. The models concern demographic exposure only.

## Run the analysis

Use Python 3.12 in a fresh environment. Run `python -m pip install -r requirements.txt` and then `python run.py`, or execute DR_Crossovers.ipynb in sequence. Run `python draw_overview.py` for the introductory diagram. A full run takes about 15 minutes on two CPU cores. The notebook writes results to outputs/. Set MC_QUICK=1 for a smoke test only. Full mode uses 1,000 paired resamples and 42 simulation scenarios.

## Inputs

The notebook contains download and extraction code for [POLYMOD](https://github.com/epiforecasts/socialmixr) (Mossong et al., 2008, doi:10.1371/journal.pmed.0050074) and [UN World Population Prospects 2022](https://github.com/PPgp/wpp2022). Sections 14 to 19 also download four surveys from the [SOCRATES collection](https://github.com/lwillem/socrates_rshiny) (CC BY 4.0) at a fixed commit: Flanders 2010-11 (doi:10.1186/s12879-021-05949-4), France 2012 (doi:10.1371/journal.pone.0133203), Hong Kong 2015-16 (doi:10.1038/s41598-017-08241-1) and Shanghai 2017-18 (doi:10.1038/s41598-019-51609-8). Original microdata are excluded. Source terms apply. Alternatively set MC_DATA_DIR to a folder containing polymod_participants.csv, polymod_first_time_contacts.csv and wpp2022_mx_by_sex_8countries.csv.gz. The source extracts contain 7,290 participants, 7,540 first contacts and 122,008 mortality rows. Updated upstream files may differ.

## Verify results without downloading microdata

Extract reference.zip into the project root. Copy reference/reader.json to outputs/reader.json and run `python stability.py`. Compare outputs/stability.csv with reference/stability.csv. The fitted curves permit a tie at age 82.90 under opposing errors of approximately 2.50 percentage points. The signed margins in reference/signed_radius.csv are fractions. results_mechanism.json and the tables table_external, table_age_gap, table_regimes, table_components and table_contact_types hold the results of Sections 13 to 19. Other reference files include the group estimates, sensitivity analyses, survival decomposition, simulated first passage and validation tables.

Simulated values can differ within Monte Carlo error between NumPy versions.

## Crossed comparisons

Section 21 calculates all 64 pairings and checks each against direct cohort integration. The archive includes factorial.csv and factorial_bootstrap.csv with the number of capped cells per resample. Run `python audit.py` from the repository to check manuscript summaries from reference.zip with Python alone. The 12 survey rows exclude pooled and sex-specific summaries. The age-80 comparison uses a common cutoff. The crossover-specific cutoff is descriptive.

## Citation

Hamam, H. (2026). Acquaintance formation and mortality: Crossover models and replication software for European and Asian contact surveys (1.2.0). Zenodo. https://doi.org/10.5281/zenodo.25614411

MIT applies to original code. Third-party data remain under their respective terms.

File guide
CITATION.cff contains the software citation. LICENSE covers the original software.
DR_Crossovers.ipynb is the primary notebook. run.py runs its cells in sequence.
requirements.txt lists dependencies. draw_overview.py draws the opening diagram.
stability.py reproduces the stability calculation from reader.json. audit.py checks tabulated estimates.
README.md gives instructions. reference.zip contains the following aggregate files.
factorial.csv — encounter,mortality,age,adult_median,gap80,residual
factorial_bootstrap.csv — encounters,mortality,interaction,capped
reader.json — annual deceased fractions
results.json — core estimates and diagnostics
results_mechanism.json — extended survey, age gap and influence results
signed_radius.csv — signed_radius
stability.csv — error,F_early,F_late,M_early,M_late,min_gap,max_gap
table_age_gap.csv — group,t_star,adult_median,deviation,median_gap,median_gap_80,predicted,error,error_80
table_components.csv — group,component,years,lo,hi
table_contact_types.csv — rule,contacts,t_star,lo,hi,surv_from20
table_country_own.csv — country,participants,first_contacts,rate_per_day,bands_pooled_mix,t_star,t_star_lo,t_star_hi,median,surv_from20,mean_age_met_20_79,late_rate_ratio
table_external.csv — survey,version,participants,first_contacts,participants_60,contacts_60,contacts_75,late_ratio,t_star,lo,hi,median,adult_median,surv_from20,t_star_common,lo_common,hi_common
table_kernel.csv — band,participants,first_time_contacts,rate_per_day,mean_age_met,sd_age_met
table_kin.csv — parent_age,K,t_star,shift,surv_from20
table_map_monte_carlo.csv — delta,r,p_cross,se,deterministic,diff
table_monte_carlo.csv — K,sigma2,n,p_cross,se,p_cross_all_births,p_early,tau_q10,tau_q25,tau_median,tau_q75,tau_q90,p_any_reversal,mean_reversals,p_sustained_reversal,p_majority_at_death,p_majority_at_death_given_cross,mean_years_in_majority_given_cross,mean_years_after_first_crossing
table_reach.csv — term,estimate,lower,upper
table_regimes.csv — code,year,e0,median,adult_median,t_star,surv_from20
table_retention.csv — step,ratio,earliest,latest,share_min,share_max
table_retention_bootstrap.csv — earliest,latest
table_sensitivity.csv — group,label,t_star,median,surv_from20,P80
table_sex.csv — observer,participants,first_contacts,share_women_met,t_star,median,e0,surv_from20,P80,late_rate_ratio,t_star_both_sex_table,t_star_lo,t_star_hi
table_timing_mixing.csv — timing,mixing,t_star,P80,surv_from20
table_validation.csv — age,observers_alive,N_sim,N_int,D_sim,D_int,N_rel_err,D_rel_err