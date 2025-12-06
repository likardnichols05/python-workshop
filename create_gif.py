import imageio.v3 as iio

#create a list of the filenames (must be saved in the same folder as code)
filenames = ['hippocorn1.png', 'hippocorn2.png', 'hippocorn3.png', 'hippocorn4.png']
#create an empty list that will store actual image data from files 
images = [ ]

#create for loop to go through file paths and read images using imageio imread() method
for filename in filenames: 
    images.append(iio.imread(filename))

#now we use imwrite() method to turn the image into a gif
iio.imwrite('hippocorn.gif', images, duration = 500, loop = 0)
#this takes in 4 arguments: 
#'team.gif' is the name you want to give your GIF file 
#images is the list containing the image data 
#duration is the length of time each picture should show in the GIF in milliseconds
#loop =0 is how many times the GIF should repeat (0 means loop forever)

#go to terminal and type cd and the filepath of the folder with the images
#cd "C:\Python Workshop\Code"
#now run
