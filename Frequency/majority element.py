"""
"""

"""
majority element---len(array)//2<mele count
"""
def fun(s):  # o(n**2)
    n=len(s)
    for i in range(n):
        c=0
        for j in range(n):
            if s[i]==s[j]:
                c+=1
        if c>n//2:
            return s[i]
    return -1
s=[12,2,7,4,2,6,7,13,12,7,7,7,7,7,7]
print(fun(s))

"""
majority element--o(n)
"""
def fun(s):
    dic={}
    mele=0
    for i in s:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in s:
        if dic[i]!=0:
            if dic[i]>(len(s))//2:
                mele=i
                # print(f"{i}->{dic[i]}")
                dic[i]=0
    if mele>0:
        return mele
    else:
        return -1
s=[12,2,7,4,2,6,7,13,12,7,7,7,7,7,7]
print(fun(s))

"""
majority element--o(n)
"""
def fun(s):
    dic={}
    for i in s:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
        if dic[i]>len(s)//2:
            return i
    return -1
s=[12,2,7,4,2,6,7,13,12,7,7,7,7,7,7]
print(fun(s))
"""
Boyer-Moore Majority Vote Algorithm.
"""
def fun(s):
    n=len(s)
    can,co=-1,0
    for i in s:
        if co==0:
            can=i
            co+=1
        elif can==i:
            co+=1
        else:
            co-=1
    co=0
    for i in s:
        if i==can:
            co+=1
    if co>n//2:
        return can

s=[12,2,7,4,2,6,7,13,12,7,7,7,7,7,7]
print(fun(s))
