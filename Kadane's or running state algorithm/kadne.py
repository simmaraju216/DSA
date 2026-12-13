# #bruteforce o(n2)
# def maxsuarraysum(arr):
#     n=len(arr)
#     ms=float('-inf')
#     for i in range(n):
#         cs=0
#         for j in range(i,n):
#             cs+=arr[j]
#             ms=max(cs,ms)
#     return ms
# l=[2,3,-8,7,-1,2,3]
# print(maxsuarraysum(l))
# #max subarray sum o(n)
# def maxsubarraysum1(arr):
#     cs=ms=arr[0] #or -float('inf')
#     for i in arr:
#         cs=max(cs+i,i)
#         ms=max(ms,cs)
#     return ms
# l=[2,3,-8,7,-1,2,3]
# print(maxsubarraysum1(l))
#
#
# #circular maximum sum
# def cirmaxsum(arr):
#     csmin,minsum=0,arr[0]
#     csmax,maxsum=0,arr[0]
#     sum=0
#     for i in arr:
#         csmin=min(csmin+i,i)
#         minsum=min(minsum,csmin)
#         csmax=max(csmax+i,i)
#         maxsum=max(maxsum,csmax)
#         sum+=i
#     if maxsum<0:
#         return maxsum
#     return max(maxsum,sum-minsum)
#
# l=[2,3,-8,7,-1,2,3]
# print(cirmaxsum(l))
#
#
# #maxproduct of contiguous subarray
# def maxpro(arr):
#     n=len(arr)
#     cmn=cmx=fmx=arr[0]
#     for i in range(1,n):
#         cmn,cmx=min(cmn*arr[i],cmx*arr[i],arr[i]),max(cmn*arr[i],cmx*arr[i],arr[i])
#         fmx=max(fmx,cmx)
#     return fmx
# s=[-2,6,-3,-10,0,2]
# print(maxpro(s))
#
# #best time to buy and sell single stock
# arr=[7,11,25,1,6,4]
# def maxproduct(arr):
#     bs=arr[0]
#     mp=0
#     for i in arr:
#         bs=min(bs,i)
#         mp=max(mp,i-bs)
#     return mp
# print(maxproduct(arr))
#
#
# #contiuous buy and sell
# def continuous(arr):
#     bs=arr[0]
#     tp=0
#     for i in arr:
#         if i<bs:
#            bs=i
#         else:
#             tp+=i-bs
#             bs=i
#     return tp
# l=[7,1,5,3,6,4]
# print(continuous(l))
#
# #Max +ve difference pair
#
# # longest alternative subarray
# def l_alt_subarray(arr):
#     n=len(arr)
#     c=1
#     ml=0
#     for i in range(1,n):
#         if (arr[i]>0 and arr[i-1]<0) or (arr[i]<0 and arr[i-1]>0):
#             c+=1
#         else:
#             c=1
#         if ml<c:
#             ml=c
#     return ml
#
# l=[2,7,-5,3,-9,-12,15]
# print(l_alt_subarray(l))
#
# # or
#
# def l_alt_subarray(arr):
#     n=len(arr)
#     c=1
#     ml=0
#     for i in range(n-1):
#         if (arr[i]>0 and arr[i+1]<0) or (arr[i]<0 and arr[i+1]>0):
#             c+=1
#         else:
#             c=1
#         ml=max(c,ml)
#     return ml
#
# l=[2,7,-5,3,-9,-12,15]
# print(l_alt_subarray(l))

# max sub rectangle sum [ 1 -2 ]
                    #   [ 4  3 ]   op : 7

# def sub_rectangles(arr):
#     for i in range(n):
#         for j in range(m):
#             for k in range(i,n):
#                 for l in range(j,m):
#                     for r in range(i,k+1):
#                         for c in range(j,l+1):
#                             print(arr[r][c],end=" ")
#                         print()
#                     print()
# l=[]
# n=int(input())
# m=int(input())
# for i in range(n):
#     arr=list(map(int,input().split()))
#     l.append(arr)
# print(l)
# sub_rectangles(l)





def sub_rectangles(arr):
    ms=arr[0][0]
    for i in range(m):
        sa = [0]*n
        for j in range(i,m):
            for k in range(n):
                sa[k]+=arr[k][j]
            cs=0
            for k in sa:
                cs=max(cs+k,k)
                ms=max(ms,cs)
    return ms

l=[]
n=int(input())
m=int(input())
for i in range(n):
    arr=list(map(int,input().split()))
    l.append(arr)
print(l)
print(sub_rectangles(l))
