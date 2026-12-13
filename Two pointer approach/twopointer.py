""""""
"""
Reverse of a list
"""
"""
brautforce approach
"""


def reverse(l):
    n = len(l)
    rev = [0] * n
    for i in range(n):
        rev[i] = l[n - i - 1]
    for i in range(n):
        l[i] = rev[i]
    print(l)


l = [4, 17, 12, 9, 13, 6]
reverse(l)

"""
Two pointer approach
"""


def reverse(l):
    n = len(l)
    s = 0
    r = n - 1
    while s < r:
        l[s], l[r] = l[r], l[s]
        s += 1
        r -= 1
    print(l)


a = [4, 17, 12, 9, 13, 6]
reverse(a)

"""
single pointer
"""


def reverse(l):
    n = len(l)
    for i in range(n // 2):
        t = l[i]
        l[i] = l[n - i - 1]
        l[n - i - 1] = t
    print(l)


l = [4, 17, 12, 9, 13, 6]
reverse(l)


def reverse(l):
    n = len(l) - 1
    for i in range(len(l)):
        if i > n:
            break
        else:
            l[i], l[n] = l[n], l[i]
            n = n - 1
    print(l)


l = [4, 17, 12, 9, 13, 6]
reverse(l)

"""
builtin
"""


def reverse1(l):
    # reverse(l)
    # print(l)
    # or
    l = l[::-1]
    print(l)


l = [4, 17, 12, 9, 13, 6]
reverse1(l)

"""
Reverse of a string
"""
"""
brautforce approach
"""


def rev_str(s):
    n = len(s)
    rev = []
    for i in range(n - 1, -1, -1):
        rev.append(s[i])
    return "".join(rev)


s = "abcdef"
print(rev_str(s))

"""
Two pointer approach
"""


def rev_str(s):
    l = 0
    r = len(s) - 1
    s = list(s)
    while l < r:
        s[r], s[l] = s[l], s[r]
        l += 1
        r -= 1
    return "".join(s)


s = "abcdef"
print(rev_str(s))

"""
builtin
"""


def rev_str(s):
    s1 = reversed(s)
    return "".join(s1)


s = "abcdef"
print(rev_str(s))

"""
String Palindrome or not
"""


def rev_str(s):
    l = 0
    r = len(s) - 1
    while l < r:
        if s[l] != s[r]:
            return False
        l += 1
        r -= 1
    return True


s = "madam"
print(rev_str(s))

"""
Remove Duplicates in an array
"""
"""
Fast and Slow Pointer approach
"""


def remove_dup(arr):
    n = len(arr)
    s = 0
    for f in range(1, n):
        if arr[s] != arr[f]:
            s += 1
            arr[s] = arr[f]
    return arr[:s + 1]


l = [1, 1, 2, 3, 3, 3, 3, 4, 4]
print(*remove_dup(l))
""""""

"""
Moving Zeros
"""
def move_zeros(l):
    n = len(l)
    s = 0
    for f in range(n):
        if l[f]!=0:
            l[s], l[f] = l[f], l[s]
            s+=1
l = [7, 0, 6, 0, 0, 17, 0, 9]
move_zeros(l)
print(l)

"""
pair sum --o(nlogn)
"""
def pair_sum(l,k):
    dic={}
    c=0
    for i in l:
        dic[i]=c
        c+=1
    l.sort()
    r=len(l)-1
    s=0
    while s<r:
        if l[s]+l[r]==k:
            # print(dic[l[s]],dic[l[r]])
            return True
        elif l[s]+l[r]<k:
            s+=1
        else:
            r-=1
    return False

l=[2,17,9,16,12,4,15]
k=27
print(pair_sum(l,k))

"""
o(n)--using extra space
"""
def pair_sum(arr,k):
    st=set()
    for i in arr:
        com=k-i
        if com in st:
            return True
        st.add(i)
    return False
arr=[2,17,9,16,12,4,15]
k=27
print(pair_sum(arr,k))

def pair_sum(arr,k):
    dic={}
    c=0
    for i in arr:
        com=k-i
        if com in dic.keys():
            return True
        dic[i]=c
        c+=1
    return False
arr=[2,17,9,16,12,4,15]
k=27
print(pair_sum(arr,k))


"""
o(m+n)
"""
def make_sortrd(a,b):
    n=len(a)
    m=len(b)
    mer=[]
    l=r=0
    while l<n and r<m:
        if a[l]<b[r]:
            mer.append(a[l])
            l+=1
        else:
            mer.append(b[r])
            r+=1
    while l<n:
        mer.append(a[l])
        l+=1
    while r<m:
        mer.append(b[r])
        r+=1
    for i in range(n):
        a[i]=mer[i]
    for i in range(m):
        b[i]=mer[n+i]
    print (a)
    print(b)
    print(mer)
a=[3,9,17,25,32]
b=[5,7,12,23,27,29]
make_sortrd(a,b)


"""
container with most water
"""
"""
bruteforce approach
"""
def capacity_container(l):
    cap=0
    n=len(l)
    idf = 0
    for i in range(n):
       for j in range(i,n):
          idf=j-i
          a = min(l[i], l[j])
          cap = max(cap, a * idf)
    print(cap)
l=[1,8,6,2,5,4,8,3,7]
capacity_container(l)


def capacity_container(a):
    ma=0
    l=0
    r=len(a)-1
    while l<r:
       cap=(r-l)*min(a[l],a[r])
       ma=max(ma,cap)
       if a[l]<=a[r]:
           l+=1
       else:
           r-=1
    return ma
l=[1,8,6,2,5,4,8,3,7]
print(capacity_container(l))

"""
Traping Rain water
"""
"""
using bruteforce
"""
def rain_water(l):
    n=len(l)
    cap=0
    for i in range(n):
        lmax=rmax=l[i]
        for j in range(0,i):
            lmax=max(lmax,l[j])
        for j in range(i,n):
            rmax=max(rmax,l[j])
        cap+=min(lmax,rmax)-l[i]
    return cap
l=[2,4,3,2,7,2,4,3,6,1,4,3,2,3]
print(rain_water(l))

"""
using Two pointers
"""
def rain_water(arr):
    cap = 0
    lm = arr[0]
    rm = arr[len(arr)-1]
    l = 1
    r = len(arr)-2
    while l <= r:
        if lm <= rm:
            if arr[l] >= lm:
                lm = arr[l]
            else:
                cap += lm - arr[l]
            l += 1
        else:
            if arr[r] >= rm:
                rm = arr[r]
            else:
                cap += rm - arr[r]
            r -= 1
    return cap

l = [2,4,3,2,7,2,4,3,6,1,4,3,2,3]

print(rain_water(l))