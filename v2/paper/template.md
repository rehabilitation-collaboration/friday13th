# Injury road traffic accidents on Friday the 13th in Japan, 2019 to 2024: a comparison with the other Fridays of the same months

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Notice of Retraction and Replacement

Date of this notice: {{notice_date|s}}.

This article replaces the version posted on SSRN on 27 July 2026 (abstract 7170660), which is retracted. That version concluded that Friday the 13th has no effect in any country and that Japanese roads are no more dangerous on that day. Its results did not support this. Its main estimate was not a comparison with other Fridays, as the text said. It missed accidents of late 2024 that were reported in the next year, called subgroups pre-specified when they were not, and misdescribed several earlier studies. The finding that no clear increase was seen remains. The analysis was redone and the text rewritten. The first version is kept in the repository under the tag v1.0-as-posted, and CORRECTIONS.md there lists the corrected items.

End of Notice.

## Abstract

Background: Studies in Europe disagree on whether road accidents are more frequent on Friday the 13th. We examined this in Japan.

Methods: We counted all {{accidents|n}} police-recorded road accidents with death or injury in Japan from 2019 to 2024. The ten Friday the 13ths were compared with the other three Fridays of the same months by conditional Poisson regression, with standard errors clustered by month.

Results: There were on average {{main.mean_13th|n}} accidents on Friday the 13th and {{main.mean_other|n}} on the other Fridays (ratio {{main.ratio|r2}}, 95% CI {{main.ci.0|r2}} to {{main.ci.1|r2}}). The ratio was {{no_holidays.ratio|r2}} ({{no_holidays.ci.0|r2}} to {{no_holidays.ci.1|r2}}) without holiday periods and {{adjusted.ratio|r2}} ({{adjusted.ci.0|r2}} to {{adjusted.ci.1|r2}}) after adjustment for holidays and weather. For fatal accidents it was {{groups.fatal.ratio|r2}} ({{groups.fatal.ci.0|r2}} to {{groups.fatal.ci.1|r2}}), based on {{groups.fatal.accidents_on_13th|n}} accidents.

Conclusions: No clear increase in injury accidents was seen on Friday the 13th in Japan. Increases much above 10% are unlikely, but with ten such days an increase of a few percent cannot be excluded, and fatal accidents were too few to judge. The study does not show whether beliefs about the day affect accidents.

Keywords: Friday the 13th; road traffic accidents; superstition; case-crossover; Japan.

## Introduction

In 1993 a study in southern England found 65 hospital admissions for transport accidents on Friday the 13ths and 45 on the Fridays a week earlier [1]. A study of road deaths in Finland from 1971 to 1997 found an adjusted risk ratio of 1.63 in women and 1.02 in men [2]. Another Finnish study, of injury accidents from 1989 to 2002, found no significant difference in either sex [3].

These studies come from countries where the day is widely thought unlucky. In Japan the number 4 is associated with death [4]. If fear of the day caused accidents, a smaller difference might be expected in Japan. The first version of this study was built on that idea [5]. But a study in Japan alone cannot test it, because a result without a difference would also be expected if the day had no effect anywhere.

We therefore ask a simpler question. Were there more injury accidents on Friday the 13th in Japan than on the other Fridays of the same month, and how large an increase do the data exclude?

## Methods

### Data

We used the main records of the National Police Agency open data [6], one record for each road accident in which a person was killed or injured. Accidents with property damage only are not included. Accidents reported late appear in the file of the next year. We therefore read the files for 2019 to 2025 and counted every accident that happened from 1 January 2019 to 31 December 2024. The 2025 file added {{late_2024|n}} accidents of 2024, including {{late_13dec|n}} of the {{n_13dec|n}} on Friday 13 December 2024. No accident was excluded. The report follows the STROBE and RECORD statements where they apply [7,8].

### Comparison

The period had ten Friday the 13ths, in ten different months. Each was compared with the other three Fridays of its month, which removes differences between weekdays, seasons and years. The ratio was estimated by Poisson regression conditional on the total of each month [9]. The standard error was clustered by month, and the 95% confidence interval used the t distribution with 9 degrees of freedom. As a check, we computed the ratio for every way of choosing one Friday from each of the ten months ({{main.shuffled.arrangements|n}} ways). The P value is the share at least as far from 1 as the observed ratio.

The same calculation was made for fatal and non-fatal accidents, day and night, and four age groups. Age is that of the first party in the police record, usually a driver. These eight groups come from the first version. They are exploratory, and the intervals are not adjusted for their number.

### Sensitivity analyses

One Friday the 13th, in August 2021, fell in Obon, a holiday period with less traffic. First, we left out Fridays that were national holidays, in Obon (13 to 16 August) or in the New Year period (29 December to 3 January). Second, we kept all {{fridays|n}} Fridays and adjusted for these three kinds of day, rain and snow, with a term for each month. Third, we corrected the main model of the first version. This is a negative binomial model of daily counts in the 47 prefectures, with terms for prefecture, weekday, each month, the same holidays, rain and snow. We report its ratio of Friday the 13th to other Fridays, with errors clustered by prefecture and date. To see how the model behaves on ordinary days, we also fitted it for each other date from the 5th to the 28th.

### Changes from the first version

These analyses were not registered. They were fixed in writing before they were run, but after the results of the first version and of an audit of it were known. The audit had already given a main ratio of 1.02 and a ratio of 1.05 (1.01 to 1.09) from the prefecture model, both with the late reports of 2024 estimated. The choice of analyses was therefore not blind to the results. The fit of the prefecture model with the covariates of the first version was added after the other results.

## Results

There were {{accidents|n}} injury accidents in {{days|n}} days. On the ten Friday the 13ths there were {{main.accidents_on_13th|n}}, or {{main.mean_13th|f1}} per day, against {{main.mean_other|f1}} on the other Fridays of the same months. The ratio was {{main.ratio|r2}} (95% CI {{main.ci.0|r2}} to {{main.ci.1|r2}}; P = {{main.shuffled.p|r2}} by rearrangement). The monthly ratios ranged from {{month_min|r2}} in August 2021 to {{month_max|r2}} in January 2023 (Figure 1).

Without holiday periods, nine Friday the 13ths remained and the ratio was {{no_holidays.ratio|r2}} ({{no_holidays.ci.0|r2}} to {{no_holidays.ci.1|r2}}). With adjustment for holidays, rain and snow it was {{adjusted.ratio|r2}} ({{adjusted.ci.0|r2}} to {{adjusted.ci.1|r2}}).

The corrected prefecture model gave {{prefecture_model.ratio|r2}} ({{prefecture_model.ci.0|r2}} to {{prefecture_model.ci.1|r2}}). With the covariates of the first version, which included cloud scores and a shorter New Year period, it gave {{prefecture_model_first_covariates.ratio|r2}} ({{prefecture_model_first_covariates.ci.0|r2}} to {{prefecture_model_first_covariates.ci.1|r2}}). The intervals of this model are too narrow: {{prefecture_model.other_days_p_below_05|n}} of the {{prefecture_model.other_days_n|n}} other dates had P < 0.05 for their Fridays, where about one would be expected.

For fatal accidents the ratio was {{groups.fatal.ratio|r2}} ({{groups.fatal.ci.0|r2}} to {{groups.fatal.ci.1|r2}}). All eight group intervals included 1 (Table 1).

## Discussion

Injury accidents in Japan were not clearly more frequent on Friday the 13th than on the other Fridays of the same months. All estimates for all accidents lay between {{all_min|r2}} and {{all_max|r2}}. They are compatible with no difference and with an increase of a few percent. They do not support a difference as large as in the English study, where admissions were 44% higher [1], although admissions and accidents are not the same measure.

A result without a clear difference is not evidence that the day is safe, or that it has no effect in other countries. It also does not show that culture explains the English or Finnish results, because we measured neither beliefs nor behaviour and had no comparison country.

Fatal accidents were too few for a conclusion. The interval includes both no difference and an increase of two thirds. The Finnish study found its increase in deaths of women [2], and the data we used do not record sex.

This study has four main limitations. First, there were only ten Friday the 13ths, and single months varied by 20% or more in both directions. Second, we counted accidents, not accidents per distance driven. If people drive less on the day, the risk per trip could be higher than the counts suggest. Third, the period includes the COVID-19 pandemic, when traffic changed within months. Fourth, accidents of late 2024 reported after 2025 are missing, although few reports arrive that late.

## Declarations

**Research conduct and use of AI:** Claude (Anthropic) wrote the code, ran the analyses and drafted the text of both versions under the direction of the author, who chose the topic and approved the work. The first version was prepared with Claude Opus 4.6 and 4.7 and revised after nine rounds of comments from ChatGPT (OpenAI). It named only Claude Opus 4.6. An audit in December 2026 by a ChatGPT agent and by the author with Claude found the errors listed in CORRECTIONS.md. This version was prepared with Claude Opus 5.6 and revised after comments from Claude and GPT models. Neither version was peer reviewed. The author takes responsibility for the content.

**Ethics:** This study used only accident records that the National Police Agency releases for anyone to download and reuse under its published terms [6], with public weather data. The records contain no names or other direct identifiers, but they describe the people involved, for example their age. Under Chapter 1, Part 3, item 1.C(i), the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022, 2023 and 2026) exclude research that uses only information whose academic value is established, that is widely used for research and that is generally available [10]. The author judged that the police open data fall under this item. No ethics committee review was therefore sought. The study was conducted in accordance with the principles of the Declaration of Helsinki where applicable.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines.

**Funding:** This research received no external funding.

**Data and code availability:** The daily counts, weather data, code and results of this version are in the v2 folder of https://github.com/rehabilitation-collaboration/friday13th. The accident records are available from the National Police Agency [6].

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

**Figure 1.** Injury accidents on each Friday the 13th and on the other three Fridays of the same month. 13 August 2021 was in the Obon holiday period.

[[Figure 1: ../results/figure1.png]]
