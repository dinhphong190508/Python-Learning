#: Cho một danh sách các số nguyên A gồm N phần tử. Hãy nén danh sách này bằng cách thay thế các đoạn phần tử giống nhau đứng liên tiếp bằng cặp 
#thay thế bằng cấp [ giá trị ,số phần tử liên tiếp]


#dùng extend nó sẽ tự động tách các phần tử trong list mới rồi cho vào list cũ chứ không cho thành cặp
'''n=int(input())
if n==0:
    print([])
else:
    ds=[]
    i=0
    a=list(map(int,input().split()))
    gia_tri_hien_tai=a[0]
    dem=1
    for i in range(1,n):
        if a[i]==gia_tri_hien_tai:
            dem+=1
        else:
            ds.append([gia_tri_hien_tai,dem])
            gia_tri_hien_tai=a[i]
            dem=1
    #chú ý còn phần tử cuối cùng vì vòng lặp dừng khi gặp nó
    ds.append([gia_tri_hien_tai,dem]) #lưu phần tử cuối
    print(ds)'''

n=int(input())
ds=[]
if n!=0:
    a=list(map(int,input().split()))
    
    i=0

    while i<n:
        gia_tri=a[i]
        dem=0
        while i<n and a[i]==gia_tri:
            dem+=1
            i+=1
        ds.append([gia_tri,dem])
    print(ds) 
else:print(ds)




