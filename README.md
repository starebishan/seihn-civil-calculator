# Seihn Designs | Site quantities

**[Open Seihn Civil Calculator for free](https://seihn-site-estimator.helpfulmoon8.chatgpt.site/)**

The hosted app includes 34 construction calculators and 10 office worksheets. Estimate quantities, prepare a bill of quantities, and export CSV or print. No sign-up required. On your phone, tap **Install app** and wait for **Offline ready** before disconnecting.

## Standalone version in this repository

A mobile-friendly, offline quantity and cost calculator for small construction jobs in India. Open index.html in a modern browser. No server, account, tracking or external scripts.

## First estimate

1. Choose Concrete. Use the sample 2 m × 1.5 m × 0.3 m footing.
2. Keep one unit and 5% extra. The placed volume is 0.9 m³ and the allowance brings it to 0.945 m³.
3. Enter ₹5,000 per m³ as a demonstration rate. Add the item to see ₹4,725.
4. Add other work, then export CSV before reloading or closing. No entries persist. A zero rate excludes an item from the cost while keeping the quantity.

## Calculation notes

The dimension selector converts linear dimensions only. Fields with explicit units stay fixed. Decimal feet use 3.5 for 3 ft 6 in. Rates use the output units. The default 5% is an editable example. Use project-specific allowances. Quantity displays round to three decimals. Calculations use unrounded quantities and line costs round to paise.

- Concrete multiplies length, width, depth and count. No mix design or material breakdown.
- Blockwork deducts openings in square metres, divides by the block face area including joints, applies extra and rounds up.
- Steel uses circular area × total cut length × 7,850 kg/m³. Supply cut lengths from an approved schedule.
- Tiles divide floor area by tile face area, apply extra and round up to whole boxes. Allow for cuts and pattern separately when setting the percentage.

For preliminary takeoffs only. Verify against drawings and supplier specifications. Rates, tax, transport and labour are up to the estimator.

## Development

The UI and compute function are in index.html. Run python -m pip install playwright and python -m playwright install chromium, then python test.py from this folder. CHROME_PATH can point to a local browser executable.

For a bug report include the work type, inputs with units, expected quantity and actual result. Remove private project information. For changes, add a regression test and explain any new formula or assumption.

Licensed under MIT.
