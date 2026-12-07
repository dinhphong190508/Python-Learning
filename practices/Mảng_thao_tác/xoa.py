 #Cho mảng $A$ gồm $N$ số nguyên và một số nguyên $X$. Hãy xóa tất cả các phần tử có giá trị bằng $X$ ra khỏi mảng $A$ mà không tạo thêm bất kỳ List phụ nào 
n,x=map(int,input().split())
a=list(map(int,input().split()))
'''for i in a:
    if i==x:
        a.remove(x)
for m in a:                            KHÔNG ĐƯỢC XOÁ PHẦN TỬ TUỲ TIỆN TRONG VÒNG FOR
    print(m,end=" ")
       '''
i=0
while i < len(a):
    if a[i]==x:
        a.pop(i)
    else:i+=1
for m in a:                         
    print(m,end=" ")
if len(a)==0:
    print("EMPTY")