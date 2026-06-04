def money_format(money):
    count=len(str(money))
    join=''
    for i in str(money):
        join=join+i
        count=count-1
        if count%3==0:
            join=join+','
    return join[:len(join)-1]