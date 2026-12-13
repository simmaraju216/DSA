""""""
"""
longest substring with out repeating charectors
"""
def maxisubstring(s):
    n=len(s)
    dic={}
    ll=l=0
    for r in range(n):
        if s[r] in dic:
            l=max(l,dic[s[r]]+1)
        dic[s[r]]=r
        ll=max(ll,r-l+1)
    return ll
s="abcbaccbaedfack"
print(maxisubstring(s))

"""

"""
def maxsub_vowelstring(s,k):
    n=len(s)
    st=set(['a','e','i','o','u'])
    c=0
    for i in range(k):
        if s[i] in st:
            c+=1
    maxc=c
    for i in range(k,n):
        if s[i] in st:
            c+=1
        if s[i-k] in st:
            c-=1
        maxc=max(maxc,c)
    return maxc
s='abcaiedef'
print(maxsub_vowelstring(s,3))


"""
minimum size sub arry sum

"""
def minimum_size(arr,t):
    n=len(arr)
    l=0
    cs=0
    minl=n+1
    for r in range(n):
        cs+=arr[r]
        while cs>=t:
            minl=min(minl,r-l+1)
            cs-=arr[l]
            l+=1
    if minl==n+1:
        return 0
    return minl
arr=[2,3,1,2,4,3]
t=7
print(minimum_size(arr,t))

"""

"""
# def existig_minsubstring(s,p):
#     n=len(s)
#     l=0
#     minl=n+1
#     for r in range(n):
#         if i in s[l:r+1]:
#
#
#
# s="ADOBECODEBANC"
# p='ABC'
# existig_minsubstring(s,p)