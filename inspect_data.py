import pickle
import numpy as np
import sys

# Correct paths to the off-target data files
data_files = [
    r'C:\Users\Pc\OneDrive\Desktop\CrisprAI\CRISPR_Model\data\paper_data\offtar\hek293t.epiotrt',
    r'C:\Users\Pc\OneDrive\Desktop\CrisprAI\CRISPR_Model\data\paper_data\offtar\k562.epiotrt'
]

total_samples = 0
total_positive = 0

for file_path in data_files:
    print(f"\n{'='*60}")
    print(f"Inspecting: {file_path.split(chr(92))[-1]}")
    print('='*60)
    
    # Try different loading methods
    methods = [
        ('Protocol 0', lambda f: pickle.load(f)),
        ('Protocol 2', lambda f: pickle.load(f, encoding='bytes')),
        ('Latin1', lambda f: pickle.load(f, encoding='latin1')),
        ('ASCII', lambda f: pickle.load(f, encoding='ASCII')),
    ]
    
    for method_name, load_func in methods:
        try:
            print(f"\nTrying method: {method_name}...")
            with open(file_path, 'rb') as f:
                data = load_func(f)
            
            print(f"✅ Success with {method_name}!")
            print(f"Data type: {type(data)}")
            
            # Handle bytes keys (Python 2 pickle)
            if isinstance(data, dict):
                # Convert byte keys to strings
                if any(isinstance(k, bytes) for k in data.keys()):
                    data = {(k.decode() if isinstance(k, bytes) else k): v 
                            for k, v in data.items()}
                
                print(f"\n📋 Dictionary keys: {list(data.keys())}")
                
                # Common keys in DeepCRISPR format
                if 'X' in data or b'X' in data:
                    X_key = 'X' if 'X' in data else b'X'
                    y_key = 'y' if 'y' in data else b'y'
                    
                    X = data[X_key]
                    y = data[y_key]
                    
                    print(f"\n Dataset found!")
                    print(f"  X shape: {X.shape}")
                    print(f"  y shape: {y.shape}")
                    print(f"  Samples: {len(y):,}")
                    print(f"  Positive: {np.sum(y==1):,} ({np.sum(y==1)/len(y)*100:.2f}%)")
                    
                    total_samples += len(y)
                    total_positive += np.sum(y==1)
            
            elif isinstance(data, (tuple, list)):
                print(f"Tuple/List with {len(data)} elements")
                if len(data) >= 2:
                    X, y = data[0], data[1]
                    print(f"  X shape: {X.shape if hasattr(X, 'shape') else len(X)}")
                    print(f"  y shape: {y.shape if hasattr(y, 'shape') else len(y)}")
            
            break  # Success, no need to try other methods
            
        except Exception as e:
            print(f"   Failed: {str(e)[:100]}")
            continue

if total_samples > 0:
    print("\n" + "="*60)
    print("COMBINED DATASET SUMMARY")
    print("="*60)
    print(f"Total samples: {total_samples:,}")
    print(f"Total positive: {total_positive:,} ({total_positive/total_samples*100:.2f}%)")
    print(f"Total negative: {total_samples - total_positive:,}")