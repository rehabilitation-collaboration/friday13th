# Injury road traffic accidents on Friday the 13th in Japan, 2019 to 2024: a comparison with the other Fridays of the same months

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Notice of Retraction and Replacement

Date of this notice: {{notice_date|s}}.

This article replaces the version posted on SSRN on 27 July 2026 (abstract 7170660), which is retracted. That version concluded that the evidence supported no effect in any country and that Japanese roads are no more dangerous on Friday the 13th. Its results did not support this. Its text called the main estimate a comparison with other Fridays, which it was not. It missed accidents of late 2024 that were reported in the next year, called subgroups pre-specified when they were not, did not say that two of its calculations, now removed, showed a significant increase, and misdescribed several earlier studies. The finding that no clear increase was seen remains. The first version is kept in the public repository (see Data and code availability) under the tag v1.0-as-posted, and CORRECTIONS.md there lists the corrected items.

End of Notice.

## Abstract

Background: Studies in Europe gave different answers on whether traffic injuries and deaths are more frequent on Friday the 13th. We examined road accidents in Japan.

Methods: We counted {{accidents|n}} road accidents with death or injury from 2019 to 2024 in the open data of the Japanese police. The ten Friday the 13ths were compared with the other three Fridays of the same months by conditional Poisson regression, with standard errors clustered by month.

Results: There were on average {{main.mean_13th|n}} accidents on Friday the 13th and {{main.mean_other|n}} on the other Fridays (ratio {{main.ratio|r2}}, 95% CI {{main.ci.0|r2}} to {{main.ci.1|r2}}). The ratio was {{no_holidays.ratio|r2}} ({{no_holidays.ci.0|r2}} to {{no_holidays.ci.1|r2}}) without holiday periods, {{adjusted.ratio|r2}} ({{adjusted.ci.0|r2}} to {{adjusted.ci.1|r2}}) after adjustment for holidays and weather, and {{other.prefecture_model.ratio|r2}} ({{other.prefecture_model.ci.0|r2}} to {{other.prefecture_model.ci.1|r2}}) in a model of daily counts in the 47 prefectures. Three more fits of that model with other covariates, added after these results, gave {{other.short.ratio|r2}} to {{other.both.ratio|r2}}, two of them with intervals just above 1. The ratio for fatal accidents was {{groups.fatal.ratio|r2}} ({{groups.fatal.ci.0|r2}} to {{groups.fatal.ci.1|r2}}), with {{groups.fatal.accidents_on_13th|n}} fatal accidents on the ten Friday the 13ths.

Conclusions: No clear increase in injury accidents was seen on Friday the 13th in Japan. With only ten such days, an increase of about 10% cannot be excluded. Fatal accidents were too few to judge. The study does not show whether beliefs about the day affect accidents.

Keywords: Friday the 13th; road traffic accidents; superstition; case-crossover; Japan.

## Introduction

In 1993 a study in southern England found 65 hospital admissions for transport accidents on Friday the 13ths and 45 on the Fridays a week earlier [1]. A study of traffic deaths in Finland from 1971 to 1997 found an adjusted risk ratio of 1.63 in women and 1.02 in men [2]. Another Finnish study, of injury accidents from 1989 to 2002, found no significant difference in either sex [3].

These studies come from countries where the day is widely thought unlucky. In Japan the number 4 is associated with death [4]. If fear of the day caused accidents and the day were less feared in Japan, a smaller difference might be expected there. The first version of this study was built on that idea [5]. But a study in Japan alone cannot test it, because a result without a difference would also be expected if the day had no effect anywhere.

We therefore ask a simpler question. Were there more injury accidents on Friday the 13th in Japan than on the other Fridays of the same month, and how large an increase do the data exclude?

## Methods

### Data

We used the main records of the National Police Agency open data [6], one record for each road accident in which a person was killed or injured. Fatal accidents are those with a death within 24 hours. Accidents with property damage only are not included. Accidents reported late appear in the file of the next year. We therefore read the files for 2019 to 2025 and counted every accident in them that happened from 1 January 2019 to 31 December 2024. The 2025 file added {{late_2024|n}} accidents of 2024, including {{late_13dec|n}} of the {{n_13dec|n}} on Friday 13 December 2024. The report follows the STROBE and RECORD statements where they apply [7,8].

### Comparison

The period had ten Friday the 13ths, in ten different months. Each was compared with the other three Fridays of its month, which removes differences between weekdays, seasons and years. The ratio was estimated by Poisson regression conditional on the total of each month [9]. The standard error was clustered by month, and the 95% confidence interval used the t distribution with 9 degrees of freedom. As a check, we computed the ratio for every way of choosing one Friday from each of the ten months ({{main.shuffled.arrangements|n}} ways). The P value is the share at least as far from 1, on the log scale, as the observed ratio. It assumes that any Friday of the month could equally have been the 13th.

The same calculation was made for fatal and non-fatal accidents, day and night, and four age groups. Age is that of the first party in the police record, usually a driver. These eight groups come from the first version. They are exploratory, and the intervals are not adjusted for their number.

### Sensitivity analyses

One Friday the 13th, in August 2021, fell in Obon, a holiday period with fewer accidents. First, we left out Fridays that were national holidays, in Obon (13 to 16 August) or in the New Year period (29 December to 3 January). Second, we kept all {{fridays|n}} Fridays and adjusted for these three kinds of day and for daily rain and snow, with a term for each month. Rain and snow were daily values of the Japan Meteorological Agency for each prefecture, taken as log(1 + mm) and log(1 + cm) and averaged with weights for the accidents of each prefecture in the six years.

Third, we fitted a corrected form of the main model of the first version (Table 2). It is a negative binomial model of daily counts in the 47 prefectures. It has terms for the 13th of any month, Friday the 13th, weekday, prefecture, each month of each year, the three kinds of holiday, rain and snow. The ratio of Friday the 13th to other Fridays combines the first two terms. Standard errors were clustered by prefecture and date. As a check, the same model was fitted to the {{other.prefecture_model.other_days_n|n}} other dates from the 5th to the 28th.

### Changes from the first version

These analyses were not registered. They were fixed in writing before they were run, but after the results of the first version and of an audit of it were known. The audit had estimated the late reports of 2024. It had already given a main ratio of 1.02, and 1.05 (1.01 to 1.09) from the prefecture model with a term for each month of each year and all other covariates of the first version. Table 2 lists the main changes; CORRECTIONS.md in the repository lists every corrected item.

After the results of all these analyses were known, we fitted the prefecture model three more times. We added cloud scores, replaced the New Year period by 1 to 3 January, or did both. The cloud scores are values given to words in weather summaries, not observations.

## Results

There were {{accidents|n}} injury accidents in {{days|n}} days. On the ten Friday the 13ths there were {{main.accidents_on_13th|n}}, or {{main.mean_13th|f1}} per day, against {{main.mean_other|f1}} on the other Fridays of the same months. The ratio was {{main.ratio|r2}} (95% CI {{main.ci.0|r2}} to {{main.ci.1|r2}}; P = {{main.shuffled.p|r2}} by rearrangement). The monthly ratios ranged from {{month_min|r2}} in August 2021 to {{month_max|r2}} in January 2023 (Figure 1).

Without holiday periods, nine Friday the 13ths remained and the ratio was {{no_holidays.ratio|r2}} ({{no_holidays.ci.0|r2}} to {{no_holidays.ci.1|r2}}). With adjustment for holidays, rain and snow it was {{adjusted.ratio|r2}} ({{adjusted.ci.0|r2}} to {{adjusted.ci.1|r2}}). The prefecture model gave {{other.prefecture_model.ratio|r2}} ({{other.prefecture_model.ci.0|r2}} to {{other.prefecture_model.ci.1|r2}}). The same model gave P < 0.05 for {{other.false_word|s}} of the {{other.prefecture_model.other_days_n|n}} other dates, so its intervals may be too narrow, or some dates may differ for other reasons.

The three fits added later gave {{other.short.ratio|r2}} to {{other.both.ratio|r2}}. The two with cloud scores had intervals above 1 ({{other.cloud.ci.0|r3}} to {{other.cloud.ci.1|r3}} and {{other.both.ci.0|r3}} to {{other.both.ci.1|r3}}). These three were not tried on the other dates.

For fatal accidents the ratio was {{groups.fatal.ratio|r2}} ({{groups.fatal.ci.0|r2}} to {{groups.fatal.ci.1|r2}}). All eight group intervals included 1 (Table 1).

## Discussion

Injury accidents in Japan were not clearly more frequent on Friday the 13th than on the other Fridays of the same months. The main interval includes both no difference and an increase of about 10%. The intervals of the three planned sensitivity analyses also include no difference. Two of the three fits added later had intervals just above 1, so a small increase is possible.

An English study found 44% more hospital admissions for transport accidents on Friday the 13th than on the Fridays a week earlier [1]. Our main interval does not include an increase that large, although admissions and accidents are not the same measure.

A result without a clear difference is not evidence that the day is safe, or that it has no effect in other countries. It also does not show that culture explains the English or Finnish results.

Fatal accidents were too few for a conclusion. The interval includes both no difference and an increase of two thirds. The Finnish study found its increase in deaths of women [2], and the data we used do not record sex.

This study has three main limitations. First, there were only ten Friday the 13ths, and the monthly ratios ranged widely. Second, we counted accidents, not accidents per distance driven. If people drive less on the day, the risk per trip could be higher than the counts suggest. Third, the period includes the COVID-19 pandemic.

## Declarations

**Research conduct and use of AI:** Claude (Anthropic) wrote the code, ran the analyses and drafted the text of both versions under the direction of the author, who chose the topic and approved the work. The first version was prepared with Claude models (Opus 4.6 and 4.7, and Sonnet for review) and revised after repeated comments and suggested wording from GPT models (OpenAI). It named only Claude Opus 4.6. An audit in December 2026 by a ChatGPT agent and by the author with Claude found the errors listed in CORRECTIONS.md. This version was prepared with Claude Opus 5.6 and revised after comments from Claude and GPT models. Neither version was peer reviewed. The author takes responsibility for the content.

**Ethics:** This study used only accident records that the National Police Agency releases for anyone to download and reuse under its published terms [6], with public weather data. The records contain no names or other direct identifiers, but they describe the people involved, for example their age. Under Chapter 1, Part 3, item 1.C(i), the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022, 2023 and 2026) exclude research that uses only information whose academic value is established, that is widely used for research and that is generally available [10]. The author judged that the police open data fall under this item. No ethics committee review was therefore sought. The study was conducted in accordance with the principles of the Declaration of Helsinki where applicable.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines.

**Funding:** This research received no external funding.

**Data and code availability:** The daily counts, weather data, code and results are in https://github.com/rehabilitation-collaboration/friday13th, those of this version in the folder v2, except the cloud scores, which are in data/processed. The accident records are available from the National Police Agency [6].

## References

1. Scanlon TJ, Luben RN, Scanlon FL, Singleton N. Is Friday the 13th bad for your health? BMJ. 1993;307(6919):1584-1586. doi:10.1136/bmj.307.6919.1584
2. Näyhä S. Traffic deaths and superstition on Friday the 13th. Am J Psychiatry. 2002;159(12):2110-2111. doi:10.1176/appi.ajp.159.12.2110
3. Radun I, Summala H. Females do not have more injury road accidents on Friday the 13th. BMC Public Health. 2004;4:54. doi:10.1186/1471-2458-4-54
4. Phillips DP, Liu GC, Kwok K, Jarvinen JR, Zhang W, Abramson IS. The Hound of the Baskervilles effect: natural experiment on the influence of psychological stress on timing of death. BMJ. 2001;323(7327):1443-1446. doi:10.1136/bmj.323.7327.1443
5. Shirai M. Friday the 13th and traffic accidents in Japan: a natural cultural control study of 1.9 million police records. SSRN; posted 27 July 2026. Abstract 7170660. Retracted and replaced by this article.
6. National Police Agency of Japan. Traffic accident statistics open data (in Japanese). https://www.npa.go.jp/publications/statistics/koutsuu/opendata/index_opendata.html (files for 2019 to 2025; the 2025 file was downloaded on 14 December 2026).
7. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X
8. Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) statement. PLoS Med. 2015;12(10):e1001885. doi:10.1371/journal.pmed.1001885
9. Armstrong BG, Gasparrini A, Tobias A. Conditional Poisson models: a flexible alternative to conditional logistic case cross-over analysis. BMC Med Res Methodol. 2014;14:122. doi:10.1186/1471-2288-14-122
10. Ministry of Education, Culture, Sports, Science and Technology; Ministry of Health, Labour and Welfare; Ministry of Economy, Trade and Industry. Ethical Guidelines for Medical and Biological Research Involving Human Subjects. 23 March 2021, partially amended on 10 March 2022, 27 March 2023 and 27 August 2026 (in Japanese). https://www.mhlw.go.jp/content/001743409.pdf

## Tables and figures

**Table 1.** Injury accidents on Friday the 13th and on the other Fridays of the same ten months. The first party's age was unknown for a few accidents. CI, confidence interval.

[[Table 1: ../results/table1.md]]

**Table 2.** Main changes from the first version. Changes marked as before were fixed before the analyses of this version were run.

[[Table 2: ../results/table2.md]]

**Figure 1.** Injury accidents on each Friday the 13th and on the other three Fridays of the same month. 13 August 2021 was in the Obon holiday period.

[[Figure 1: ../results/figure1.png]]
