import os
import shutil
from tkinter import *
from tkinter import filedialog
from PIL import Image, ImageTk

# Set up the image folder path
image_folder = r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\downy_mildew"

# Get the list of images in the folder
image_files = [f for f in os.listdir(image_folder) if f.endswith(('.jpg', '.png', '.jpeg'))]

# Function to handle file copying
def copy_file(destination_folder):
    try:
        # Get the current image file path
        file_path = label_file["text"]

        if file_path:
            # Get the base file name
            file_name = os.path.basename(file_path)
            destination_path = os.path.join(destination_folder, file_name)

            # Copy the file instead of moving
            shutil.copy(file_path, destination_path)
            status_label.config(text=f"Copied {file_name} to {destination_folder}")
            next_image()  # Move to the next image after processing
        else:
            status_label.config(text="No file selected.")
    except Exception as e:
        status_label.config(text=f"Error: {str(e)}")

# Function to load the next image
def next_image():
    global image_files
    if image_files:
        next_file = image_files.pop(0)
        file_path = os.path.join(image_folder, next_file)
        label_file.config(text=file_path)

        # Display the image using PIL
        img = Image.open(file_path)

        # Resize to 3:4 ratio portrait (example: 600x800)
        img = img.resize((600, 800))

        img_tk = ImageTk.PhotoImage(img)

        # Update the image label
        img_label.config(image=img_tk)
        img_label.image = img_tk
    else:
        label_file.config(text="No more images to display.")

# Main window setup
root = Tk()
root.title("Image Sorter")
root.geometry("700x950")  # Adjust window size for portrait images

# Label to display the current image path
label_file = Label(root, text="No file selected", width=50, height=2, anchor="w")
label_file.pack(pady=10)

# Label to display the image
img_label = Label(root)
img_label.pack(pady=10)

# Buttons to sort the images
button_black_rot = Button(root, text="Black Rot", command=lambda: copy_file(r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\downy_mildew\b"))
button_black_rot.pack(fill='x', pady=5)

button_alternaria = Button(root, text="Alternaria", command=lambda: copy_file(r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\downy_mildew\a"))
button_alternaria.pack(fill='x', pady=5)

button_downy_mildew = Button(root, text="Downy Mildew", command=lambda: copy_file(r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\downy_mildew\d"))
button_downy_mildew.pack(fill='x', pady=5)

button_uncertain = Button(root, text="Uncertain", command=lambda: copy_file(r"C:\Users\PC\Desktop\Internship\Plant Dengkil\kale\downy_mildew\uncertained"))
button_uncertain.pack(fill='x', pady=5)

# Status label to show the current operation
status_label = Label(root, text="Select a file to begin.", width=50, height=2, anchor="w")
status_label.pack(pady=10)

# Start the main loop and load the first image
next_image()
root.mainloop()
