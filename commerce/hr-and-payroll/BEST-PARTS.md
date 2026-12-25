# Best Parts: HRMS & India Payroll (PF, ESI, TDS, Leave)

What to reuse from each project, found by reading its code. 3 projects: 3 reference only.

Read, not run: these notes say what the code does on the page. Test it before you ship it.

## Start here

| To build | Start from | Why this one | Choose another when |
| :-- | :-- | :-- | :-- |
| Run Indian payroll deductions | **devag7/jantahr** [`packages/backend/src/modules/payroll/engine/statutory.ts:48`](https://github.com/devag7/jantahr/blob/f4127c173a4b95bc03bca114a61f38b937adce65/packages/backend/src/modules/payroll/engine/statutory.ts#L48) (upstream) | Small, separate functions with dated rules. Reference only. | Study frappe/hrms for payroll that is not tied to one country's rules. |
| Spread income tax over the year | **frappe/hrms** [`hrms/payroll/doctype/salary_slip/salary_slip.py:2057`](https://github.com/frappe/hrms/blob/454b953616d6a5e15693e1d3acc3dad192999eae/hrms/payroll/doctype/salary_slip/salary_slip.py#L2057) (upstream) | Handles past tax, bonuses and unpaid days. Reference only. | Study devag7/jantahr for the yearly tax calculation itself. |
| Let admins change tax rules | **horilla-opensource/horilla** [`payroll/methods/tax_calc.py:45`](https://github.com/horilla/horilla-hr/blob/6f5811b7f0395f6279b8156e0d365b73b09711b9/payroll/methods/tax_calc.py#L45) (upstream) | Slabs, rebate and cess are data, and preview uses the same function. Reference only. | Study formula.ts in devag7/jantahr if admins need formulas; it runs no Python. |

## Every project

### devag7/jantahr

**Reference only** · `AGPL-3.0` · link only · [upstream](https://github.com/devag7/jantahr)

HR and payroll for India. The payroll engine is small, plain TypeScript with tests.

- **Indian statutory deductions**: [`packages/backend/src/modules/payroll/engine/statutory.ts:48`](https://github.com/devag7/jantahr/blob/f4127c173a4b95bc03bca114a61f38b937adce65/packages/backend/src/modules/payroll/engine/statutory.ts#L48) (upstream) `calcPF`. PF ceiling by date, including a month where it changes. The same file covers ESI staying active for a contribution period, state professional tax, labour welfare fund and gratuity.
- **Income tax with marginal relief**: [`packages/backend/src/modules/payroll/engine/tax.ts:100`](https://github.com/devag7/jantahr/blob/f4127c173a4b95bc03bca114a61f38b937adce65/packages/backend/src/modules/payroll/engine/tax.ts#L100) (upstream) `computeTax`. Old and new regimes, rebate relief just above the limit, surcharge relief and cess, with slabs that can be replaced by data.
- Use it to: calculate Indian PF, ESI and professional tax; calculate Indian income tax in both regimes; let HR write salary formulas
- Change: Use as a specification and test list. Check every rate and date with the official notice first.
- Watch out: AGPL. Rates are written in code; the file itself says guidance on the PF ceiling change was not issued. I did not check any rate. Professional tax returns 0 if a salary falls in a gap between slabs. In formula.ts, IF works out both branches, so a division by zero in the unused one still fails.

### frappe/hrms

**Reference only** · `GPL-3.0` · link only · [upstream](https://github.com/frappe/hrms)

HR and payroll on Frappe.

- **Monthly tax from a yearly forecast**: [`hrms/payroll/doctype/salary_slip/salary_slip.py:2057`](https://github.com/frappe/hrms/blob/454b953616d6a5e15693e1d3acc3dad192999eae/hrms/payroll/doctype/salary_slip/salary_slip.py#L2057) (upstream) `calculate_variable_tax`. Forecasts the year's income, subtracts tax already paid, and divides by remaining periods, prorated for paid days. Bonuses marked for full tax are taxed in the same month.
- **Pay formula runner**: [`hrms/payroll/doctype/salary_slip/salary_slip.py:1522`](https://github.com/frappe/hrms/blob/454b953616d6a5e15693e1d3acc3dad192999eae/hrms/payroll/doctype/salary_slip/salary_slip.py#L1522) (upstream) `eval_condition_and_formula`. Runs each part's condition and formula in order, makes each result available to later ones, and gives readable errors.
- Use it to: spread yearly income tax over payslips; build pay from admin formulas
- Needs: frappe
- Change: Copy the forecast, less paid, over remaining months method.
- Watch out: GPL-3.0. A file of about 3,000 lines tied to Frappe.

### horilla-opensource/horilla

**Reference only** · `LGPL-2.1` · link only · [upstream](https://github.com/horilla/horilla-hr)

Django HR system with attendance, leave and payroll.

- **Sandbox for tax formulas**: [`payroll/methods/safe_tax_code.py:396`](https://github.com/horilla/horilla-hr/blob/6f5811b7f0395f6279b8156e0d365b73b09711b9/payroll/methods/safe_tax_code.py#L396) (upstream) `run_tax_formula`. Allows only listed syntax and method names, limits built-ins and range size, runs in a thread with a time limit, and is checked both on save and on use.
- **Slab tax with one shared path**: [`payroll/methods/tax_calc.py:45`](https://github.com/horilla/horilla-hr/blob/6f5811b7f0395f6279b8156e0d365b73b09711b9/payroll/methods/tax_calc.py#L45) (upstream) `compute_yearly_tax`. Payslips and the settings preview use the same function, and a broken setup raises an error rather than quietly charging zero tax.
- Use it to: run admin-written tax formulas in Python; calculate slab tax with rebate and cess
- Needs: django
- Change: Prefer a small formula parser over running Python. Reuse the idea of one function for preview and payroll.
- Watch out: LGPL-2.1. A comment says ** is capped, but only pow() is; the ** operator passes the check, so a huge power could still hang the server. Rebate has no marginal relief just above the limit.

---
[← HRMS & India Payroll (PF, ESI, TDS, Leave)](./README.md) · [All best parts](../../BEST-PARTS.md)
