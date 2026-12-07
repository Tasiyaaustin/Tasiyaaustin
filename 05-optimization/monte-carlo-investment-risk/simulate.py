"""Independent illustrative model; inputs are synthetic, not course-case data."""
import numpy as np
from scipy.stats import spearmanr

def simulate(n=10000, seed=42):
    rng = np.random.default_rng(seed)
    equipment, initial_wc, tax, discount = 800_000, 200_000, .25, .12
    years = 5
    depreciation = equipment / 10
    sales = np.empty((n, years))
    sales[:, 0] = rng.triangular(1_500_000, 2_400_000, 3_400_000, n)
    for t in range(1, years):
        sales[:, t] = np.maximum(0, 400_000 + .82*sales[:, t-1] + rng.normal(0, 140_000, n))
    low, mode, high = .60, .75, .88
    a, b = 1+4*(mode-low)/(high-low), 1+4*(high-mode)/(high-low)
    cost = low + (high-low)*rng.beta(a,b,n)
    salvage = rng.uniform(250_000, 450_000, n)
    fixed = 90_000*1.03**np.arange(years)
    wc = .09*sales
    delta_wc = np.diff(np.column_stack((np.full(n, initial_wc), wc)),axis=1)
    ebit = sales*(1-cost[:,None])-fixed-depreciation
    cf = ebit*(1-tax)+depreciation-delta_wc
    book = equipment-years*depreciation
    cf[:,-1] += wc[:,-1]+salvage-tax*(salvage-book)
    npv = -equipment-initial_wc + (cf/(1+discount)**np.arange(1,years+1)).sum(axis=1)
    return npv, {'Manufacturing cost ratio':cost, **{f'Year {i+1} sales':sales[:,i] for i in range(years)}, 'Salvage':salvage}

if __name__ == '__main__':
    npv, inputs = simulate()
    print('Synthetic example: 10,000 trials, seed 42')
    print(f'Mean NPV: ${npv.mean():,.2f}')
    print(f'Negative NPV: {(npv<0).mean():.2%}')
    print('5th / 95th percentiles:', np.round(np.quantile(npv,[.05,.95]),2))
    for name, x in sorted(inputs.items(),key=lambda kv: -abs(spearmanr(kv[1],npv).statistic)):
        print(f'{name}: {spearmanr(x,npv).statistic:+.3f}')
