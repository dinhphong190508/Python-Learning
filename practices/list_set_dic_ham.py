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

