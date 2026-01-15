import os

file_path = r'C:\Users\Pc\OneDrive\Desktop\CrisprAI\CRISPR_Model\data\paper_data\offtar\hek293t.epiotrt'

print(f"Checking file: {file_path}")
print(f"File size: {os.path.getsize(file_path) / (1024*1024):.2f} MB")

# Read first 100 bytes to check format
with open(file_path, 'rb') as f:
    header = f.read(100)
    
print("\n" + "="*60)
print("First 100 bytes (hex):")
print("="*60)
print(header.hex()[:200])

print("\n" + "="*60)
print("First 100 bytes (text, ignore errors):")
print("="*60)
print(header.decode('latin1', errors='ignore'))

# Check if it's gzipped
if header[:2] == b'\x1f\x8b':
    print("\n✅ File is GZIP compressed!")
    
    import gzip
    print("\nTrying to decompress...")
    try:
        with gzip.open(file_path, 'rb') as f:
            decompressed_header = f.read(100)
        print("✅ Decompression successful!")
        print("\nDecompressed header (text):")
        print(decompressed_header.decode('latin1', errors='ignore'))
    except Exception as e:
        print(f"❌ Decompression failed: {e}")

# Check if it's HDF5
elif header[:8] == b'\x89HDF\r\n\x1a\n':
    print("\n✅ File is HDF5 format!")
    
# Check for numpy format
elif header[:6] == b'\x93NUMPY':
    print("\n✅ File is NumPy format!")