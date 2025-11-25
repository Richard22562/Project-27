Number=input("Enter word here:").lower()
i=0
count=0

while(i<len(Number)):
    count+=1
    i+=1
    print(f"There are {count} digits in the number {Number}")