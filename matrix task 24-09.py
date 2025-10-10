# #Check if the given matrix is an identity matrix
def identity_matrix(matrix):
    n=len(matrix)
    for i in range(n):
        for j in range(n):
            if i == j and matrix[i][j]!=1:
                return False
            if i != j and matrix [i][j]!=0:
                return False
    return True

matrix=[
    [1,0,0],
    [0,1,0],
    [0,0,1]
]

if identity_matrix(matrix):
    print("YES", matrix)
    print()
else:
    print("NO")


#Add 2 matrix

def Add_matrix(matrix1,matrix2):
    n=len(matrix1)
    m=len(matrix2)
    result=[]
    for i in range(n):
        row=[]
        for j in range(m):
            row.append(matrix1[i][j]+matrix2[i][j])
        result.append(row)
    return result

matrix1=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

matrix2=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

sum_matrix=Add_matrix(matrix1,matrix2)
print(sum_matrix)


#sum of diagonal elements

def sum_diagonals(matrix):
    n = len(matrix)
    total = 0
    for i in range(n):
        
        total += matrix[i][i]  # sum of main diagonal
    return total

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(sum_diagonals(matrix))

def sum_both_diagonals(matrix):
    n = len(matrix)
    main_diag = 0
    secondary_diag = 0
    
    for i in range(n):
        main_diag += matrix[i][i]             # main diagonal
        secondary_diag += matrix[i][n - 1 - i]  # secondary diagonal
    
    return main_diag, secondary_diag

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

main_diag, secondary_diag = sum_both_diagonals(matrix)
print("Sum of main diagonal:", main_diag)
print("Sum of secondary diagonal:", secondary_diag)


#matrix multiplication

def mul_matrix(matrix1,matrix2):
    n=len(matrix1)
    m=len(matrix2)
    result=[]
    for i in range(n):
        row=[]
        for j in range(m):
            row.append(matrix1[i][j]*matrix2[i][j])
        result.append(row)
    return result

matrix1=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

matrix2=[
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

mul_matrix=mul_matrix(matrix1,matrix2)
print(mul_matrix)

#Transpose Matrix
list5=[
     [1,2,3],
     [4,5,6],
     [7,8,9]
]
for i in range(len(matrix)):
    for j in range(len(list5[i])):
        if i < j: #i > j because we can swap bottom of diagonal or upper of diagonal
            list5[i][j],list5[j][i] = list5[j][i],list5[i][j]

for i in range(len(matrix)):
    for j in range(len(list5[i])):
        print(list5[i][j], end=" ")
    print()