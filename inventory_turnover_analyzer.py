# Inventory Turnover Analyzer
def turnover(cogs,avg_inventory):return cogs/avg_inventory if avg_inventory else 0
def days_in_stock(cogs,avg_inventory):
    t=turnover(cogs,avg_inventory);return 365/t if t else float("inf")
def reorder_point(daily_demand,lead_days,safety_stock):
    return daily_demand*lead_days+safety_stock
def abc_classify(items):
    # items: name -> (unit_cost, annual_units)
    valued=sorted(items.items(),key=lambda kv:kv[1][0]*kv[1][1],reverse=True)
    total=sum(cost*units for cost,units in items.values());running=0;out={}
    for name,(cost,units) in valued:
        running+=cost*units;share=running/total
        out[name]="A" if share<=0.8 else "B" if share<=0.95 else "C"
    return out
if __name__=="__main__":
    items={"Laptop":(55000,120),"Mouse":(800,900),"Keyboard":(1800,500),
           "Cable":(250,2000),"Monitor":(14000,180),"Webcam":(3500,90)}
    classes=abc_classify(items)
    for name,(cost,units) in items.items():
        avg_stock=cost*units/6
        print(f"{name:9s} class {classes[name]} turnover {turnover(cost*units,avg_stock):.1f}x days {days_in_stock(cost*units,avg_stock):.0f}")
    print("Reorder point (20/day, 5-day lead, 40 safety):",reorder_point(20,5,40))
