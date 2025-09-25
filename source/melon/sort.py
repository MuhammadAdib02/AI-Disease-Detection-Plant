import os
import shutil
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# Set up the image folder path
image_folder = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\melon_no_bg\anthracnose"

# Get the list of images in the folder
image_files = [f for f in os.listdir(image_folder) if f.endswith(('.jpg', '.png', '.jpeg'))]

# Function to handle file movement
def move_file(destination_folder):
    try:
        # Get the current image file path
        file_path = label_file["text"]

        # If the file path is not empty
        if file_path:
            # Get the base file name
            file_name = os.path.basename(file_path)
            
            # Construct the destination file path
            destination_path = os.path.join(destination_folder, file_name)

            # Move the file to the new destination
            shutil.move(file_path, destination_path)
            status_label.config(text=f"Moved {file_name} to {destination_folder}")
            next_image()  # Move to the next image after processing
        else:
            status_label.config(text="No file selected.")
    except Exception as e:
        status_label.config(text=f"Error: {str(e)}")

# Function to load the next image
def next_image():
    global image_files
    if image_files:
        # Load the next image from the list
        next_file = image_files.pop(0)
        file_path = os.path.join(image_folder, next_file)
        label_file.config(text=file_path)

        # Display the image using PIL
        img = Image.open(file_path)
        img = img.resize((800, 800))  # Resize the image to make it bigger (800x800)
        img_tk = ImageTk.PhotoImage(img)

        # Update the image label
        img_label.config(image=img_tk)
        img_label.image = img_tk
    else:
        label_file.config(text="No more images to display.")

# Function to select the image folder (if needed)
def select_folder():
    global image_folder
    image_folder = filedialog.askdirectory(title="Select Folder with Images")
    update_image_list()

# Update the image list from the selected folder
def update_image_list():
    global image_files
    image_files = [f for f in os.listdir(image_folder) if f.endswith(('.jpg', '.png', '.jpeg'))]
    next_image()  # Load the first image when the folder is selected

# Main window setup
root = Tk()
root.title("Image Sorter")
root.geometry("900x1000")  # Adjust window size for larger images

# Label to display the current image path
label_file = Label(root, text="No file selected", width=50, height=2, anchor="w")
label_file.pack(pady=10)

# Label to display the image
img_label = Label(root)
img_label.pack(pady=10)

# Buttons to sort the images
button_downy_mildew = Button(root, text="spider mite", command=lambda: move_file(r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\melon_no_bg\anthracnose\spider"))
button_downy_mildew.pack(fill='x', pady=5)

button_alternaria = Button(root, text="anthracnose", command=lambda: move_file(r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\melon_no_bg\anthracnose\ant"))
button_alternaria.pack(fill='x', pady=5)

button_black_rot = Button(root, text="Downy Mildew", command=lambda: move_file(r"C:\Users\PC\Desktop\Internship\Plant Dengkil\melon\melon_no_bg\anthracnose\down"))
button_black_rot.pack(fill='x', pady=5)

# Status label to show the current operation
status_label = Label(root, text="Select a file to begin.", width=50, height=2, anchor="w")
status_label.pack(pady=10)

# Start the main loop and load the first image
next_image()

# Start the main loop
root.mainloop()
