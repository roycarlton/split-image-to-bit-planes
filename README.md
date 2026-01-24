# split-image-to-bit-planes
Python scripts for splitting an image into its individual bit planes and reassembling them.
Can handle both RGB and greyscale images.

## How to use
Run split_image.py and include the file name of the image you want to split as an argument (if none is given, the script will default to 'in.png').
The script will assume RGB by default so give 'g' as an argument if you want to split to 1-bit black and white planes.
For example:

`python split_image.py myfile.png`

to split myfile.png into RGB planes, or:

`python split_image.py myfile.png g`

to split myfile.png into 1-bit black and white planes.

Then, if you want to reassemble planes into an image, use reassemble_planes.py
You can specifcy the name of the output file as an argument, otherwise 'out.png' will be used by default.
Similarly, this script assumes we're using RGB planes, but you can add 'g' as an argument if you want to assemble 1-bit black and white planes into a greyscale image.
The file names of each plane must be in the format: plane0.png, plane1.png, ... , plane7.png (the same way they are written by split_image.py)

## Purpose
This is a fun experiment to see how the different bit planes of an image appear and possibly create interesting patterns.
It is also a very useful tool for steganography and information hiding.
For example: if you split an image into it's bit planes, then edit the least significant plane to contain a secret message, when the image is reassembled the message will be undetectable to the eye. This is a secret form of communication because the message is only discoverable to someone who knows to look for it. See the example below:

An image is split into its individual bit planes and the 8th plane is edited to contain a secret message:

<img src="https://hello-room.neocities.org/images/github/plane0.png" height="180" alt="Plane0"><img src="https://hello-room.neocities.org/images/github/plane1.png" height="180" alt="Plane1"><img src="https://hello-room.neocities.org/images/github/plane2.png" height="180" alt="Plane2"><img src="https://hello-room.neocities.org/images/github/plane3.png" height="180" alt="Plane3"><img src="https://hello-room.neocities.org/images/github/plane4.png" height="180" alt="Plane4"><img src="https://hello-room.neocities.org/images/github/plane5.png" height="180" alt="Plane5"><img src="https://hello-room.neocities.org/images/github/plane6.png" height="180" alt="Plane6"><img src="https://hello-room.neocities.org/images/github/plane7.png" height="180" alt="Plane7">

Once the planes are reassembled, the secret message is undetectable to the eye:

<img src="https://hello-room.neocities.org/images/github/out.png" height="300" alt="out.png">
