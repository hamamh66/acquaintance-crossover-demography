# Acquaintance formation and mortality

Habib Hamam • Version 1.0.0 • [Zenodo](https://doi.org/10.5281/zenodo.25590128)

This software estimates when deaths first outnumber survivors among lifetime acquaintances. It separates cohort timing from observer survival, simulates individual first passage and evaluates the stability of group comparisons under bounded errors. The models concern demographic exposure only.

## Run the analysis

Use Python 3.12 in a fresh environment. Run `python -m pip install -r requirements.txt` and then `python run.py`, or execute DR_Crossovers.ipynb in sequence. Run `python draw_overview.py` for the introductory diagram. The notebook writes results to outputs/. Set MC_QUICK=1 for a smoke test only. Full mode uses 1,000 paired resamples and 42 simulation scenarios.

## Inputs

The notebook contains download and extraction code for [POLYMOD](https://github.com/epiforecasts/socialmixr) (Mossong et al., 2008, doi:10.1371/journal.pmed.0050074) and [UN World Population Prospects 2022](https://github.com/PPgp/wpp2022). Original microdata are excluded. Source terms apply. Alternatively set MC_DATA_DIR to a folder containing polymod_participants.csv, polymod_first_time_contacts.csv and wpp2022_mx_by_sex_8countries.csv.gz. The source extracts contain 7,290 participants, 7,540 first contacts and 122,008 mortality rows. Updated upstream files may differ.

## Verify results without downloading microdata

Extract reference.zip into the project root. Copy reference/reader.json to outputs/reader.json and run `python stability.py`. Compare outputs/stability.csv with reference/stability.csv. The fitted curves permit a tie at age 82.90 under opposing errors of approximately 2.50 percentage points. The signed margins in reference/signed_radius.csv are fractions. Other reference files include the group estimates, sensitivity analyses, survival decomposition, simulated first passage and validation tables.

## Citation

Hamam, H. (2026). Acquaintance formation and mortality in eight European countries, 2005–2006: Crossover models and replication software (1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25590128

MIT applies to original code. Third-party data remain under their respective terms.
