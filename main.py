from vector_math import Vector3

# 1. Mendefinisikan 3 titik segitiga di ruang 3D
A = Vector3(1, 2, 3)
B = Vector3(4, 6, 3)
C = Vector3(2, 5, 7)

# 2. Membuat dua vektor sisi segitiga
AB = B - A
AC = C - A

# 3. Menghitung vektor normal menggunakan cross product
normal = AB.cross(AC)

# 4. Menghitung luas segitiga
area = 0.5 * normal.magnitude()

# 5. Menampilkan hasil
print("Titik A:", A)
print("Titik B:", B)
print("Titik C:", C)

print("Vektor AB:", AB)
print("Vektor AC:", AC)

print("Vektor Normal Segitiga:", normal)
print("Luas Segitiga:", area)