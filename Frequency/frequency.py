""""""
def fun(s):
    dic={}
    for i in s:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in s:
        if dic[i]!=0:
            print(f"{i}->{dic[i]}")
            dic[i]=0
s="programming"
fun(s)
"""------------------------------------"""
print("-----------frequency of each element-------------")
def freq(l):
    dic={}
    for i in l:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in l:
        if dic[i]!=0:
            print(i,"-->",dic[i])
            dic[i]=0
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
freq(l)
print("-----------k no of times repeated elements----------")
def freq(l,k):
    dic={}
    for i in l:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in l:
        if dic[i]!=0:
            if dic[i]==k:
                print(i,"-->",dic[i])
                dic[i]=0
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
k=2
freq(l,k)


"""
Duplicate elements
"""
print("---------Duplicate elements------------")
def freq(l):
    dic={}
    for i in l:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in l:
        if dic[i]!=0:
            if dic[i]>1:
                print(i,"-->",dic[i])
                dic[i]=0
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
freq(l)

"""
most repeated element in an array
"""
print("------------most repeated element in an array------------")
def freq(l):
    re = 0
    dic={}
    c=0
    for i in l:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in l:
        if dic[i]!=0:
            if dic[i]>c:
                c=dic[i]
                re=i
                dic[i]=0
    print(re, "-->", dic[i])
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
freq(l)

"""
count of duplicates
"""
print("---------count of duplicates in array---------")
def freq(l):
    dic={}
    c=0
    for i in l:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    for i in l:
        if dic[i]!=0:
            if dic[i]>1:
                c+=1
                # print(i,"-->",dic[i])
                dic[i]=0
    print(c)
l=[2,2,2,3,6,9,4,9,6,3,5,7,2,1]
freq(l)

""""""
"""-------------------------------------------"""
print("---------------------------------")
"""
Duplicates in an array
all array elements must less then or equals to k value and length of arr=k
if duplicates present must 2 times
"""
print('''Duplicates in an array
all array elements must less then or equals to k value and length of arr=k
if duplicates present must 2 times''')
def dup(l):
    res=[]
    for i in l:
        i=abs(i)
        if l[i-1]<=0:
            res+=[i]
        else:
            l[i-1]=-l[i-1]
    return res

l=[4,3,2,7,8,2,3,1]
k=8
print(*dup(l))

