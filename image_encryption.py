
from PIL import Image

def encrypt_decrypt_image(input_path, output_path, key):

    if key < 1 or key > 255:
        print("Key must be between 1 and 255")
        return

    # Open the image
    image = Image.open(input_path).convert("RGBA")

    pixels = image.load()

    # Apply XOR operation to every pixel
    for y in range(image.height):
        for x in range(image.width):

            r, g, b, a = pixels[x, y]

            # Encrypt or decrypt RGB values
            pixels[x, y] = (
                r ^ key,
                g ^ key,
                b ^ key,
                a
            )

    # Save the processed image
    image.save(output_path, "PNG")

    print("Image processed successfully!")
    print("Saved as:", output_path)


print("===== IMAGE ENCRYPTION TOOL =====")
print("1. Encrypt Image")
print("2. Decrypt Image")

choice = input("Enter your choice (1 or 2): ")

input_file = input("Enter image file path: ")
output_file = input("Enter output file name: ")

key = int(input("Enter secret key (1-255): "))

if choice == "1":
    encrypt_decrypt_image(input_file, output_file, key)

elif choice == "2":
    encrypt_decrypt_image(input_file, output_file, key)

else:
    print("Invalid choice!")
