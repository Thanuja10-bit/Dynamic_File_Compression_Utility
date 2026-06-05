from compressor.huffman import build_huffman_tree, generate_codes, decode_text
import sys

# ---------------- COMPRESS ----------------
def compress():
    text = input("Enter text to compress: ")

    if not text:
        print("Empty input!")
        return

    root = build_huffman_tree(text)
    codes = generate_codes(root)

    encoded_text = "".join(codes[ch] for ch in text)

    with open("compressed.txt", "w") as f:
        f.write(encoded_text)

    original_size = len(text) * 8
    compressed_size = len(encoded_text)

    print("\nCompression Successful!")
    print("Original Size:", original_size, "bits")
    print("Compressed Size:", compressed_size, "bits")
    print("Compression Ratio:", round((compressed_size / original_size) * 100, 2), "%")

# ---------------- DECOMPRESS ----------------
def decompress():
    try:
        with open("compressed.txt", "r") as f:
            encoded_text = f.read()

        text = input("Enter original text again (for tree rebuild): ")

        root = build_huffman_tree(text)
        decoded_text = decode_text(encoded_text, root)

        print("\nDecompression Successful!")
        print("Restored Text:", decoded_text)

    except FileNotFoundError:
        print("compressed.txt not found. Please compress first.")

# ---------------- COMMAND HANDLING ----------------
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