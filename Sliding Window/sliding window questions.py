def k_sizedlist(l,k):
    ms=0
    for i in range(len(l)-k+1):
        s=0
        for j in range(i,k):
            s+=l[i+1]
        ms=max(ms,s)
    print(ms)
l=[12,24,15,25,32,9,17]
k=3
k_sizedlist(l,k)



def k_sizedlist(l,k):
    ms=0
    s=0
    for i in range(len(l)-k+1):
        s=sum(l[i:i+k])
        if s>ms:
            ms=s
    print(ms)
l=[12,24,15,25,32,9,17]
k=3
k_sizedlist(l,k)

"""
sliding Window
"""
def k_sizedlist(arr,k):
    n=len(arr)
    l=0
    ms=0
    s=0
    for r in range(n):
        s+=arr[r]
        if r-l+1==k:
            ms=max(s,ms)
            s-=arr[l]
            l+=1
    print(ms)

l=[12,24,15,25,32,9,17]
k=3
k_sizedlist(l,k)

def k_sizedlist(arr,k):
    n=len(arr)
    ms=cs=sum(arr[:k])
    for i in range(k,n):
       cs+=arr[i]-arr[i-k]
       ms=max(ms,cs)
    print(ms)

l=[12,24,15,25,32,9,17]
k=3
k_sizedlist(l,k)

"""
first -ve in a window of size k
"""
def firstnegitive(l,k):
    l1=[]
    for i in range(len(l)-k+1):
        for j in range(i,i+k):
            if l[j]<0:
                l1.append(l[j])
                break
        else:
            l1.append(0)
    print(l1)
l=[12,-1,-7,8,-15,30,16,28]
k=3
firstnegitive(l,k)

"""
using sliding window
"""
from collections import deque
def firstnegitive(arr,k):
    n=len(arr)
    l=[]
    dq=deque()
    for i in range(k):
        if arr[i]<0:
            dq.append(i)
    for i in range(k,n):
        if dq:
            l.append(arr[dq[0]])
        else:
            l.append(0)
        while dq and dq[0]<i-k+1:
            dq.popleft()
        if arr[i]<0:
            dq.append(i)
    if dq:
        l.append(arr[dq[0]])
    else:
        l.append(0)
    print(l)
l=[-8, 2, 3, -6, 10]
k=2
firstnegitive(l,k)


"""
1343. Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold
Input: arr = [2,2,2,2,5,5,5,8], k = 3, threshold = 4
Output: 3
"""
class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        n = len(arr)
        c = 0
        cavg = sum(arr[:k])
        if cavg // k >= threshold:
            c += 1

        for i in range(k, n):
            cavg += arr[i] - arr[i-k]

            if cavg // k >= threshold:
                c += 1
        return c