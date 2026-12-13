"""
Anagrams  --o(nlogn)
"""
s=input().lower().replace(" ","")
t=input().lower().replace(" ","")
if len(s)!=len(t):
    print(False)
elif sorted(s)==sorted(t):
    print(True)
else:
    print(False)

"""---------------------------------------------"""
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
s = "listen"
p = "silent"
print(are_Anagram(s,p))
"""------------------------------------------"""
def are_Anagram(s,p):
    if len(s)!=len(p):
        return False
    else:
        lt=[0]*26
        for i in s:
            lt[ord(i)-97]+=1
        for i in p:
            lt[ord(i) - 97]-= 1
        for i in range(26):
            if lt[i]!=0:
                return False
        return True
s = "listen"
p = "silent"
print(are_Anagram(s,p))