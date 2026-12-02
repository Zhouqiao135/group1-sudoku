def print_pattern(n):
    if n % 2 == 0:
        print('请输入奇数！ ')
        return
    mid = n//2

    for i in range(n):
        k = i if i <= mid else n-1-i

        left="".join(str(n-j) for j in range(k+1))

        if k<mid:
            right=left[::-1]
        else:
            right=left[::-1][1:]
        spaces=" "*(n-len(left)-len(right))

        print(f"{left}{spaces}{right}")
print_pattern(7)