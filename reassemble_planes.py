from PIL import Image
import numpy as np
import sys, os.path

if __name__ == "__main__":
    
    #Default values
    num_planes = 8
    plane_name = "plane"
    grey = False
    mode = "RGB"
    out_filename = "out.png"
    lotta_spaces = "                        "

    print("\nCommand line tool for assembling bit planes to construct an image.\nPlane images must be named 'plane0.png' to 'plane7.png'\nUse argument 'help' for more details.")

    #Handle arguments
    if len(sys.argv) < 2:
        print("\nNo filename given, using '" + out_filename + "' as default.")

    else:
        for a in sys.argv[1:]:
            if a == "help":
                print("\nThis program takes 2 optional arguments:\n\n\t1: Filename of the output file (will default to '" + out_filename + "' if not given)\n\t2: Greyscale (add 'g' as an argument to assemble black and white planes into a greyscale image)\n\nFor example:\n\tpython reassemble_planes.py myfile.png  (this will assemble planes 0-7 into myfile.png)\n\tpython reassemble_planes.py myfile.png g  (this will assemble black and white planes 0-7 into greyscale image myfile.png)")
            elif a == "g":
                grey = True
                mode = "1"
            else:
                out_filename = a

    #Check all plane images exist
    for i in range(num_planes):
        if not(os.path.isfile(plane_name + str(i) + ".png")):
            print("\n" + plane_name + str(i) + ".png does not exist!")
            print("All plane images to be reassembled must have filenames 'plane0.png' to 'plane7.png'\n")
            exit()

    #Get height and width of planes
    plane_img = Image.open("plane0.png")
    height = plane_img.height
    width = plane_img.width

    #Check all plane images are the same size
    plane_imgs = []
    for i in range(num_planes):
        temp_plane_img = Image.open(plane_name + str(i) + ".png")
        if (temp_plane_img.height != height or temp_plane_img.width != width):
            print("\nAll frame images must be the same size!")
            exit()
        else:
            plane_imgs.append(np.asarray(temp_plane_img.convert(mode)))

    print()

    #Combine black and white planes into greyscale image
    if grey:
        out_img = np.zeros([height, width], dtype=np.uint8)
        for i in range(num_planes):
            print("Combining planes: " + str(i+1) + " / " + str(num_planes) + lotta_spaces, end="\r")
            
            for m in range(height):
                for n in range(width):
                    out_img[m][n] += int(plane_imgs[i][m][n]) * (2**(7-i))

        print("\nFinished combining planes")

        Image.fromarray(out_img).save(out_filename)


    #Combine RGB planes into RGB image
    else:
        out_img = np.zeros([height, width, 3], dtype=np.uint8)
        for i in range(num_planes):
            print("Combining planes: " + str(i+1) + " / " + str(num_planes) + lotta_spaces, end="\r")

            for m in range(height):
                for n in range(width):
                    for c in range(3):
                        out_img[m][n][c] += (plane_imgs[i][m][n][c]//255) * (2**(7-i))

        print("\nFinished combining planes")

        Image.fromarray(out_img).save(out_filename)