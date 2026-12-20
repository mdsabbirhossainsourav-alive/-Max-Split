s = input()
blc = 0
cnt = 0
for ch in s:
    if ch == 'L':
        blc += 1
    else:
        blc -= 1
    if blc == 0:
        cnt += 1
print(cnt)
blc = 0
prt = ""
for ch in s:
    prt += ch
    if ch == 'L':
        blc += 1
    else:
        blc -= 1
    if blc == 0:
        print(prt)
        prt = ""



