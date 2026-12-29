row = int(input('row: '))
col = int(input('col: '))
val = 1
for i in range(row):
    for j in range (col):
        print(val,end=' ')
        val+=1

        if val>9:
            val=1
    print()

# val = 9
# for i in range(row):
#     for j in range (col):
#         print(val,end=' ')
#         val-=1

#         if val<1:
#             val=9
#     print()

# val = 1
# for i in range(row):
#     for j in range (col):
#         print(val,end=' ')
#         # val-=1

#     print()
#     val+=1


# val = row
# for i in range(row):
#     if val>9<1:
#         val = 9
#     for j in range (col):
#         print(val,end=' ')
    
#     print()
#     val-=1

# for i in range(row):
#     val = col
#     if val>9:
#         val=9
#     for j in range (col):
#         print(val,end=' ')
#         val-=1
#         if val < 1:
#             val=9
#     print()

for i in range(row):
    val = ord('A')+row-1
    for j in range (col):
        print(chr(val),end=' ')
        val-=1
        if val > ord('Z'):
            val=ord('A')
    print()

# for i in range(row):
#     val = ord('A')+col-1
#     for j in range (col):
#         print(chr(val),end=' ')
#         val-=1
#         if val > ord('Z'):
#             val=ord('A')
#     print()