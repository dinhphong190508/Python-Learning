#n,k=int(input())
#buoc=k%n
#lst=list(map(int,input().split()))

#Đảo ngược toàn bộ danh sách bằng 2 vị trí trai và phai
'''a= [10, 20, 30, 40, 50]
trai=0
phai=4
while trai<phai:
    tam=a[trai]
    a[trai]=a[phai]
    a[phai]=tam
    trai+=1
    phai-=1
print(a)


dong1=input().split()
n=int(dong1[0])
k=int(dong1[1])

buoc_xoay=k%n
if buoc_xoay==0:
    print("Không cầN xoay")
else:
    print(f"cầN xoay {buoc_xoay} buoc")

for i in a:
    print(i,end=" ")
print()
'''

dong1=input().split()
n=int(dong1[0])
k=int(dong1[1])
dong2=list(map(int,input().split()))
if n<1 or k<0:
    print("lỗi")
else:
    k=k%n #cần xoay k bước

#cần phải đảo 3 lần
#lần 1 đảo toàn bộ ,từ 0 đến n-1
    trai=0
    phai=n-1
    while trai<phai:
        tam=dong2[trai]
        dong2[trai]=dong2[phai]
        dong2[phai]=tam
        trai+=1
        phai-=1
    #lần 2 đảo từ 0 đến k-1
    trai=0
    phai=k-1
    while trai < phai:
        tam=dong2[trai]
        dong2[trai]=dong2[phai]
        dong2[phai]=tam
        trai+=1
        phai-=1

    #lần 3 đảo từ k đến n-1
    trai=k
    phai=n-1
    while trai<phai:
        tam=dong2[trai]
        dong2[trai]=dong2[phai]
        dong2[phai]=tam
        trai+=1
        phai-=1

    for m in dong2:
        print(m,end=" ")
    print()


#cú pháp sắp xếp
#import sys
#arr[trai], arr[phai] = arr[phai], arr[trai]
