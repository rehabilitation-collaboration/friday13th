# Corrections

Each row the audit asked to fix, where it was fixed, and what was done.

| Row | Where | What was done |
|---|---|---|
| dot-friday13th-02 | Fixed in the analysis | The reported ratio of 1.02 was the extra effect of Friday the 13th beyond that of any 13th, not a comparison with other Fridays. The main analysis now compares Friday the 13th with the other Fridays of the same month. |
| dot-friday13th-01 | Fixed in the analysis | The main model had a term for the 13th of any month that the text did not mention. That model is corrected and is now the third sensitivity analysis. v2/README.md lists its terms. |
| dot-friday13th-03 | Fixed in the analysis | Missing cloud values were filled with a median although the text said that such days were left out. Cloud values are now used only in two added fits of the third sensitivity analysis. |
| sweep-A-friday13th-01 | Fixed in the analysis | New Year meant 29 December to 3 January in one analysis and 1 to 3 January in another. It is now 29 December to 3 January, except in two added fits of the third sensitivity analysis. |
| sweep-B-friday13th-01 | Fixed in the analysis | Accidents of late 2024 that were reported in 2025 were missing. They are now counted from the 2025 file. |
| sweep-B-friday13th-02 | Fixed in the analysis | Days before national holidays were left out as if they were holidays. The official list of holidays is now used. |
| sweep-C-friday13th-01 | Fixed in the analysis | The text said that the choice of season terms made almost no difference. A term for each month of each year does change the estimate. The analyses of the paper now have it. |
| sweep-C-friday13th-03 | Fixed in the analysis | The tests were not checked on ordinary days. The main P value now uses every choice of one Friday per month, and the old main model was also fitted to other dates. |
| sweep-D-friday13th-05 | Fixed in the analysis | A Friday without fatal accidents was missing from the counts. All days are now counted. |
| sweep-F-friday13th-02 | Fixed in the analysis | Twenty accidents had been left out although the text said that none was. All accidents are now counted. |
| sweep-G-friday13th-03 | Fixed in the analysis | The table of fatal accidents depended on software versions other than those stated. The analysis is redone with the versions in v2/requirements.txt. |
| sweep-E-friday13th-01 | Corrected in the text | The conclusions said that the results supported no effect in any country. The Discussion now says that they do not show this. |
| sweep-E-friday13th-03 | Corrected in the text | The conclusion that roads are no more dangerous on Friday the 13th treated an unclear difference as no difference. The Discussion now says that the result is not evidence of safety. |
| sweep-E-friday13th-02 | Corrected in the text | The Finnish result for women was treated as a result for everyone. The Introduction now gives the ratios for women and men. |
| sweep-I-friday13th-01 | Corrected in the text | The second Finnish study was given a ratio of about 1.0 that it does not report. The text now says only that it found no significant difference. |
| dot-friday13th-12 | Corrected in the text | The English ratio of 1.52 was explained by an adjustment that the paper does not describe, and the place was wrong. The text now gives the 65 and 45 admissions and southern England. |
| sweep-F-friday13th-01 | Corrected in the text | Age groups were described as the age of the driver. The age is that of the first party in the police record. Methods say so. |
| sweep-F-friday13th-03 | Corrected in the text | The rise in fatal accidents was explained by the variation of single days, although it was a mean of ten days. The explanation is removed, and the interval is given. |
| sweep-H-friday13th-01 | Corrected in the text | The eight subgroups and some checks were called pre-specified. The subgroups were first called exploratory and were renamed after the results were known. Methods call them exploratory, and the notice says so. |
| sweep-H-friday13th-02 | Corrected in the text | Two calculations with significant increases were not reported as such. They used standard errors that are too small and are removed. The text now says that two fits of the corrected old model had intervals above 1. |
| sweep-H-friday13th-03 | Corrected in the text | The use of AI was described more narrowly than it was. The declarations now name the models used and the comments from GPT models. |
| sweep-I-friday13th-05 | Corrected in the text | The clause of the ethical guidelines was wrong. The Ethics statement now cites the right one. |
| dot-friday13th-04 | Fixed in the repository | The README did not run the main analysis. v2/README.md gives the commands for every number, the table and the figure. |
| dot-friday13th-05 | Fixed in the repository | The results file mixed old and new models. The results of this version are in v2/results. |
| dot-friday13th-06 | Fixed in the repository | The preparation script read files of another repository. v2/build_data.py reads the police files directly, and the daily counts are in v2/data. |
| dot-friday13th-07 | Fixed in the repository | The README had an old title and an old place of posting. A notice at its top now says that it belongs to the first version. |
| sweep-G-friday13th-01 | Fixed in the repository | The text said that all model coefficients were in the repository. They were not. The statement is removed, and v2/results holds the results of this version. |
| sweep-G-friday13th-02 | Fixed in the repository | Some numbers were not produced by any public code. Every result of this version now comes from v2/run.py or v2/other_fits.py. |
| dot-friday13th-08 | Claim removed | Two tests were said to estimate the same quantity. They did not. One of them is removed. |
| dot-friday13th-09 | Claim removed | The national model had a fixed dispersion that the text did not state. The model is removed. |
| dot-friday13th-10 | Claim removed | The point and the interval for Japan in the forest plot came from different models. The plot is removed. |
| dot-friday13th-11 | Claim removed | Two models were said to agree to four decimals. They did not. The comparison is removed. |
| sweep-D-friday13th-01 | Claim removed | Some numbers had been rounded twice. They are removed, and every number is now rounded once, from the output. |
| sweep-D-friday13th-02 | Claim removed | A second model was said to give the same estimate to four decimals. It did not. The model is removed. |
| sweep-D-friday13th-03 | Claim removed | The expected number of significant prefectures was that for 45 prefectures, not 47. The separate fits by prefecture are removed. |
| sweep-D-friday13th-04 | Claim removed | Two P values for fatal accidents were said to differ because of the comparison days. They differed because of the test. Both are removed. |
| sweep-D-friday13th-06 | Claim removed | The study was called the largest in the field. A Dutch analysis was larger. The statement is removed. |
| sweep-D-friday13th-07 | Claim removed | Significant results were said to come only from the two earliest studies. A later study also reported one. The statement is removed. |
| sweep-D-friday13th-08 | Claim removed | The abstract said that no prefecture differed after correction for multiple tests. One did. The separate fits by prefecture are removed. |
| sweep-D-friday13th-09 | Claim removed | The caption of a figure of paired months described its layout wrongly. The figure is replaced. |
| sweep-D-friday13th-10 | Claim removed | Some points for earlier studies in the forest plot did not match the table or the studies. Both are removed. |
| sweep-D-friday13th-11 | Claim removed | The abstract registered with the first version lacked most of its results. The abstract is rewritten. |
| sweep-D-friday13th-12 | Claim removed | The fear of 13 in Japan was described differently in the paper and the repository, without a source. The classification is removed. |
| sweep-A-friday13th-02 | Claim removed | The terms of some models were described wrongly. Those models are removed. |
| sweep-A-friday13th-03 | Claim removed | The cloud values were scores given to words in weather summaries, not observations. They are now used only in two added fits of the third sensitivity analysis, and Methods say that they are not observations. |
| sweep-B-friday13th-03 | Claim removed | The national cloud value linked many accidents to stations in other regions. It is removed. |
| sweep-C-friday13th-02 | Claim removed | A spline was said to be impossible to fit. The failure came from the code. The statement is removed. |
| sweep-C-friday13th-04 | Claim removed | The smallest detectable difference was that of a simple test, which the text did not say. It is removed, and the intervals are given. |
| sweep-I-friday13th-02 | Claim removed | The methods of three earlier studies were said to be reproduced faithfully. They were not. The reproductions are removed. |
| sweep-I-friday13th-03 | Claim removed | A study of deaths on the 4th of the month was cited for more than it found. It is now cited only for the association of the number 4 with death. |
| sweep-I-friday13th-04 | Claim removed | An earlier result was said to be generally seen as chance, citing only the study itself. The statement is removed. |
| sweep-I-friday13th-06 | Claim removed | Some sources had not been read in full, and one statement had no source. They are no longer cited. |
