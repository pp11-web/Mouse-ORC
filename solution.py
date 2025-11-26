#!/usr/bin/env python3
"""
Solution for the Neuralink Mouse Handwriting Challenge.

This script reconstructs handwritten text from mouse velocity data.
"""

import csv
import numpy as np
from PIL import Image, ImageDraw
import subprocess
import sys
import os

def reconstruct_trajectory(data, use_swapped=False, set_vy_zero=False):
    """Reconstruct trajectory from velocity data."""
    x, y = 0, 0
    trajectory = [(0, 0)]
    
    for point in data:
        if use_swapped:
            x += point['velocity_y']
            y += point['velocity_x']
        else:
            x += point['velocity_x']
            if set_vy_zero:
                y += 0  # Set velocity_y to zero as instructed
            else:
                y += point['velocity_y']
        trajectory.append((x, y))
    
    traj = np.array(trajectory)
    traj = traj - traj[0]  # Normalize to start at origin
    return traj

def create_image(traj, filename, width=5000, height=1000, line_width=10):
    """Create a high-resolution image from trajectory."""
    min_x, min_y = traj.min(axis=0)
    max_x, max_y = traj.max(axis=0)
    
    scale_x = (width - 500) / (max_x - min_x) if max_x != min_x else 1
    scale_y = (height - 500) / (max_y - min_y) if max_y != min_y else 1
    scale = min(scale_x, scale_y)
    
    img = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(img)
    
    points = []
    for point in traj:
        px = int((point[0] - min_x) * scale + 250)
        py = int((point[1] - min_y) * scale + 250)
        points.append((px, py))
    
    if len(points) > 1:
        for i in range(len(points) - 1):
            draw.line([points[i], points[i+1]], fill='black', width=line_width)
    
    img.save(filename, dpi=(300, 300))
    return filename

def try_open_image(filename):
    """Try to open image with system default viewer."""
    try:
        if sys.platform == 'darwin':  # macOS
            subprocess.run(['open', filename], check=False)
            return True
        elif sys.platform == 'linux':
            subprocess.run(['xdg-open', filename], check=False)
            return True
        elif sys.platform == 'win32':
            subprocess.run(['start', filename], shell=True, check=False)
            return True
    except:
        pass
    return False

def main():
    # Read the CSV file
    print("="*70)
    print("NEURALINK MOUSE HANDWRITING CHALLENGE - SOLUTION")
    print("="*70)
    print("\nReading mouse_velocities.csv...")
    data = []
    with open('mouse_velocities.csv', 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            data.append({
                'velocity_x': float(row['velocity_x']),
                'velocity_y': float(row['velocity_y'])
            })
    
    print(f"Loaded {len(data)} data points")
    
    # Reconstruct trajectory (standard interpretation)
    print("\nReconstructing trajectory...")
    traj_standard = reconstruct_trajectory(data, use_swapped=False, set_vy_zero=False)
    
    print("Creating high-resolution images...")
    create_image(traj_standard, 'output.png')
    print("  ✓ Saved: output.png")
    
    # Also try with y inverted (common for screen coordinates)
    traj_inv = traj_standard.copy()
    traj_inv[:, 1] = -traj_inv[:, 1]
    create_image(traj_inv, 'output_inverted.png')
    print("  ✓ Saved: output_inverted.png")
    
    print("\n" + "="*70)
    print("SOLUTION COMPLETE")
    print("="*70)
    print("\nOutput images generated:")
    print("  1. output.png (check this first)")
    print("  2. output_inverted.png (if first looks upside down)")
    print("\nThe text should be in ALL UPPERCASE ASCII characters.")
    print("\nAttempting to open output.png...")
    
    # Try to open the image
    if try_open_image('output.png'):
        print("  ✓ Image opened in default viewer")
    else:
        print("  ✗ Could not open image automatically")
        print("  Please open output.png manually")
    
    print("\n" + "="*70)
    print("TO VERIFY YOUR ANSWER:")
    print("="*70)
    print("Once you've identified the text, verify it with:")
    print("  python check_answer.py <YOUR_ANSWER>")
    print("\nExample:")
    print("  python check_answer.py HELLO")
    print("="*70)

if __name__ == '__main__':
    main()
