""""""
"""
length longest palindrome builder
"""
def freq(l):
    dic={}
    for i in l:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    print(dic)
    c=0
    for i in dic.values():
        if (i//2)*2==i:
            c+=i
        elif c%2==0 and i%2==1:
            c+=i
        else:
            c+=i-1
    print(c)
l="abccccdd"
freq(l)


def fun(s,p):
    l=[]
    for i in s:  # o(n)
        if i in p:# o(n)
            continue
        else:
            if i not in l:# o(n)
                l.append(i)
    for i in p:# o(n)
        if i in s:# o(n)
            continue
        else:
            if i not in l:# o(n)
                l.append(i)
    print(*l)  # total o(2n**2)
s="characters"
p="alphabets"
fun(s,p)


def fun(s,p):
    lt = [0] * 26
    for i in s:# o(n)
        lt[ord(i) - 97] = 1
    for i in p:# o(n)
        if lt[ord(i)-97]==1:
            lt[ord(i)-97]=-1
        elif lt[ord(i)-97]==0:
            lt[ord(i)-97]=2
    for i in range(len(lt)):# o(n)
        if lt[i]>0:
            print(chr(i+97),end=' ')
 # total o(3n)
s="characters"
p="alphabets"
fun(s,p)