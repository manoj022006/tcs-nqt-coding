def largest_element(arr,n):
    max=arr[0]
    for i in range(1,n):
        if arr[i]>max:
            max=arr[i]
    return max

if __name__=="__main__":
    arr=[90,50,1,45,98,4,500]
    n=len(arr)
    max=largest_element(arr,n)
    print(f"largest element is {max}")