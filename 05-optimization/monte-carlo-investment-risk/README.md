# Monte Carlo Simulation for Capital Budgeting

**SCM 7320 | Supply Chain Analytics | University of Houston | Spring 2026**

Academic team project: Aakanksha Khurana and Ming-Di (Austin) Chiang. The original work evaluated a manufacturing expansion under uncertain demand, operating costs and equipment resale value. Individual ownership of each component has not been established. The Python example in this repository is a new, independently constructed, AI-assisted illustration, not the original submitted Excel model.

## Business question

How can management evaluate expected project value, downside exposure and the most influential uncertain inputs before committing capital?

## Original team findings (reported, not independently reproduced)

| Metric | Reported result |
|---|---:|
| Mean NPV | $368,900 |
| Probability of negative NPV | 21% |
| 5th percentile | -$292,800 |
| 95th percentile | $1,159,000 |
| Manufacturing cost rank correlation | -0.85 |
| First-year sales rank correlation | +0.46 |

The team recommended conditional approval, subject to better demand estimates and manufacturing cost control. These are simulated outcomes, not realized business results.

## Model review

The original workbook uses Psi simulation add-in functions. Its displayed results were not rerun. Formula inspection identified working-capital changes inside taxable profit, rather than as separate cash flows, and an end-of-project formula that adds the positive difference between salvage and book value rather than full sale proceeds. Both warrant correction before interpreting the historical estimates. The 5th–95th percentile range is a central simulation outcome interval, not a confidence interval for the mean. Quadrupling independent trials approximately halves the Monte Carlo standard error of the mean, not the outcome interval. The original presentation reports 1,000 trials.

## Independent public example

`simulate.py` uses different, illustrative assumptions and a fixed random seed. It samples triangular initial demand, stochastic annual sales, a beta-PERT manufacturing cost ratio shared across years, and uniform equipment salvage. It computes after-tax operating cash flow, subtracts changes in working capital separately, recovers ending working capital, includes after-tax salvage proceeds, and discounts cash flows. The example assumes immediate use of tax losses. Spearman rank correlations are descriptive sensitivity measures, not causal effects; annual sales are correlated by construction.

```bash
python -m pip install -r requirements.txt
python simulate.py
```

See [example output](example-output.txt) for the separate synthetic simulation. Its results must not be compared as a direct replication of the coursework.

## Synthetic demonstration results

![NPV outcome interval](figures/npv-outcomes.svg)

![Rank correlation sensitivity](figures/sensitivity.svg)

Both charts summarize the stored [example output](example-output.txt), not the original course simulation. The interval depicts outcome percentiles, not confidence bounds or a histogram.

## Source and limitations

Inspired by the course case *Simulation Modeling in Capital Budgeting: The Milk 4 All Ice Cream Project*, Domingo Castelo Joaquin and Michael J. Murray. Original course handout, team slides, workbook and screenshots are excluded pending permission to publish. The synthetic model is educational, not investment advice or evidence of deployment. Input distributions and assumptions require validation before practical use.
