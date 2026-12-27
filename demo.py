from valuation import *
def run():
    f=forecast(1000,[.08,.07,.05,.04,.03],[.17,.18,.19,.2,.2],.25,.04,.06,.12)
    d=wacc(800,200,.105,.05,.25)
    v=dcf(f["fcff"],d,.025,150,100)
    return {"data":"fictional company, currency units in millions, shares in millions",
            "forecast_revenue":f["revenue"].tolist(),"forecast_fcff":f["fcff"].tolist(),"wacc":d,
            "valuation":v,"discount_grid":[.075,.085,.095,.105],"growth_grid":[.01,.02,.03],
            "per_share_sensitivity":sensitivity(f["fcff"],[.075,.085,.095,.105],[.01,.02,.03],150,100),
            "implied_growth":implied_terminal_growth(v["per_share"],f["fcff"],d,150,100)}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),indent=2,allow_nan=False))
