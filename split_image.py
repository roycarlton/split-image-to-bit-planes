from PIL import Image
import numpy as np
import sys, os.path

def split_string_to_char_array(s):
    out = []
    for c in s:
        out.append(c)
    return out

if __name__ == "__main__":

    #Default values
    grey = False
    mode = "RGB"
    in_filename = "in.png"
    num_planes = 8
    lotta_spaces = "                        "

    print("\nCommand line tool for splitting images into their individual bit planes.\nUse argument 'help' for more details.")

    #Handle arguments
    if len(sys.argv) < 2:
        print("\nNo filename given, using 'in.png' as default.")

    else:
        for a in sys.argv[1:]:
            if a == "help":
                print("\nThis program takes 2 optional arguments:\n\n\t1: Filename of the input file (will default to 'in.png' if not given)\n\t2: Greyscale (add 'g' as an argument to convert the image to greyscale before splitting)\n\nFor example:\n\tpython split_image.py myfile.png  (this will split myfile.png into coloured bit planes)\n\tpython split_image.py myfile.png g  (this will convert myfile.png into greyscale before splitting)")
            elif a == "g":
                grey = True
                mode = "L"
            else:
                in_filename = a

    #Check input file exists
    if not(os.path.isfile(in_filename)):
        print("\n" + in_filename + " is not a file!\nExiting...")
        exit()

    #Open input image
    in_img = Image.open(in_filename).convert(mode)
    # in_img.show()
    # input()
    
    img_array = np.asarray(in_img)

    split_bits = []

    print()

    #Find the binary representation of each pixel value(s) and save
    for i in range(in_img.height):
        print("Splitting " + in_filename + " to bit planes: row " + str(i+1) + " / " + str(in_img.height) + lotta_spaces, end="\r")
        temp_row = []
        for j in range(in_img.width):
            if grey:
                current_bits = split_string_to_char_array(bin(int(img_array[i][j]))[2:].zfill(8))
            else:
                current_bits = []
                for b in img_array[i][j].tolist():
                    current_bits.append(split_string_to_char_array(bin(int(b))[2:].zfill(8)))
            temp_row.append(current_bits)
        split_bits.append(temp_row)
    #print("Splitting " + in_filename + " to bit planes: row " + str(in_img.height) + " / " + str(in_img.height) + lotta_spaces)
    print("\nFinished splitting")

    # print(split_bits[1060][1800])
    # print(split_bits[1070][1770])
    # print(split_bits[1070][1690])
    # exit()

    #Generate and save a new image for each plane
    if grey:
        for i in range(num_planes):
            print("Saving plane images: " + str(i+1) + " / " + str(num_planes) + lotta_spaces, end="\r")
            #plane_img = np.asarray(Image.new(mode=mode, size=(in_img.width, in_img.height)))
            plane_img = np.full((in_img.height, in_img.width), False)

            for m in range(in_img.height):
                for n in range(in_img.width):
                    plane_img[m][n] = bool(int(split_bits[m][n][i]))

            Image.fromarray(plane_img).convert("1").save("plane" + str(i) + ".png")

    else:
        for i in range(num_planes):
            print("Saving plane images: " + str(i+1) + " / " + str(num_planes) + lotta_spaces, end="\r")
            #plane_img = np.asarray(Image.new(mode=mode, size=(in_img.width, in_img.height)))
            plane_img = np.zeros([in_img.height, in_img.width, 3], dtype=np.uint8)

            for m in range(in_img.height):
                for n in range(in_img.width):
                    pixel = split_bits[m][n]
                    for b in range(3):
                        plane_img[m][n][b] = int(pixel[b][i]) * 255

            Image.fromarray(plane_img).save("plane" + str(i) + ".png")


    #print("Saving plane images: " + str(num_planes) + " / " + str(num_planes) + lotta_spaces)
    print("\nFinished generating planes")
