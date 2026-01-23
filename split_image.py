from PIL import Image, ImageFont, ImageDraw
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
    in_filename = "in.jpg"
    num_planes = 8
    lotta_spaces = "                        "

    print("\nCommand line tool for splitting images into their individual bit planes.\nUse argument 'help' for more details.")

    #Handle arguments
    if len(sys.argv) < 2:
        print("\nNo filename given, using 'in.jpg' as default.")

    else:
        for a in sys.argv[1:]:
            if a == "help":
                print("\nThis program takes 2 optional arguments:\n\n\t1: Filename of the input file (will default to 'in.jpg' if not given)\n\t2: Greyscale (add 'g' as an argument to split into greyscale bitplanes)\n\nFor example:\n\tpython split_image.py myfile.jpg  (this will split myfile.jpg into coloured bit planes)\n\tpython split_image.py myfile.jpg g  (this will split myfile.jpg into greyscale bit planes)")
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
        print("Splitting " + in_filename + " to bit planes: row " + str(i) + " / " + str(in_img.height) + lotta_spaces, end="\r")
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
    print("Splitting " + in_filename + " to bit planes: row " + str(in_img.height) + " / " + str(in_img.height) + lotta_spaces)
    print("Finished splitting")

    # print(split_bits[1060][1800])
    # print(split_bits[1070][1770])
    # print(split_bits[1070][1690])
    # exit()

    #Generate and save a new image for each plane
    for i in range(num_planes):
        print("Saving plane images: " + str(i) + " / " + str(num_planes) + lotta_spaces, end="\r")
        #plane_img = np.asarray(Image.new(mode=mode, size=(in_img.width, in_img.height)))
        if grey:
            plane_img = np.full((in_img.height, in_img.width), False)
        else:
            plane_img = np.zeros((in_img.height, in_img.width, 3))

        for m in range(in_img.height):
            for n in range(in_img.width):
                if grey:
                    plane_img[m][n] = bool(int(split_bits[m][n][i]))
                else:
                    pixel = split_bits[m][n]
                    for b in range(3):
                        plane_img[m][n][b] = int(pixel[b][i]) * 255


        Image.fromarray(plane_img).save("plane" + str(i) + ".jpg")

    print("Saving plane images: " + str(num_planes) + " / " + str(num_planes) + lotta_spaces)
    print("Finished generating planes")
