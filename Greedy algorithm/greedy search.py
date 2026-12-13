# class It:
#     def __init__(self,value,tw,pk):
#         self.val=value
#         self.tw=tw
#         self.pk=pk
# class solution:
#     def total_item(self,titems,tw,w):
#         lt=[]
#         for i in range(len(tw)):
#             lt.append(It(titems[i],tw[i],titems[i]/tw[i]))
#         print(lt)
# a=solution()
# a.total_item(5,5)

"""
gas station circuit
"""
def gas_station(gas,dic):
    if sum(dic)>sum(gas):
        return -1
    st=c=0
    for i in range(len(gas)):
        c+=gas[i]-dic[i]
        if c<0:
            st=i+1
            c=0
    return st
fuel=[4,1,2,3,5] # sum 15
distance=[2,3,5,1,2] # sum 13

print('index = ',gas_station(fuel,distance))