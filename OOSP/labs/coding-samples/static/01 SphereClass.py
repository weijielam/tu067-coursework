import math
class SphereClass:

    @staticmethod
    def volume_of_sphere(radius_in):
        return (4/3)*math.pi*(radius_in ** 3)

    @staticmethod
    def mass_of_sphere(radius_in, density_in):
        return SphereClass.volume_of_sphere(radius_in)*density_in


print(SphereClass.volume_of_sphere(20))
print(SphereClass.mass_of_sphere(10,10))