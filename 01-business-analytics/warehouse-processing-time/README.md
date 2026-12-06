# Warehouse Processing Time Analytics

**R | Business Analytics | Warehouse Operations**

Academic project, BZAN 6351, University of Houston — September 2026. Author: Austin Chiang.

## Business problem

Inspired by my experience in third-party logistics (3PL), this project investigates warehouse processing-time variability and its implications for capacity planning and service expectations. The analysis uses 50,000 e-commerce orders from a Kaggle dataset, not proprietary employer data.

## Approach

- Exploratory data analysis and visualization with tidyverse and ggplot2.
- Pearson correlation and ANOVA for initial variable screening.
- Multiple linear regression with eight candidate predictors: order priority, carrier, warehouse, weight, order value, package size, product category and shipping method.
- Comparison of a priority-only model and the full model.

![Processing time distribution](figures/processing-time-distribution.jpg)

## Findings

Order priority alone explained 44.64% of observed variation; the other seven primary predictors individually explained less than 0.04% each.

![Processing time by priority](figures/processing-time-by-priority.jpg)

| Priority | Mean processing time (hours) |
|---|---:|
| Low | 26.48 |
| Normal | 16.56 |
| High | 8.53 |
| Urgent | 4.48 |

| Model | R² | Adjusted R² |
|---|---:|---:|
| Priority only | 44.64% | 44.63% |
| Full | 44.67% | 44.63% |

Adding seven predictors produced negligible improvement in in-sample explanatory power.

## Operational implications

- Segment orders by priority and evaluate priority-specific processing expectations.
- Validate benchmarks against actual warehouse operations before adoption.
- Collect labor hours, queue length, daily workload, worker counts and overtime to enable future staffing analysis.

## Limitations

The results are associations within the selected dataset, not causal effects. The unusually strong concentration of explanatory power in priority warrants validation with real operational data. No out-of-sample predictive evaluation or implemented staffing improvement is demonstrated.

## Reproduce the analysis

1. Download the [Kaggle dataset](https://www.kaggle.com/datasets/datascikhan/e-commerce-delivery-and-shipping-data-2026/data) as described in [data/README.md](data/README.md).
2. Open R or RStudio in this project directory and install `tidyverse` and `rmarkdown` if needed.
3. Run `source("analysis.R")` or render `analysis.Rmd` to HTML.

The portable source was adapted from the original course submission. The results above are from that submission; the adapted code has not been rerun against the dataset.

## Deliverables

- [R Markdown source](analysis.Rmd)
- [R script](analysis.R)
- [Original analysis report (local path redacted)](analysis-report.pdf)
- [Business presentation](presentation.pptx)
