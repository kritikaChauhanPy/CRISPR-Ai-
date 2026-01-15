"""
4-CHANNEL sgRNA ENCODING SCHEMA
================================

"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, FancyArrowPatch
from matplotlib.gridspec import GridSpec
import os

print("="*80)
print("CREATING 4-CHANNEL ENCODING SCHEMA FIGURE")
print("="*80)

# Ultra high-quality settings
plt.rcParams['figure.dpi'] = 400
plt.rcParams['savefig.dpi'] = 400
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']
plt.rcParams['font.size'] = 11

os.makedirs('figures/methodology', exist_ok=True)

# Create figure with multiple panels
fig = plt.figure(figsize=(20, 14))
gs = GridSpec(4, 2, figure=fig, hspace=0.4, wspace=0.3)

# ============================================================================
# PANEL A: Example sgRNA Sequence
# ============================================================================
ax1 = fig.add_subplot(gs[0, :])
ax1.axis('off')
ax1.set_xlim([0, 23])
ax1.set_ylim([0, 3])

# Example sequence (actual CRISPR target + PAM)
example_seq = "GTCACCAATCCTGTCCCTAG-NGG"
nucleotides = list("GTCACCAATCCTGTCCCTAGAGG")  # Replace N with A for visualization

# Draw sequence boxes
colors_nuc = {'A': '#E74C3C', 'T': '#3498DB', 'G': '#2ECC71', 'C': '#F39C12'}

for i, nuc in enumerate(nucleotides):
    # Draw box
    color = colors_nuc[nuc]
    rect = FancyBboxPatch((i, 1), 0.9, 1, 
                          boxstyle="round,pad=0.05",
                          facecolor=color, 
                          edgecolor='black', 
                          linewidth=2,
                          alpha=0.7)
    ax1.add_patch(rect)
    
    # Add nucleotide letter
    ax1.text(i + 0.45, 1.5, nuc, 
            ha='center', va='center',
            fontsize=16, fontweight='bold', 
            color='white')
    
    # Add position number
    ax1.text(i + 0.45, 0.5, str(i+1),
            ha='center', va='center',
            fontsize=10, color='gray')

# Add region labels
ax1.text(6, 2.5, 'Seed Region (1-12)', 
        ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='#6C5CE7', alpha=0.3))
ax1.text(16, 2.5, 'Distal (13-20)', 
        ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='#95A5A6', alpha=0.3))
ax1.text(21.5, 2.5, 'PAM', 
        ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='#00B894', alpha=0.3))

ax1.text(11.5, 0.1, 'A. Example sgRNA Sequence (23 base pairs)', 
        ha='center', fontsize=15, fontweight='bold')

# ============================================================================
# PANEL B: One-Hot Encoding Explanation
# ============================================================================
ax2 = fig.add_subplot(gs[1, 0])
ax2.axis('off')
ax2.set_xlim([0, 10])
ax2.set_ylim([0, 10])

# Title
ax2.text(5, 9.5, 'B. One-Hot Encoding Scheme', 
        ha='center', fontsize=14, fontweight='bold')

# Show encoding for each nucleotide
nucleotides_demo = ['A', 'T', 'G', 'C']
encoding = {
    'A': [1, 0, 0, 0],
    'T': [0, 1, 0, 0],
    'G': [0, 0, 1, 0],
    'C': [0, 0, 0, 1]
}

y_start = 8
for i, nuc in enumerate(nucleotides_demo):
    y = y_start - i * 1.8
    
    # Nucleotide box
    rect = FancyBboxPatch((0.5, y-0.3), 0.8, 0.6,
                         boxstyle="round,pad=0.05",
                         facecolor=colors_nuc[nuc],
                         edgecolor='black',
                         linewidth=2,
                         alpha=0.7)
    ax2.add_patch(rect)
    ax2.text(0.9, y, nuc, ha='center', va='center',
            fontsize=16, fontweight='bold', color='white')
    
    # Arrow
    arrow = FancyArrowPatch((1.5, y), (2.5, y),
                           arrowstyle='->', mutation_scale=30,
                           linewidth=2, color='black')
    ax2.add_patch(arrow)
    
    # Encoding vector
    enc = encoding[nuc]
    for j, val in enumerate(enc):
        x = 3 + j * 1.2
        color_box = colors_nuc[nuc] if val == 1 else '#ECEFF1'
        rect = Rectangle((x, y-0.25), 0.5, 0.5,
                        facecolor=color_box,
                        edgecolor='black',
                        linewidth=2,
                        alpha=0.9 if val == 1 else 0.3)
        ax2.add_patch(rect)
        ax2.text(x+0.25, y, str(val),
                ha='center', va='center',
                fontsize=14, fontweight='bold')
    
    # Vector label
    ax2.text(8, y, f'[{enc[0]}, {enc[1]}, {enc[2]}, {enc[3]}]',
            ha='left', va='center', fontsize=11,
            family='monospace')

# Channel labels
channel_labels = ['A', 'T', 'G', 'C']
for j, label in enumerate(channel_labels):
    x = 3 + j * 1.2
    ax2.text(x+0.25, y_start + 0.5, label,
            ha='center', va='center',
            fontsize=12, fontweight='bold',
            color=colors_nuc[label])

ax2.text(5, 0.5, 'Each nucleotide → 4-dimensional binary vector',
        ha='center', fontsize=11, style='italic',
        bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.3))

# ============================================================================
# PANEL C: 4-Channel Matrix Representation
# ============================================================================
ax3 = fig.add_subplot(gs[1, 1])
ax3.axis('off')
ax3.set_xlim([0, 10])
ax3.set_ylim([0, 10])

ax3.text(5, 9.5, 'C. 4-Channel Matrix (23 × 4)', 
        ha='center', fontsize=14, fontweight='bold')

# Show first 5 positions as example
example_positions = nucleotides[:5]
encoded_matrix = []
for nuc in example_positions:
    encoded_matrix.append(encoding[nuc])
encoded_matrix = np.array(encoded_matrix).T

# Draw matrix
cell_width = 0.8
cell_height = 0.8
x_start = 2
y_start = 7

# Channel labels on left
channel_names = ['Channel 0 (A)', 'Channel 1 (T)', 'Channel 2 (G)', 'Channel 3 (C)']
for i, ch_name in enumerate(channel_names):
    y = y_start - i * cell_height
    ax3.text(x_start - 0.5, y - cell_height/2, ch_name,
            ha='right', va='center', fontsize=10,
            fontweight='bold', color=colors_nuc[['A','T','G','C'][i]])

# Position labels on top
for j in range(5):
    x = x_start + j * cell_width
    ax3.text(x + cell_width/2, y_start + 0.3, f'Pos {j+1}',
            ha='center', va='center', fontsize=9)
    ax3.text(x + cell_width/2, y_start + 0.6, example_positions[j],
            ha='center', va='center', fontsize=12, fontweight='bold',
            color=colors_nuc[example_positions[j]])

# Draw cells
for i in range(4):
    for j in range(5):
        x = x_start + j * cell_width
        y = y_start - i * cell_height
        value = encoded_matrix[i, j]
        
        # Cell color
        if value == 1:
            color = colors_nuc[['A','T','G','C'][i]]
            alpha = 0.9
        else:
            color = '#ECEFF1'
            alpha = 0.3
        
        rect = Rectangle((x, y - cell_height), cell_width, cell_height,
                        facecolor=color, edgecolor='black',
                        linewidth=1.5, alpha=alpha)
        ax3.add_patch(rect)
        
        # Value
        ax3.text(x + cell_width/2, y - cell_height/2, str(int(value)),
                ha='center', va='center',
                fontsize=12, fontweight='bold')

# Ellipsis
ax3.text(x_start + 5*cell_width + 0.3, y_start - 2*cell_height, '...',
        ha='center', va='center', fontsize=20, fontweight='bold')

# Dimension annotation
ax3.text(5, 2, 'Full matrix shape: (23 positions × 4 channels)',
        ha='center', fontsize=11, style='italic',
        bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.3))
ax3.text(5, 1, 'Total values: 92 binary features',
        ha='center', fontsize=11, style='italic')

# ============================================================================
# PANEL D: Complete Pipeline Visualization
# ============================================================================
ax4 = fig.add_subplot(gs[2:, :])
ax4.axis('off')
ax4.set_xlim([0, 20])
ax4.set_ylim([0, 8])

ax4.text(10, 7.5, 'D. Complete Encoding Pipeline', 
        ha='center', fontsize=15, fontweight='bold')

# Step 1: Raw sequence
y = 6
ax4.text(2, y+0.5, 'Step 1: Raw Sequence', 
        ha='center', fontsize=12, fontweight='bold')
seq_box = FancyBboxPatch((0.5, y-0.5), 3, 1,
                         boxstyle="round,pad=0.1",
                         facecolor='#E8F5E9',
                         edgecolor='black',
                         linewidth=2)
ax4.add_patch(seq_box)
ax4.text(2, y, 'GTCACCA...AGG',
        ha='center', va='center',
        fontsize=11, family='monospace', fontweight='bold')
ax4.text(2, y-1, '(23 nucleotides)',
        ha='center', fontsize=9, style='italic')

# Arrow 1
arrow1 = FancyArrowPatch((3.5, y), (5.5, y),
                        arrowstyle='->', mutation_scale=30,
                        linewidth=3, color='#2196F3')
ax4.add_patch(arrow1)
ax4.text(4.5, y+0.5, 'One-Hot\nEncode',
        ha='center', fontsize=10, fontweight='bold',
        color='#2196F3')

# Step 2: Matrix
ax4.text(8, y+0.5, 'Step 2: 4-Channel Matrix',
        ha='center', fontsize=12, fontweight='bold')

# Small matrix visualization
matrix_box = FancyBboxPatch((6, y-0.5), 4, 1,
                           boxstyle="round,pad=0.1",
                           facecolor='#FFF3E0',
                           edgecolor='black',
                           linewidth=2)
ax4.add_patch(matrix_box)

# Mini matrix
mini_cell_size = 0.15
for i in range(4):
    for j in range(10):
        x = 6.3 + j * mini_cell_size
        y_cell = y + 0.3 - i * mini_cell_size
        val = np.random.choice([0, 1], p=[0.75, 0.25])
        color = '#4CAF50' if val == 1 else '#ECEFF1'
        rect = Rectangle((x, y_cell), mini_cell_size, mini_cell_size,
                        facecolor=color, edgecolor='gray',
                        linewidth=0.5, alpha=0.8)
        ax4.add_patch(rect)

ax4.text(8, y-1, 'Shape: (23, 4)',
        ha='center', fontsize=9, style='italic')

# Arrow 2
arrow2 = FancyArrowPatch((10, y), (12, y),
                        arrowstyle='->', mutation_scale=30,
                        linewidth=3, color='#2196F3')
ax4.add_patch(arrow2)
ax4.text(11, y+0.5, 'Input to\nModel',
        ha='center', fontsize=10, fontweight='bold',
        color='#2196F3')

# Step 3: Neural Network
ax4.text(15, y+0.5, 'Step 3: Neural Network',
        ha='center', fontsize=12, fontweight='bold')

nn_box = FancyBboxPatch((13, y-0.5), 4, 1,
                       boxstyle="round,pad=0.1",
                       facecolor='#F3E5F5',
                       edgecolor='black',
                       linewidth=2)
ax4.add_patch(nn_box)

# Neural network icon
layers_x = [13.5, 14.2, 14.9, 15.6]
for layer_x in layers_x:
    for node_y in [y-0.2, y, y+0.2]:
        circle = plt.Circle((layer_x, node_y), 0.08,
                          facecolor='#9C27B0', 
                          edgecolor='black',
                          linewidth=1)
        ax4.add_patch(circle)

ax4.text(15, y-1, 'GRU/BiLSTM/CNN-BiLSTM',
        ha='center', fontsize=9, style='italic')

# Properties box
props_y = 3
ax4.text(10, props_y+2, 'Key Properties', 
        ha='center', fontsize=13, fontweight='bold',
        bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.3))

properties = [
    '• Binary representation (0 or 1)',
    '• Exactly one 1 per position (one-hot)',
    '• No ordinal relationship between nucleotides',
    '• Preserves positional information (23 positions)',
    '• Standard input format for sequence models'
]

for i, prop in enumerate(properties):
    ax4.text(10, props_y - i*0.5, prop,
            ha='center', fontsize=10,
            bbox=dict(boxstyle='round', facecolor='white', 
                     edgecolor='gray', alpha=0.5, pad=0.3))

# Add example with actual values
ax4.text(10, 0.5, 'Example: Position 1 (G) → [0, 0, 1, 0]   |   Position 2 (T) → [0, 1, 0, 0]',
        ha='center', fontsize=10, family='monospace',
        bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.5))

plt.suptitle('sgRNA 4-Channel Encoding Schema for Neural Network Input', 
            fontsize=18, fontweight='bold', y=0.98)

plt.savefig('figures/methodology/encoding_schema.png', 
           dpi=400, bbox_inches='tight', facecolor='white')
plt.close()

print("\n✓ Created: figures/methodology/encoding_schema.png")
print("\n" + "="*80)
print("ENCODING SCHEMA FIGURE COMPLETE")
print("="*80)
print("\nThis figure shows:")
print("  • Example sgRNA sequence with regions labeled")
print("  • One-hot encoding explanation for each nucleotide")
print("  • 4-channel matrix representation")
print("  • Complete pipeline from sequence to model input")
print("\nPerfect for Methodology section!")
print("="*80)