# G,K,M,V,W

# patterns_A
def pattern_A(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0  or i==n-3  or j == (n-1)-1 :
                print('*', end=' ')
            else:
                print("  ",end=" ")
        print()
pattern_A(5)

# patterns_B
def pattern_B(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0  or i==n-4 or i==n-1 or j == (n-1)-1 :
                print('*', end=' ')
            else:
                print("  ",end=" ")
        print()
pattern_B(7)

# pattern C
def pattern_c(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0  or i==n-1:
                print('*', end=' ')
            else:
                print("  ",end=" ")
        print()
pattern_c(7)

# pattern D
def pattern_D(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0 or j == (n-1)-1 or i==n-1:
                print('*', end=' ')
            else:
                print("  ",end=" ")
        print()
pattern_D(7)

# pattern_E
def pattern_E(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0 or i == n-4 or i==n-1:
                print('*', end=' ')
            else:
                print("  ",end=" ")
        print()
pattern_E(7)

# pattern_F
def pattern_F(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0 or   i==n-4:
                print('*', end=' ')
            else:
                print("  ",end=" ")
        print()
pattern_F(7)

# pattern_G
def pattern_G(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n-1 or j == 0 or i == n//2 or  (j == n-1 and i >= n//2):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

pattern_G(7)

#pattern_H
def pattern_H(n):
    for i in range(n):
        for j in range(n):
            if j == 0 or j == (n-1)-1 or i == n-4:
                print("*", end="   ")
            else:
                print("    ", end=" ")
        print()

pattern_H(7)

# pattern_I
def pattern_I(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n-1 or j == n-4:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_I(7)

# pattern_J
def pattern_J(n):
    for i in range(n):
        for j in range(n):
            if i == 0  or j == n-4 or (i == n-1 and j<=n//2):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_J(7)

# pattern_K
def pattern_K(n):
    for i in range(n):
        for j in range(n):
            if j == 0 or i + j == (n//2) or i - j == (n//2) :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_K(5)

# pattern_L
def pattern_L(n):
    for i in range(n):
        for j in range(n):
            if j == 0 or i == n-1 :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_L(5)

# patterns_M
def pattern_M(n):
    for i in range(n):
        for j in range(n):
            if j == 0 or j == n-1 :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_M(7)

# pattern_N
def pattern_N(n):
    for i in range(n):
        for j in range(n):
            if j == 0 or j == n-1  or i == j :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_N(7)

# pattern_O
def pattern_O(n):
    for i in range(n):
        for j in range(n):
            if j == 0 or j == n-1  or i == 0 or i == n-1 :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_O(7)

# pattern_p
def pattern_P(n):
    for i in range(n):
        for j in range(n):
            if i==0 or j == 0 or (j==n-1 and i<=n//2) or i==n-4 :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_P(7)

# pattern_Q
def pattern_Q(n):
    for i in range(n):
        for j in range(n):
            if i==0 or i==n-1 or j==0 or j==n-1 or (i==j and i>=n//2):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_Q(7)

# pattern_R
def pattern_R(n):
    for i in range(n):
        for j in range(n):
            if j == 0 or i == 0  or j==n-3 or i == n-4:
                print("*", end=" ")
            else:
                print("   ", end=" ")
        print()
pattern_R(7)

# pattern_S
def pattern_S(n):
    for i in range(n):
        for j in range(n):
            if i==0 or (j==0 and i<=n//2) or i == n-4 or (j==n-1 and i>=n//2) or i==n-1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_S(7)

# pattern_T
def pattern_T(n):
    for i in range(n):
        for j in range(n):
            if i==0  or j==n-4 :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_T(7)

# pattern_U
def pattern_U(n):
    for i in range(n):
        for j in range(n):
            if j==n-1 or i==n-1  or j==0  :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_U(7)

# pattern_V
def pattern_V(n):
    for i in range(n):
        for j in range(n):
            
            # if :
                print("*", end=" ")
            # else:
                print(" ", end=" ")
        print()

pattern_V(7)

# pattern_W
def pattern_W(n):
    for i in range(n):
        for j in range(n):
            
            if j==0 or j==n-1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

pattern_W(7)

# pattern_X
def pattern_X(n):
    for i in range(n):
        for j in range(n):
            if i==j or i+j==n-1 :
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_X(7)

# pattern_Y
def pattern_Y(n):
    for i in range(n):
        for j in range(n):
            if i==0 or (j==0 and i<=n//2) or i == n-4 or (j==n-1 and i>=n//2) or i==n-1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_Y(7)

#pattern_Z
def pattern_Z(n):
    for i in range(n):
        for j in range(n):
            if i==0 or i+j==n-1 or i==n-1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
pattern_Z(7)











