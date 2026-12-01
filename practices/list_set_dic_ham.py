dang_ky = ["SV01", "SV02", "SV01", "SV03", "SV04", "SV02", "SV01", "SV05", "SV03"]
ds_dky=set(dang_ky)
print(ds_dky)
dic_ds={}
for i in dang_ky:
    if i in dic_ds:
        dic_ds[i]+=1
    else:
        dic_ds[i]=1
print(dic_ds)
for x,y in dic_ds.items():
    if y>=2:
        print(f"những sinh viên đăng kí nhiều hơn một lần là :{x} với số lần đky là: {y}")

import math
def la_so_nguyen_to(n):
    flag=True
    if n<2:
        flag = False
    else:
        for i in range(2,int(math.sqrt(n))+1):
            if n%i==0:
                flag=False
                break
    return flag

def tong_chu_so(n):
    tong=0
    s=str(abs(n))
    for i in range(len(str(n))):
        tong+=int(str(s[i]))
    return tong
print(tong_chu_so(123456789))

def loc_so_dac_biet(ds):
    ds_moi=[]
    for i in ds:
        if la_so_nguyen_to(i) and la_so_nguyen_to(tong_chu_so(i)):
            ds_moi.append(i)
    return ds_moi
nums = [1, 2, 11, 13, 17, 19, 23, 29, 31, 37, 41]
print(loc_so_dac_biet(nums))


#kethop
giao_dich = [
    ("Ban phim", 2, 500000),
    ("Chuot", 5, 200000),
    ("Ban phim", 1, 500000),
    ("Tai nghe", 3, 350000),
    ("Chuot", 2, 200000),
    ("Man hinh", 1, 3000000)
]
dic_doanhthu={}
for i in giao_dich:
    ten_sanpham=i[0]
    so_luong=i[1]
    don_gia=i[2]
    thanh_tien=so_luong*don_gia

    if ten_sanpham in dic_doanhthu:
        dic_doanhthu[ten_sanpham]+=thanh_tien
    else:
        dic_doanhthu[ten_sanpham]=thanh_tien #tạo key là ten_sanpham và gia trị là thanh_tien
doanhthu_max=max(dic_doanhthu.values())
for x,y in dic_doanhthu.items():
    if y==doanhthu_max:
        print(f"san phẩm có doanh thu cao nhất là : {x} với doanh thu là: {y}")
ds_gia=list(dic_doanhthu.values())
#ds_gia.sort(reverse=True)
#print(ds_gia)
print(sorted(ds_gia,reverse=True))

#không dùng hàm có sẵn , dùng vòng lặp for để sắp xếp chọn,không dùng cả hàm len
n=0
for m in ds_gia:
    n+=1

for i in range(n-1):
    for j in range(i+1,n):
        if ds_gia[i]<ds_gia[j]:
            tam=ds_gia[i]
            ds_gia[i]=ds_gia[j]
            ds_gia[j]=tam
for x in ds_gia:
    print(x,end=" ")







