def prefix(arr):
    n=len(arr)
    pre=[0]*n
    pre[0]=arr[0]
    for i in range(1,n):
        pre[i]=pre[i-1]+arr[i]
    return pre
def sufix(arr):
    n=len(arr)
    for i in range(1,n):
        arr[i]+=arr[i-1]


#find equilibrium index or find pivot point index
def pivot(arr):
    n=len(arr)
    pre=[0]*n
    pre[0]=arr[0]
    for i in range(1,n):
        pre[i]=pre[i-1]+arr[i]
    suf=[0]*n
    suf[n-1]=arr[n-1]
    for i in range(n-2,-1,-1):
        suf[i]=suf[i+1]+arr[i]
    for i in range(1,n):
        if pre[i]==suf[i]:
            return i
#more efficient approach
def pivoteff(arr):
    n=len(arr)
    ss=sum(arr)
    ps=0
    for i in range(n):
        ss-=arr[i]
        if ps==ss:
            return i
        ps+=arr[i]
    return -1
arr=[1,7,3,6,5,6]
print(pivot(arr))
"""==========================================="""
def sumof_subarray(arr,k):
    n=len(arr)
    st=set()
    ps=0
    st.add(0)
    for i in range(n):
        ps+=arr[i]
        if ps-k in st:
            return True
        st.add(ps)
    return False
l=[15,2,4,8,14,5,10,23]
k=23
print(sumof_subarray(l,k))


"""
count sub array =k
"""
def count_subarray(arr,k):
    pass
l=[3,2,5,7,2,5,1,1,9,-2]
k=7
