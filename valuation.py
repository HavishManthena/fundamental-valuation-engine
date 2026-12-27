"""Unlevered cash-flow valuation; all monetary values use consistent units."""
import numpy as np
from scipy.optimize import brentq

def wacc(equity,debt,cost_equity,cost_debt,tax):
    if not np.isfinite([equity,debt,cost_equity,cost_debt,tax]).all() or min(equity,debt,cost_equity,cost_debt)<0 or equity+debt<=0 or not 0<=tax<=1: raise ValueError("invalid capital structure")
    return (equity*cost_equity+debt*cost_debt*(1-tax))/(equity+debt)

def fcff(revenue,margin,tax,da,capex,delta_nwc):
    if not 0<=tax<=1: raise ValueError("invalid tax")
    return np.asarray(revenue,float)*np.asarray(margin,float)*(1-tax)+np.asarray(da)-np.asarray(capex)-np.asarray(delta_nwc)

def forecast(revenue,growth,margin,tax,da_ratio,capex_ratio,nwc_ratio):
    """NWC level is a fixed share of revenue; incremental NWC is invested."""
    growth=np.asarray(growth,float); margin=np.broadcast_to(np.asarray(margin,float),growth.shape)
    if revenue<=0 or growth.ndim!=1 or not len(growth) or (growth<=-1).any() or min(da_ratio,capex_ratio,nwc_ratio)<0: raise ValueError("invalid forecast")
    rev=revenue*np.cumprod(1+growth); dnwc=nwc_ratio*np.diff(np.r_[revenue,rev])
    return {"revenue":rev,"fcff":fcff(rev,margin,tax,rev*da_ratio,rev*capex_ratio,dnwc)}

def dcf(cashflows,discount,terminal_growth,net_debt=0.,shares=1.):
    x=np.asarray(cashflows,float)
    if x.ndim!=1 or not len(x) or not np.isfinite(x).all() or not np.isfinite([discount,terminal_growth,net_debt,shares]).all() or not -1<terminal_growth<discount or discount<=0 or shares<=0 or x[-1]<=0: raise ValueError("invalid DCF assumptions")
    years=np.arange(1,len(x)+1); pv=float(x@(1+discount)**(-years))
    tv=float(x[-1]*(1+terminal_growth)/(discount-terminal_growth)); pvt=tv/(1+discount)**len(x)
    ev=pv+pvt
    return {"enterprise_value":ev,"equity_value":ev-net_debt,"per_share":(ev-net_debt)/shares,"terminal_value_share":pvt/ev if ev!=0 else None}

def sensitivity(cashflows,discounts,growth_rates,net_debt=0.,shares=1.):
    return [[dcf(cashflows,d,g,net_debt,shares)["per_share"] if -1<g<d else None for g in growth_rates] for d in discounts]

def implied_terminal_growth(price,cashflows,discount,net_debt=0.,shares=1.,bounds=(-.1,.06)):
    if not bounds[0]<bounds[1]<discount: raise ValueError("bad search bounds")
    return float(brentq(lambda g:dcf(cashflows,discount,g,net_debt,shares)["per_share"]-price,*bounds))

def multiples(enterprise_value,equity_value,revenue,ebitda,net_income,invested_capital,nopat):
    def ratio(a,b): return float(a/b) if b>0 else None
    return {"ev_sales":ratio(enterprise_value,revenue),"ev_ebitda":ratio(enterprise_value,ebitda),"pe":ratio(equity_value,net_income),"roic":ratio(nopat,invested_capital)}
