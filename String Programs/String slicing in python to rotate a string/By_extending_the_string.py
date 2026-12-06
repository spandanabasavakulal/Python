s = "GeeksforGeeks"
d = 2
ext = s + s
n = len(s)
left = ext[d : d + n]
right = ext[n - d : 2*n - d]
print("Left Rotation:", left)
print("Right Rotation:", right)