def generate_ascii_art():
    height =21
    width =60
   # Realistic ASCII Art of Magnus Carlsen (shaded version)
height = 22
width = 40

for i in range(height):
    for j in range(width):
        # Hair (darkest)
        if (i == 0 and 12 <= j <= 27) or \
           (i == 1 and 10 <= j <= 29) or \
           (i == 2 and 8 <= j <= 31) or \
           (i == 3 and 7 <= j <= 32) or \
           (i == 4 and 6 <= j <= 33):
            print("@", end="")

        # Face contour
        elif (i >= 5 and i <= 18 and ((j == 6 and i < 17) or (j == 33 and i < 17))):
            print("#", end="")

        # Chin
        elif i == 17 and 8 <= j <= 31:
            print("*", end="")
        elif i == 18 and 10 <= j <= 29:
            print("*", end="")

        # Eyes
        elif (i == 7 and j == 12) or (i == 7 and j == 26):
            print("O", end="")

        # Eyebrows
        elif (i == 6 and 11 <= j <= 13) or (i == 6 and 25 <= j <= 27):
            print("#", end="")

        # Nose
        elif (i == 9 and j == 19) or (i == 10 and j == 19) or (i == 11 and j == 19):
            print("*", end="")

        # Mouth
        elif i == 13 and 15 <= j <= 23:
            print("_", end="")

        # Ears
        elif (i == 9 and j == 5) or (i == 9 and j == 34) or (i == 10 and j == 5) or (i == 10 and j == 34):
            print("#", end="")

        # Neck
        elif i >= 19 and i <= 21 and 17 <= j <= 22:
            print("|", end="")

        # Shading for cheeks & forehead
        elif (i == 5 and 8 <= j <= 31) or (i == 6 and 7 <= j <= 32) or (i == 8 and 9 <= j <= 30) or (i == 9 and 10 <= j <= 29):
            print(".", end="")

        else:
            print(" ", end="")
    print()
