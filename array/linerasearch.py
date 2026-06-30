arr=[10,20,30,40,50]
target=5
found=False
for i in range(len(arr)):
    if arr[i]==target:
        print("found")
        found=True
        break
else:
     print("not")