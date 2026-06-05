with open("output/compressed.bin", "r") as file:
    encoded_text = file.read()

print("Compressed File Read Successfully!")

print("\nEncoded Data Length:")
print(len(encoded_text))