#kiểm tra 2 chuỗi đẳng cấu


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
print(kiem_tra_anh_xa(s,t))



