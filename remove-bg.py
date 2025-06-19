import os
import io
from tkinter import Tk, filedialog
from rembg import remove
from PIL import Image

def select_directory(title="Select folder"):
    root = Tk()
    root.withdraw()  # Hide the main window
    folder_selected = filedialog.askdirectory(title=title)
    root.destroy()
    return folder_selected

def remove_background_from_folder(input_folder: str, output_folder: str):
    os.makedirs(output_folder, exist_ok=True)
    valid_extensions = {'.jpg', '.jpeg', '.png'}

    for filename in os.listdir(input_folder):
        if not any(filename.lower().endswith(ext) for ext in valid_extensions):
            continue

        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + '.png')

        with open(input_path, 'rb') as input_file:
            input_data = input_file.read()

        output_data = remove(input_data)

        output_image = Image.open(io.BytesIO(output_data)).convert("RGBA")
        output_image.save(output_path)
        print(f"✔️ Processed: {filename} → {output_path}")

    print("\n✅ All images processed successfully.")

if __name__ == "__main__":
    print("🗂️ Please select the input folder containing images:")
    input_dir = select_directory("Select Input Folder")

    print("📁 Please select the output folder to save results:")
    output_dir = select_directory("Select Output Folder")

    if input_dir and output_dir:
        remove_background_from_folder(input_dir, output_dir)
    else:
        print("❌ Folder selection cancelled.")

