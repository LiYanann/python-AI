#根据传入数据，计算最小、最大、平均值
def date_caculate(*args,**kwargs):
    min_date=min(args)
    max_date=max(args)
    avg_date=sum(args)/len(args)
    return min_date,max_date,avg_date

    

