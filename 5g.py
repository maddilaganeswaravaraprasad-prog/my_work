# a=int(input("n"))
# b=bin(a)
# print(b[2:])

# p=['p''y''t''h''o''n','and']
# a=p[0]
# print(a)
# a="101"
# s=int(a,2)
# print(s)


# a=input()
# c=' '
# for ch in a:
#     if ch not in c:
#         print(f"{ch}:{a.count(ch)}")
#     c+=ch


# a=input()
# mid=len(a)//2
# print(a[0],a[mid])


# a=input()
# b=input()
# for ch in a:
#     print(ch,end=b)
# print()

# h=int(input("how may do you want to add in the list: "))
# list1=[]
# for i in range (h):
#     c=input("enter the item: ")
#     list1.append(c)
# print(list1)

# a = input()
# n = list(map(int,a.split(',')))
# p = 1
# for num in n: 
#     p *= num
# print(p)
# if p%2==0:
#     print("even")
# else:
#     print("odd")

# a = input().split(',')
# print(a)
# b = list(map(int,a))
# print(b)

# a=int(input("en"))
# dict={}
# ui=0
# for i in range(a):
#     val=input("va")
#     dict1={ui:val}
#     ui+=2
#     dict.update(dict1)
# print(dict)


# s=input().split(",")
# a=int(input())
# b=int(input())
# if a>len(s) or b>len(s):
#     print("index")


# a=int(input("en: "))
# l=[]
# for i in range(a):
#     e=input("element: ")
#     n=list(map(int,e.split(",")))
#     l.append(n)
# print(l)
# print(tuple(l))


# a=int(input("en: "))
# l=[]

# for i in range(a):
#     e=input("element: ")
#     n=list(map(int,e.split(",")))
#     c=0
#     for ch in n:
#         c+=ch
#     n1=c//2
#     l.append(n1)
# print(tuple(l))


# def word():
#     a=int(input("num: "))
#     c=""
#     for i in range(a):
#         b=input("ele: ")
#         c=c+b
#     print(c)
# word()


# keys=input().split(",")
# values=list(map(int,input().split(",")))
# d=dict(zip(keys,values))
# print(d)
# r={}
# for k,v in d.items():
#     if v not in r.values():
#         r[k]=v
# print(r)


# import sympy 
# a=list(map(int,input().split(",")))
# d={}
# for ch in a:
#     if sympy.isprime(ch):
#         d[ch]="prime"
#     else:
#         d[ch]="not"
# print(d)

# a=list(map(int,input("en: ").split(",")))
# d={}
# for ch in a:
#     l=[]
#     for i in range(1,ch+1):
#         if ch%i==0:
#             l.append(i)
#     d[ch]=l
 
# print(d)


# a=list(map(int,input("en: ").split(",")))
# s=[ num for num in a if num%2==0]
# print(s)

# a=input("en: ").split(",")
# l=[ch[0] for ch in a]
# print(l)

# a=list(map(int,input("en: ").split(",")))
# b=list(map(int,input("en2: ").split(",")))
# l=[ch for ch in a for ch1 in b if ch==ch1]
# print(l)

# a=list(map(int,input("en: ").split(",")))
# l=[ch for ch in a if ch%2==0 and ch%3==0]
# print(l)


#s={}
#for i in range(2):
    #name=input()
   # marks=list(map(int,input().split(',')))
    #s[name]={'math':marks[0],'sci':marks[1]}
#print(s)

# keys=input("keys: ").split(',')
# values=list(map(int,input("values: ".split(','))))
# d=dict(zip(keys,values))
# print(d)
# lst=list(map(int,input().split(',')))
# print(lst)
# nes={}
# i=0
# for a in lst:
#     nes[a]={keys[i]:values[i]}
#     i+=1
# print(nes)



# d={"name":"aditya","age":23}
# for k,v in d.items():
#     print(k)
#     print(v)

# a=list(map(int,input("ele:").split(",")))
# d={}
# e=[]
# o=[]
# for ch in a:
#     if ch%2==0:
#         e.append(ch)
#     else:
#         o.append(ch)
# d["even"]=e
# d["odd"]=o
# print(d)

# class keypad:
#     def printSquare(self,n):
#         a={'a':"2",'b':"22",'c':"222",'d':"3",'e':"33",'f':"333",
#            'g':"4",'h':"44",'i':"444",'j':"5",'k':"55",'l':"555",
#            'm':"6",'n':"66",'o':"666",'p':"7",'q':"77",'r':"777",'s':"7777",
#            't':"8",'u':"88",'v':"888",'w':"9",'x':"99",'y':"999",'z':"9999",' ':"0"}
#         res=""
#         for ch in n:
#             res+=a[ch]
#         return res
# obj=keypad()
# n=input("en: ")
# print(obj.printSquare(n))


# class customer:
#     def __init__(self,name,p):
#         self.name=name
#         self.purchase=p
#     def get_name(self):
#         return self.name
#     def get_total_purchase(self):
#         return self.purchase
#     def apply_fees(self,fee_percent):
#         self.purchase+=self.purchase*fee_percent/100


# def print_star():
#     star = [
#         " *     * ",
#         "  *   *  ",
#         "   * *   ",
#         "*********",
#         "   * *   ",
#         "  *   *  ",
#         " *     * "
#     ]
#     for line in star:
#         print(line)

# if __name__ == "__main__":
#     print_star()

# def countsp
# class parent:
#     def number(self):
#         try:
#             n = int(input("en: "))
#         except ValueError:
#             print("invalid input")
#             return
#         if n == 0:
#             print("zero")
#             return
#         sign = "positive" if n > 0 else "negative"
#         parity = "even" if n % 2 == 0 else "odd"
#         if sign == "positive" and parity == "even":
#             print("positive and even")
#         else:
#             print(f"{sign} and {parity}")

# obj = parent()
# obj.number()
# Create a file named data.txt and write 5 lines, then read and print it

# Write to file
# with open("data.txt", "w") as file:
#     file.write("Line 1: Hello, world!\n")
#     file.write("Line 2: This is a sample file.\n")
#     file.write("Line 3: Writing five lines.\n")
#     file.write("Line 4: File handling in Python.\n")
#     file.write("Line 5: End of file.\n")

# Read and print the file
# with open("data.txt", "r") as file:
#     content = file.read()
#     print(content)


# with open("data.txt", "r") as file:
#     lines = file.readlines()
#     print(f"Number of lines in the file: {len(lines)}") 

# with open("data.txt", "r") as file:
#     content = file.read()
#     print(f"Number of characters in the file: {len(content)}") 

# copy content from data.txt to copy.txt

with open("data.txt", "r") as source_file:
    content = source_file.read()
with open("copy.txt", "w") as dest_file:
    dest_file.write(content)    
 