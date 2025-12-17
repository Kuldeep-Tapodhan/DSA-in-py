def pattern_E(n):
    # Top border
    print('*', end=' ')
    for i in range(n):
        print('# *', end=' ')
    print()
    
    # Upper vertical line
    for i in range(1, n):
        if (i%2==0):
            print('  ' * i + '*')
        else:
            print('  ' * i + '#')    
    
    # Middle horizontal line
    print('  ' * n + '#')
    
    # Lower vertical line (reverse)
    for i in range(n-1, 0, -1):
         if (i%2==0):
            print('  ' * i + '*')
         else:
            print('  ' * i + '#')    
    
    # Bottom border
    print('*', end=' ')
    for i in range(n):
        print('# *', end=' ')
    print()



if __name__=="__main__":
    pattern_E(5)
    