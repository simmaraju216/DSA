def are_Anagram(s,p):
    if len(s)!=len(p):
        return False
    else:
        dic={}
        for i in s:
            if i in dic:
                dic[i] += 1
            else:
                dic[i] = 1
        for i in p:
            if i in dic:
                dic[i] -= 1
            else:
                dic[i] = -1
        for i in dic.values():
            if i !=0:
                return False
        return True

def count_anagram(s,p):
    c=0
    k=len(p)
    for i in range(len(s)-k+1):
        if are_Anagram(s[i:i+k],p):
            c+=1
    print(c)

s="forxxorfoxdofr"
p="for"
count_anagram(s,p)


def count_anag(s,p):
    n=len(s)
    m=len(p)
    dic={}
    for i in p:
        if i in dic:
            dic[i]+=1
        else:
            dic[i]=1
    c=l=0
    for r in range(n):
        if s[r] in dic:
            dic[s[r]]-=1
        if r-l+1==m:
            b=True
            for val in dic.values():
                if val!=0:
                    b=False
                    break
            if b:
                c+=1
            if s[l] in dic:
                dic[s[l]]+=1
            l+=1
    print(c)


s="forxxorfoxdofr"
p="for"
count_anag(s,p)