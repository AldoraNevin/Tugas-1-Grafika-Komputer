from vector3 import Vector3

A = Vector3(1, 2, 3)
B = Vector3(4, 6, 3)
C = Vector3(2, 5, 7)

AB = B - A
AC = C - A

normal = AB.cross(AC)

area = 0.5 * normal.magnitude()

print("Titik A:", A)
print("Titik B:", B)
print("Titik C:", C)

print("Vektor AB:", AB)
print("Vektor AC:", AC)

print("Vektor Normal Segitiga:", normal)
print("Luas Segitiga:", area)