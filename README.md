# Neuralink Software Engineering Intern, Implant Challenge

## Description

You are given a program `mouse_recorder.py` which listens to a user's mouse events and logs the velocity every 15ms.

## Goal

Your goal is to figure out what the user tried to handwrite with their mouse in the provided `mouse_velocities.csv`.

## Solution

### Installation (First Time Setup)

**Install required dependencies:**

If using `python`:
```bash
pip install numpy Pillow
```

If using `python3`:
```bash
pip3 install numpy Pillow
```

Or install from requirements file:
```bash
pip install -r requirements.txt
# or
pip3 install -r requirements.txt
```

### Step-by-Step Terminal Instructions

1. **Navigate to the challenge directory**:
   ```bash
   cd /Users/prayagpurani/Desktop/challenge
   ```

2. **Install dependencies (if not already installed)**:
   ```bash
   pip install numpy Pillow
   ```
   Or if using `python3`:
   ```bash
   pip3 install numpy Pillow
   ```

3. **Run the solution script**:
   ```bash
   python3 solution.py
   ```
   
   **Note:** Use `python3` if `python` doesn't work, or vice versa.

   This will:
   - Read the velocity data from `mouse_velocities.csv`
   - Reconstruct the mouse trajectory
   - Generate `output.png` and `output_inverted.png`
   - Open `output.png` automatically

3. **View the output**:
   - The image should open automatically in your default image viewer
   - If not, manually open it:
     ```bash
     open output.png
     ```
   - If the text looks upside down, try:
     ```bash
     open output_inverted.png
     ```

4. **Extract the text**:
   - Read the handwritten text from the image
   - The text should be in **ALL UPPERCASE** ASCII characters

5. **Verify your answer**:
   ```bash
   python check_answer.py <YOUR_ANSWER>
   ```
   
   Example:
   ```bash
   python check_answer.py HELLO
   ```

### Quick Command Summary

```bash
# Step 1: Navigate to directory
cd /Users/prayagpurani/Desktop/challenge

# Step 2: Run solution
python solution.py

# Step 3: View output (if not opened automatically)
open output.png

# Step 4: Verify answer (replace YOUR_ANSWER with the text you see)
python check_answer.py YOUR_ANSWER
```

### How It Works

The solution:
1. Reads velocity data from `mouse_velocities.csv` (9,978 data points)
2. Reconstructs the mouse trajectory by integrating velocities
3. Generates high-resolution images showing the handwritten text
4. Opens the image automatically for viewing

### Output Files

- `output.png` - Main output image (check this first)
- `output_inverted.png` - Y-axis inverted version (if first looks upside down)

### Requirements

- Python 3
- Required Python packages:
  - `numpy`
  - `Pillow` (PIL)

If you need to install dependencies:
```bash
pip install numpy Pillow
```

## Submission

Once you have deciphered the user's string, submit it in the appropriate challenge answer field on the submission page.

Be sure to attach your solution as a zip file in the appropriate field on the submission page.

To verify that you found the correct answer before submitting your application, use the `check_answer.py` script that is provided.
**Note**: The answer is an ascii string in ALL UPPERCASE. Make sure to submit it in all uppercase.
