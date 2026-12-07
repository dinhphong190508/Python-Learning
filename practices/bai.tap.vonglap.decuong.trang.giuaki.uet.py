#Viết chương trình Python sử dụng một trong 2 loại vòng lặp for hoặc while để tính tống các số nguyên từ 1 đến n. (n <= 1000)
'''
tong=0
for i in range(1,n+1):
    tong+=i
print(tong)
'''

#VIết chương trình nhập vào một số tới khi được một số nguyên dương thì thôi. Kiểm tra số này có phải là số nguyên tố hay không?
'''
while True:
    n=int(input())
    if n>0:
        break
flag=True
if n==1:
    flag=False
else:
    for i in range(2,n):
        if n%i==0:
            flag=False
            break
    else:
        flag=True
if flag==True:
    print("Yes")
else:
    print("No")
    '''

 
#Viết chương trình tính giai thừa của một số nguyên n cho trước (n!=1×2×…×n) với 0 < n < 100.
'''n=int(input())
if n<=0 or n>=100:
    exit()
else:
    tich=1
    for i in range(1,n+1):
        tich=tich*i
print(tich)'''

#viết chương trình nhập vào một số nguyên n và in ra màn hình số chữ số (trừ dấu) của số đó. Không dùng kiểu dữ liệu string.
'''n=int(input())
dem=0
if n==0:
    dem=1
else:
    while abs(n) !=0 :
        dem+=1
        n=(abs(n))//10
    print(dem)
'''

#Hãy viết một chương trình nhận vào một số nguyên dương n và một dãy gồm n số nguyên. Nếu n số nguyên đó có số 42 thì in ra màn hình dòng chữ "I′ve found the meaning of life!", ngược lại in ra dòng chữ "It′s a joke!"
'''n=int(input())
a=list(map(int,input().split()))
for i in a:
    if i==42:
        print("I have found the meaning of life!")
        break
else:
    print("It is a joke!")'''

#Nhập hai số nguyên dương a, b (a ≤ b). Hãy tính tổng các số nguyên tố trong đoạn [a, b]. Mỗi dòng là một bộ test (a b)."
#kết hợp while và try except để nhập nhiều bộ
'''
while True:
    try:
        a,b=map(int,input().split())
    except EOFError:  #nếu không còn dữ liệu gì nhập thì thoát vòng lặp////muốn kết thúc nhận CIRL Z rồi ấn enter
        break


def is_so_ngto(n):
    if n<=1:
        return False
    else:
        for i in range(2,n):
            if n%i==0:
                return False
        return True
tong=0
for j in range(a,b+1):
    if is_so_ngto(j):
        tong+=j
print(tong)
'''

#Nhập vào số nguyên dương n (n ≥ 2). Hãy in ra ước số nguyên tố lớn nhất của n."
'''n=int(input())
d=2
dic={}                                               uoc_max
while d**2<=n:
    while n%d==0:
        dic[d]=dic.get(d,0)+1           #nếu không dùng dic: thì uoc_max=d   vì d được tăng dần dần khi thoả mãn n chia hêt
        n=n//d
    d+=1
if n>1:
    dic[n]=1
uoc_max=max(dic.keys())
print(uoc_max)
'''

#Nhập số nguyên dương n. Lặp lại phép toán n = n + reverse(n) cho đến khi n là số đối xứng (palindrome). In ra số bước và giá trị palindrome thu được.
#số đối xứng là số khi đọc từ trái sang phải hay phải sang trái sẽ giống nhau
# REVERSER(n) là đảo ngược các chữ số của n ví dụ 321 thành 123 ( CHỈ DÙNG CHO STRING)
'''
#bài toán 1:hàm đảo ngược 
def reverse_number(n):
    n=str(n)
    return int((n[::-1]))

#bài toán :hàm kiểm tra số đối xứng
def is_palindrome(n):
    #if n==reverse_number(n):
        #return True
   # return False
   return n==reverse_number(n)
#bài toán nhỏ 3:xây dụng vòng lăp
n=int(input())
buoc=0
while not is_palindrome(n) :
    n=n+reverse_number(n)
    buoc+=1
print(buoc,n)
    '''

#Nhập vào số nguyên dương n. In ra tất cả các số chính phương ≤ n có các chữ số đôi một khác nhau (in theo thứ tự tăng dần, cùng hàng, cách nhau bởi một dấu cách). Nếu không có, in ra (no number)
def ktra_doi_mot_khac_nhau(n):
    n=str(n)
    for i in range(len(n)):
        for j in range(int(i)+1,len(n)):
            if n[j]==n[i]:
                return False
    return True
    #return len(n)==len(str(n))
 
def is_so_chinh_phuong(n):
    d=0
    while d**2<=n:
        if d**2==n:
            return True
        d+=1
    return False

n=int(input())
ds=[]
for i in range(n):
    if ktra_doi_mot_khac_nhau(i) and is_so_chinh_phuong(i):
        ds.append(i)
if len(ds) ==0:
    print("no number")
else:
    #print(ds.sort())  ds.sort() nó sẽ sắp xếp tại chỗ và trả về none
    ds.sort()
    print(*ds)  #dùng *ds để giải nén và in các phần tử cùng hàng





