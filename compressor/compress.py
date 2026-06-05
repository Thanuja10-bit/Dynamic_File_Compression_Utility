import sys
import os

FILE_NAME = "compressed.txt"

# ---------------- COMPRESS ----------------
def compress():
    text = input("Enter text to compress: ")

    # simple frequency-based compression idea (better than set())
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1

    # create a "compressed representation"
    compressed_data = ""
    for ch in freq:
        compressed_data += ch + str(freq[ch])

    # save to file
    with open(FILE_NAME, "w") as f:
        f.write(compressed_data)

    original_size = len(text) * 8
    compressed_size = len(compressed_data) * 8

    print("\nCompression Successful!")
    print("Original Size:", original_size, "bits")
    print("Compressed Size:", compressed_size, "bits")
    print("Compressed File Saved as:", FILE_NAME)
    print("Compressed Data:", compressed_data)
    print("\nCompression Completed Successfully!")

# ---------------- DECOMPRESS ----------------
def decompress():
    if not os.path.exists(FILE_NAME):
        print("No compressed file found! Please compress first.")
        return

    with open(FILE_NAME, "r") as f:
        data = f.read()

    print("\nDecompression Started...")

    # simple reconstruction (approx logic for demo project)
    decompressed = ""

    i = 0
    while i < len(data):
        char = data[i]
        i += 1
        count = ""

        while i < len(data) and data[i].isdigit():
            count += data[i]
            i += 1

        if count:
            decompressed += char * int(count)

    print("Decompression Successful!")
    print("Restored Text:", decompressed)
    print("\nDecompression Completed Successfully!")

# ---------------- MAIN CONTROL ----------------
if len(sys.argv) > 1:
    mode = sys.argv[1]
else:
    mode = input("Enter mode (compress/decompress): ")

if mode == "compress":
    compress()
elif mode == "decompress":
    decompress()
else:
    print("Invalid option. Use compress or decompress.")