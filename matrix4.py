import math

class Vector3:
    def __init__(self, x=0.0, y=0.0, z=0.0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    def __repr__(self):
        return f"Vector3({self.x}, {self.y}, {self.z})"


class Matrix4:
    def __init__(self, m):
        self.m = m

    @staticmethod
    def identity():
        return Matrix4([
            [1,0,0,0],
            [0,1,0,0],
            [0,0,1,0],
            [0,0,0,1]
        ])

    @staticmethod
    def translation(tx, ty, tz):
        return Matrix4([
            [1,0,0,tx],
            [0,1,0,ty],
            [0,0,1,tz],
            [0,0,0,1]
        ])

    @staticmethod
    def scaling(sx, sy, sz):
        return Matrix4([
            [sx,0,0,0],
            [0,sy,0,0],
            [0,0,sz,0],
            [0,0,0,1]
        ])

    def transform_vector(self, v):
        x = v.x*self.m[0][0] + v.y*self.m[0][1] + v.z*self.m[0][2] + self.m[0][3]
        y = v.x*self.m[1][0] + v.y*self.m[1][1] + v.z*self.m[1][2] + self.m[1][3]
        z = v.x*self.m[2][0] + v.y*self.m[2][1] + v.z*self.m[2][2] + self.m[2][3]

        return Vector3(x, y, z)

    def __repr__(self):
        return f"Matrix4({self.m})"


if __name__ == "__main__":
    v = Vector3(1, 2, 3)

    T = Matrix4.translation(10, 0, 0)
    S = Matrix4.scaling(2, 2, 2)

    print("Original:", v)
    print("Translated:", T.transform_vector(v))
    print("Scaled:", S.transform_vector(v))