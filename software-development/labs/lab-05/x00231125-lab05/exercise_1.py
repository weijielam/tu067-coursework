"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 5
- Exercise: 1

Program Description: 
Design and develop a program that calculates the area of a circle, and the volume of a sphere given 
the radius. The radius measurement should be input by the user. If a negative value or 0 is given for 
the radius, then output an error message. Use 22/7 as the value for PI. 

Problem Inputs:
- Radius: Float

Problem Outputs:
- Area of Circle: Float
- Volume of Sphere: Float

Algorithm:
- Take Radius as input from user
- Check if radius is negative value or 0 - return error message
- Else calculate area of circle and volume of sphere
- Return area of circle and volume of sphere

Other Information:
- Area of circle and volume returned as tuples. Error message is included in the tuple

Sample Inputs/Outputs:
- area_and_volume(0): {'area': 'ERROR. INVALID RADIUS.', 'volume': 'ERROR. INVALID RADIUS.'}
- area_and_volume(-1): {'area': 'ERROR. INVALID RADIUS.', 'volume': 'ERROR. INVALID RADIUS.'}
- area_and_volume(1): {'area': 3.142857142857143, 'volume': 4.19047619047619}
- area_and_volume(1.5): {'area': 7.071428571428571, 'volume': 14.14285714285714}


"""

PI = 22/7

def area_and_volume(radius):
    if (radius <= 0):
        return { "area": "ERROR. INVALID RADIUS.", "volume": "ERROR. INVALID RADIUS."}
    else:
        area = PI * (radius ** 2)
        volume = (4/3) * PI * (radius ** 3)
        return { "area": area, "volume": volume }
    
if __name__ == "__main__":
    radius = float(input("Enter radius (float): "))
    result = area_and_volume(radius)
    print(result)
