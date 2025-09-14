# ASCII Image Generator

A Python tool that converts PNG images to ASCII art, perfect for creating text-based images and artwork.

## Features

- Converts PNG images to ASCII art using custom character sets
- Preserves transparency information for better visual results
- Supports line cutting to reduce output size
- Automatically resizes images for optimal ASCII conversion
- Saves output to text file and optionally copies to clipboard

## Installation

This project uses Poetry for dependency management. Install dependencies with:

```bash
poetry install
```

## Make Commands (Alternative Installation)

For easier usage, you can also use the included Makefile:

```bash
# Install dependencies
make install

# Show all available commands
make help

# Run with default settings
make run

# Run with parameters (same as Python script)
make run IMAGE=my_image.png MASK=2 LINES=2 OUTPUT=result.txt
make run CUSTOM_MASK="1234567890" OUTPUT=custom.txt

# Clean output files
make clean

# Check installation
make check
```

### Make Parameters

The Makefile supports the same parameters as the Python script:

- `IMAGE=path/to/image.png` - Input image file
- `LINES=2` - Cut every nth line (0=no cutting)
- `OUTPUT=output.txt` - Output file path
- `MASK=1|2|3` - ASCII mask: 1=detailed, 2=classic, 3=alternative
- `CUSTOM_MASK="@#*"` - Custom ASCII characters (max 10)

## Usage

### Basic Usage

```bash
poetry run python src/ascii-image-generator/ascii-gen.py
```

This will convert the default image (`images/image_default_input.png`) to ASCII art and print it to the console.

### Command Line Arguments

- `-i, --image`: Path to input image file (default: `images/image_default_input.png`)
- `-l, --lines`: Cut every nth line from output (0 = no cutting, default: 0)
- `-o, --output`: Output file path (if not specified, only prints to console)
- `-m, --mask`: Choose predefined ASCII mask (1=detailed, 2=classic, 3=alternative, default: 1)
- `-cm, --custom-mask`: Custom ASCII character mask (max 10 characters)

### Examples

```bash
# Convert default image and print to console
poetry run python src/ascii-image-generator/ascii-gen.py

# Convert specific image file
poetry run python src/ascii-image-generator/ascii-gen.py -i path/to/your/image.png

# Convert image and remove every 2nd line
poetry run python src/ascii-image-generator/ascii-gen.py -l 2

# Convert image and save to specific file
poetry run python src/ascii-image-generator/ascii-gen.py -o my_ascii_art.txt

# Convert specific image, cut lines, and save to file
poetry run python src/ascii-image-generator/ascii-gen.py -i my_image.png -l 3 -o output.txt

# Use different ASCII masks
poetry run python src/ascii-image-generator/ascii-gen.py -m 2  # Classic ASCII
poetry run python src/ascii-image-generator/ascii-gen.py -m 3  # Alternative ASCII

# Use custom ASCII mask
poetry run python src/ascii-image-generator/ascii-gen.py -cm "1234567890"

# Combine all options
poetry run python src/ascii-image-generator/ascii-gen.py -i my_image.png -m 2 -l 2 -o output.txt

# Get help
poetry run python src/ascii-image-generator/ascii-gen.py --help
```

### ASCII Masks

The tool offers different character sets for ASCII conversion:

#### Predefined Masks (`-m` parameter)
- **1 (detailed)**: `▓█#░╠╫╣░▒░` - High detail with Unicode box characters (default)
- **2 (classic)**: `@%#*+=-:. ` - Traditional ASCII characters
- **3 (alternative)**: `@&#*+=-,. ` - Alternative ASCII character set

#### Custom Masks (`-cm` parameter)
- Use your own character set (maximum 10 characters)
- Characters should be ordered from darkest to lightest
- Example: `-cm "1234567890"` or `-cm "@#$%^&*()"`

### Line Cutting Examples

- `-l 0` or no `-l` flag: No line cutting (default)
- `-l 2`: Removes every 2nd line (50% height reduction)
- `-l 3`: Removes every 3rd line (33% height reduction)
- `-l 4`: Removes every 4th line (25% height reduction)

## Output

The tool generates:
- **Console output**: ASCII art is always printed to the console (default behavior)
- **Text file**: Only if `-o` parameter is specified, saves ASCII art to the specified file
- **Line cutting info**: Information about line cutting (if applied)
- **Clipboard**: ASCII art copied to clipboard (if pyperclip is installed)

## Dependencies

- **Pillow**: Image processing and manipulation
- **NumPy**: Array operations for pixel data
- **pyperclip**: Clipboard functionality (optional)

## Configuration

The script uses the following default settings:
- **Input image**: `images/image_default_input.png`
- **Output width**: 80 characters
- **ASCII characters**: `▓█#░╠╫╣░▒░`
- **Transparency threshold**: 50 (pixels with alpha < 50 are rendered as spaces)

## Example Output

<img src="images/image_ascii_out.png" alt="Example Output" width="660" height="600">


## Requirements

- Python 3.13+
- Poetry for dependency management
- PNG image file in the `images/` directory

## Error Handling

The script includes error handling for:
- Missing image files
- Invalid command line arguments
- Missing optional dependencies (pyperclip)
