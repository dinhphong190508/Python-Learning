#Cho một danh sách các mức nhiệt độ đo được trong ngày từ cảm biến:temps = [28.5, 31.0, 33.2, 29.8, 35.0, 34.1, 27.9, 32.5]Hãy viết chương trình thực hiện các yêu cầu sau:Tìm và in ra vị trí (chỉ số) và giá trị của tất cả các lần đo có nhiệt độ vượt ngưỡng báo động ($> 32.0^\circ\text{C}$).Tìm vị trí của mức nhiệt độ cao nhất (không dùng hàm max() có sẵn, hãy tự viết vòng lặp để rèn tư duy).
temps = [28.5, 31.0, 33.2, 29.8, 35.0, 34.1, 27.9, 32.5]
for i,j in enumerate(temps):
    if j>32.0:
        print(f"Vị trí:{i},Giá trị:{j}")
lon_nhat=temps[0]
for n,m in enumerate(temps):
    if m>lon_nhat:
        lon_nhat=m
        vi_tri_max=n
print(f"Vị trí : {vi_tri_max} với Giá trị :{lon_nhat} là nhiệt độ lớn nhất")



n,m=map(int,input().split()) #n là số tổ , m là số học sinh trong mỗi tổ
bang_diem=[]
for i in range(n):
    diem=list(map(float,input().split()))
    bang_diem.append(diem)

for index,i in enumerate(range(n)):
    tong=0
    for j in range(m):
        tong+=bang_diem[i][j]
    diem_trungbinh=float(tong/m)
    print(f"Tổ{index+1}:{diem_trungbinh}")
for x,y in enumerate(range(n)):
    diem_cao_nhat=bang_diem[y][0]
    for z in bang_diem[y]:
        if z>diem_cao_nhat:
            diem_cao_nhat=z
    print(f"Tổ{x+1}: {diem_cao_nhat} là điểm cao nhất")
for a,b in enumerate(bang_diem):
    dem=0
    for m in b:
        if m >= 9.0:
            dem+=1
    print(f"Tổ{a+1}: có {dem} học sinh đạt điểm trên 9.0")
for c,d in enumerate(bang_diem):
    for k,diem in enumerate(d):
        if diem >= 9.0:
            print(f"học sinh thứ {k+1} của tổ {c+1} đạt Giỏi")





