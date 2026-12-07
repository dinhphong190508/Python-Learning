#Cho một mảng $A$ gồm $N$ phần tử và một số nguyên dương $K$. Hãy chia mảng thành các đoạn liên tiếp có độ dài $K$ và đảo ngược các phần tử trong từng đoạn đó. Nếu đoạn cuối cùng có ít hơn $K$ phần tử, hãy đảo ngược toàn bộ số phần tử còn lại của đoạn cuối đó.
dong1=input().split()
n=int(dong1[0])
k=int(dong1[1])
a=list(map(int,input().split()))
for i in range(0,n,k):
    trai=i
    phai=i+k-1

    if phai>=n:
        phai=n-1
        
    while trai<phai:
        tam=a[trai]
        a[trai]=a[phai]
        a[phai]=tam
        trai+=1
        phai-=1
for m in a:
    print(m,end=" ")
    
    
    

