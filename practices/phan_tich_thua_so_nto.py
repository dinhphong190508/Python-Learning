#bài toán nhỏ 1:tìm xem một số n chia hết cho d bao nhiêu lần
'''n=int(input())
d=int(input())
dem=0 #đây sẽ là số mũ trog bài toán lớn chúng ta cần làm
while n%d==0:
    dem+=1
    n=n//d
print(dem,n)'''

#bài toán 2:tìm tất cả thừa số nguyên tố
#kết hợp bài 1 để in với số mũ tương ứng
'''n=int(input())
d=2
while d**2<=n:
    if n%d==0:
        dem=0
        while n%d==0:
            dem+=1
            n=n//d
        print(d,dem)
    d+=1
if n>1: #thử lý thừa số nguyên tố cuối cùng còn sót nếu có
    print(n,1)'''

#bài toán nhỏ 3:Viết hàm phan_tich_thua_so(n) nhận vào một số nguyên dương $N$ ($N \ge 2$) và trả về (return) một Dictionary có dạng {thừa_số: số_mũ} (Ví dụ: với N = 60, hàm trả về {2: 2, 3: 1, 5: 1}).
#nhập n , trả về thừa số và số mũ dưới dạng dict
'''n=int(input())
dic={}
d=2
while d**2<=n:
    if n%d==0:
        dem=0
        while n%d==0:
            dem+=1
            n=n//d
        dic[d]=dem
    d+=1
if n>1:
    dic[n]=1
for a ,b in dic.items():
    print(f"{a}^{b}",end=" ")'''


#code hoàn chỉnh bài toán phân tích một số ra thừa số nguyên tố
def phan_tich_ra_thua_so_nguyento(n):
    dic={}
    d=2
    while d**2<=n:
        if n%d==0:
            dem=0
            while n%d==0:
                dem+=1
                n=n//d
            dic[d]=dem
        d+=1
    if n>1:
        dic[n]=1
    return dic
n=int(input())
ket_qua=phan_tich_ra_thua_so_nguyento(n)
for a ,b in ket_qua.items():
    print(f"{a}^{b}",end=" ")