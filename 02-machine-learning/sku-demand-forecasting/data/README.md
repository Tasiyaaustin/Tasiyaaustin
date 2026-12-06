# Data and provenance

Source: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), DOI 10.24432/C5BW33. These are derived public-source SKU-week aggregates and model predictions, not employer data.

Included: `weekly_sku_orders.csv` (5,200 SKU-weeks), `modeling_panel.csv` (4,400 rows after lag warm-up), and `holdout_predictions.csv` (1,300 rows).

For raw-data reproduction, download the original `Online Retail.xlsx` from UCI and place it here. The original workbook and intermediate pickle are excluded. Only load a pickle you generated yourself. The supplied CSVs enable evaluation without the workbook.
