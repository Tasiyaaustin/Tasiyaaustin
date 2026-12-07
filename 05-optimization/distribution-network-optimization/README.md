# Supply Chain Distribution Optimization

**Operations Research | Linear Programming | Excel Solver | Scenario Analysis**

Academic project completed for SCM 7320 — Supply Chain Analytics, University of Houston, Spring 2026. The original work examined a fertilizer distribution planning problem. This public portfolio entry presents the modeling methodology and an independently created synthetic demonstration rather than licensed course materials.

## Business problem

Determine how supplier minimum purchase commitments and lane-specific shipment requirements influence the profitability of a distribution network, while respecting production capacity and regional sales limits.

## Model formulation

Let x[i,j] be nonnegative tons shipped from supplier i to market j. Maximize the sum over all lanes of (market selling price - supplier manufacturing cost - lane freight cost) multiplied by x[i,j].

Constraints:
- Supplier output must not exceed capacity.
- Market shipments must lie between minimum sales and sales-budget quantities.
- In the committed scenario, supplier minimum quantities and designated lane minimums apply.
- In the relaxed scenario, those minimum purchase and lane commitments are removed; market limits and capacity remain.

## Analysis approach

1. Formulate a continuous transportation linear program using Excel Solver.
2. Compare committed and relaxed sourcing scenarios.
3. Inspect capacity utilization and marginal profit (shadow prices).
4. Validate the shipment matrix against every modeled constraint before interpreting profit.

## Model validation and business implications

A subsequent independent Python check found that a saved baseline allocation from the original coursework failed a stated lane minimum. Enforcing that constraint reduced the feasible baseline profit. The relaxed scenario was reproduced. The original presentation also used a dollar symbol for amounts denominated in RMB. These checks demonstrate why feasibility and units must be validated before comparing scenarios. The case-specific numbers and original exhibits are not redistributed here.

Relaxing purchase commitments can enable sourcing flexibility, but renegotiation costs, supplier relationships, service reliability and disruption risk should be evaluated before implementation. Shadow prices are local marginal values, not unlimited capacity-expansion benefits. No realized savings or operational deployment is claimed.

## Runnable demonstration

`optimize.py` is a new Python/SciPy implementation with invented inputs, not the original Excel workbook or a reproduction of its dataset. It compares two scenarios, checks feasibility, and reports capacity marginal values. The example output is included.

```bash
python -m pip install -r requirements.txt
python optimize.py
```

## Synthetic demonstration results

![Synthetic scenario profit comparison](figures/profit-comparison.svg)

The stored example reports 10,380 versus 10,910 illustrative monetary units (+5.11%). This is not a measured business result. Chart values are taken from [example output](example-output.txt).

## Source and access

Original academic case: Duan Changshan, Fiona Yiu and Jeremy Cheng, *Sinofert Holdings Limited: Urea Distribution Planning*, Ivey Publishing (2013). The licensed case, course guidelines, original workbook and presentation containing case exhibits are excluded from this public package. Access to the original coursework is subject to applicable permissions.
