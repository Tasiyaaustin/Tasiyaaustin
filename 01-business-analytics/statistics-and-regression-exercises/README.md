# Statistics and Regression Exercises

**Austin Chiang | BZAN 6351 | University of Houston | Fall 2026**

A collection of three academic R exercises demonstrating foundations in exploratory analysis, simple linear regression, and binary logistic regression. These exercises complement my applied warehouse analytics and forecasting projects.

## Exercises

| Exercise | Dataset | Methods |
|---|---|---|
| [01 — Exploratory analysis](01-iris-exploratory-analysis.Rmd) | Built-in `iris` | Summary statistics, missing-value checks, scatterplot |
| [02 — Linear regression](02-tree-linear-regression.Rmd) | Built-in `trees` | `lm()`, scatterplot, model interpretation |
| [03 — Logistic regression](03-titanic-logistic-regression.Rmd) | Course Titanic CSV | `glm()`, grouped bar chart, odds ratios |

## Reported results

- Iris: visual exploration of sepal length and width by species.
- Trees: Girth = -6.1884 + 0.2557 × Height; R² = 0.2697; adjusted R² = 0.2445; F(1, 29) = 10.71; p = 0.002758. The built-in Girth variable measures diameter in inches despite its name.
- Titanic: the original submission reports male survival odds approximately 0.0816 times female survival odds. This is an odds ratio, not a probability ratio or causal effect.

## Run the exercises

Install R and, for the first exercise, `install.packages("ggplot2")`. Set the working directory to this folder. Run the corresponding `.R` script with `source()` or knit the `.Rmd` in RStudio (requires rmarkdown and knitr; PDF output also requires LaTeX). The Titanic exercise additionally uses the supplied CSV in `data/`; see [data instructions](data/README.md).

The original exercise code and reported results are retained, with assignment prompt text shortened and interactive `View()` replaced by `head()` for noninteractive execution. R scripts have not been rerun in this packaging environment. The supplied Titanic CSV is included; its reported odds ratio was independently checked using the survival contingency table. Confirm redistribution permission before publishing the CSV to a public repository.
