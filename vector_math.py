import math

class Vector3:
    def __init__(self, x=0.0, y=0.0, z=0.0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    def __add__(self, other):
        return Vector3(self.x + other.x,
                       self.y + other.y,
                       self.z + other.z)

    def __sub__(self, other):
        return Vector3(self.x - other.x,
                       self.y - other.y,
                       self.z - other.z)

    def __mul__(self, scalar):
        return Vector3(self.x * scalar,
                       self.y * scalar,
                       self.z * scalar)

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def cross(self, other):
        return Vector3(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def normalize(self):
        mag = self.magnitude()
        if mag == 0:
            return Vector3()
        return Vector3(self.x / mag,
                       self.y / mag,
                       self.z / mag)

    def __repr__(self):
        return f"Vector3({self.x}, {self.y}, {self.z})"

if __name__ == "__main__":
    v1 = Vector3(9, 8, 7)
    v2 = Vector3(4, 5, 6)

    print("Tambah:", v1 + v2)
    print("Dot:", v1.dot(v2))
    print("Cross:", v1.cross(v2))
    print("Magnitude v1:", v1.magnitude())
    print("Normalize v1:", v1.normalize())