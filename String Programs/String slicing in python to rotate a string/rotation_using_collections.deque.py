from collections import deque
s = "GeeksforGekks"
d = 2
dq = deque(s)
#Left Rotation
dq.rotate(-d)
left = ''.join(dq)

#Right Rotation
dq.rotate(d)
dq.rotate(d)
right = ''.join(dq)
print("Left Rotation:", left)
print("Right Rotation:", right)