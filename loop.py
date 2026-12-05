#Task
#The provided code stub reads an integer,n, from STDIN. For all non-negative integers i<n, print i square.

if __name__ == '__main__':
    n = int(input())
    for i in range(n):
        element=i**2
        print(element)
        i+1