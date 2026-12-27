# Research notes: Fundamental Valuation Engine

Translate operational forecasts and capital structure assumptions into transparent enterprise and equity valuations.

## Methodology
FCFF = EBIT(1-tax) + depreciation - capital expenditure - change in working capital. Revenue compounds using explicit growth rates; working capital is a fixed revenue share. Discount projected cash flows at WACC and value terminal cash flows using FCFF(n)*(1+g)/(WACC-g). Subtract net debt and divide by diluted shares to obtain a per-share estimate. Reverse DCF solves for terminal growth consistent with a supplied valuation, holding other assumptions constant.

## Research evidence
- [Aswath Damodaran, NYU Stern, valuation spreadsheets and teaching models](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/eqspread.htm). DCF, cost of capital and valuation sensitivity provide the framework.
- [SEC EDGAR application programming interfaces](https://www.sec.gov/search-filings/edgar-application-programming-interfaces). Official filing and XBRL access can supply future inputs; the repository does not claim to extract or normalize those filings.

## Interpretation and failure conditions
A tiny WACC-growth spread may create a very large terminal value. Stable growth needs consistent reinvestment and returns on capital. The model does not account for excess cash separately, stock compensation, minority interests, nonoperating assets, leases, options, or tax-loss carryforwards. WACC should use market values and a consistent currency. The sample company is fictional and its value is not an investment price target.

## Next experiment
Build a filing-date-aware SEC XBRL mapping, reconcile statements with 10-Ks, record units and restatements, and compare forecasts to realized cash flows.
