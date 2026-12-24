# Acquaintance formation and mortality

Habib Hamam • Version 1.3.0 • [Zenodo](https://doi.org/10.5281/zenodo.25615915)

## Mortality adjustments across contact surveys (manuscript Version 5)

Quick replication from aggregate values
Unzip in a fresh directory. With Python 3.12 and NumPy 2 installed, run
python3 transfer.py
Compare with results.txt. No survey microdata or internet access is needed.
ages.npz has labels in row and column order, T (original ages), adult (median ages conditional on survival to 20), rate (common rates), mix (common conditional age distributions), long (15+ minutes) and boot (1000 paired matrices with NaN for nonpassage). Units are years. table_external.csv is from reference.zip in the underlying software. The pooled median constant comes from results_mechanism.json in that archive.

Reading results
First matrix = Table 1. The extreme pair is zero-indexed. The following six lines match Table 2 in order (tasks, MAE, RMS, max absolute, count above one). Matched uses the diagonal start. T, mix, rate and long show missing counts and the four columns of Table 3. Bootstrap arrays give percentiles 2.5, 50 and 97.5 in that column order, followed by count above 0.5 for the maximum. Final survey triples match Table 4. The final line gives the cycle bound, maximising cycle and consistent index.

Regeneration of the European matrices

Use the included DR_Crossovers.ipynb unchanged. Install requirements as below. Leave MC_QUICK unset and run `python runsub.py` then `python transfer.py` from this folder. The driver uses selected notebook cells and cross.py. It regenerates ages.npz, including 1,000 paired draws. For offline use set MC_DATA_DIR as below. The four later studies are supplied as aggregate inputs in table_external.csv and can be regenerated with the full notebook.

## Earlier analyses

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

Hamam, H. (2026). Acquaintance formation and mortality: Crossover models and replication software for European and Asian contact surveys (1.3.0). Zenodo. https://doi.org/10.5281/zenodo.25615915

MIT applies to original code. Third-party data remain under their respective terms.
