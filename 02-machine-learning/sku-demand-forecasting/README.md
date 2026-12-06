# SKU-Level Demand Forecasting

**Python | R | Predictive Analytics | Warehouse Operations**

Academic project — BZAN 6351, University of Houston, Fall 2026. Inspired by third-party logistics operations.

## Business problem

Forecast the number of distinct orders containing each SKU next week, not the number of units sold. Use forecasts as planning signals for pick-face prioritization, workload discussions and exception review.

## Data and methodology

[UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail) contains 541,909 invoice lines from a UK retailer (December 2010–December 2011). The original workflow retained 525,462 product lines after filtering cancellations, nonpositive quantities/prices and non-product codes. Missing customer IDs did not invalidate invoices.

- Count distinct invoices per SKU per Monday–Sunday week; retain zero-demand weeks.
- Select the top 100 SKUs using training history only; build a 52-week panel.
- Use lags of 1, 2, 3, 4 and 8 weeks, trailing 4- and 8-week averages and a week index.
- Train through September 4, 2011; hold out September 5–December 4 (13 weeks).
- Compare last-week baseline, Ridge (alpha 10), and Random Forest (200 trees, minimum leaf 3).
- Evaluate one-week-ahead forecasts with prior actual observations available, not a fixed-origin 13-step forecast.

![Weekly demand](figures/weekly-demand.png)

## Reported results

100 SKUs × 13 weeks = 1,300 holdout predictions.

| Model | WAPE | MAE | RMSE |
|---|---:|---:|---:|
| Last-week baseline | 25.01% | 5.462 | 7.213 |
| Ridge regression | **22.38%** | **4.887** | **6.601** |
| Random forest | 23.01% | 5.026 | 6.818 |

![WAPE comparison](figures/model-wape.png)

Ridge reduced reported WAPE by 2.63 percentage points (approximately 10.52% relative to baseline). It achieved the lowest error across all three reported metrics in this holdout.

## Operational recommendations

Pilot weekly SKU forecasts for pick-face ranking and workload planning discussions. Review promotions, stockouts, returns and unusual demand manually. Monitor WAPE, MAE and bias by SKU and week. Validate with current WMS data before adoption.

## Limitations

One year of historical data and a single holdout limit generalization. The source is not employer data and contains no warehouse pick times, inventory position or labor records. Forecasts cannot directly determine staffing or inventory quantities. No operational deployment or savings were measured.

## Files and reproducibility

- [Business presentation](presentation.pptx)
- [Workbook extraction](build_analysis.py)
- [Feature engineering and model training](model.py)
- [R Markdown analysis](analysis.Rmd)
- [R evaluation script](analysis.R)
- [Data and provenance](data/README.md)

From this project directory, evaluate the included predictions with `Rscript analysis.R` or render `analysis.Rmd` with R Markdown.

To regenerate the dataset and train the models, download the original UCI workbook into `data/Online Retail.xlsx`, then run:

```bash
python -m pip install -r requirements.txt
python build_analysis.py
python model.py
```

The Python scripts have been adapted to use project-relative paths. The supplied prediction CSV was checked against the presentation metrics, and the models were retrained from the supplied modeling panel. The raw-workbook extraction and R report rendering were not rerun. Dependency versions are those of the verification environment, not necessarily the original environment.
