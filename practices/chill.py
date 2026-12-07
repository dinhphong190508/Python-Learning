#kiểm tra 2 chuỗi đẳng cấu

'''
#baitoan1:kiểm tra anh xạ 1 chiều
def anh_xa(s,t):
    if len(s) != len(t):
        return False
    dic={}
    for i in range(len(s)):
        if s[i] in dic:
            if dic[s[i]] != t[i]:
                return False
        else:
            dic[s[i]]=t[i]
    return True

def kiem_tra_anh_xa(s,t):
    if anh_xa(s,t) and anh_xa(t,s):
        return True
    return False
s=input()
t=input()
print(kiem_tra_anh_xa(s,t))'''


#kiểm tra một số có phải số SMITH hay không
#số phải là hợp số (không phải là số nguyên tố)
#Tổng các chữ số của $n$ bằng tổng các chữ số của tất cả các thừa số nguyên tố khi phân tích $n$ ra thừa số nguyên tố (tính cả số mũ lặp lại).
'''
#bài toán 1 : kiểm tra là số nguyên tố
def la_so_ngto(n):
    if n<=1:
        return False
    else:
        for i in range(2,n):
            if n%i==0:
                return False
        return True

#bai toan nhỏ 2:tính tổng các chữ số của n:
def tong_chu_so(n):
    tong=0
    for i in str(n):
        tong+=int(i)
    return tong

#bai toan nhỏ 3: phân tích só n ra thừa số nguyên tố 
def tong_chu_so_thua_so_ngto(n):
    d=2
    dic={}
    while d**2<=n:
        while n%d==0:
            if d in dic:       #có thể dùng get cho dic
               dic[d]+=1        # dic[d]=dic.get(d,0)+1
            else:
               dic[d]=1
            n=n//d
        d+=1
    if n>1:
        dic[n]=1
    tong=0
    for x,y in dic.items():
        tong+=y*tong_chu_so(x)
    return tong

def is_smith(n):
    if la_so_ngto(n) or n<=1:
        return False
    else:
        if tong_chu_so(n)==tong_chu_so_thua_so_ngto(n):
            return True
    return False

print(is_smith(378))
print(is_smith(3))
print(is_smith(22))
print(is_smith(12))
'''


       
        
           
        




