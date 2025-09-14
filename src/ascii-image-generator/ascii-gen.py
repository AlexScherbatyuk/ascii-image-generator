from PIL import Image
import numpy as np
import argparse
import os

def main():
    # Define predefined ASCII character masks
    masks = {
        1: "▓█#░╠╫╣░▒░",  # Default - detailed
        2: "@%#*+=-:. ",  # Classic ASCII
        3: "@&#*+=-,. "   # Alternative ASCII
    }
    
    # Set up argument parser
    parser = argparse.ArgumentParser(description='Convert PNG images to ASCII art')
    parser.add_argument('-i', '--image', default='images/image_default_input.png', 
                       help='Path to input image file (default: images/image_default_input.png)')
    parser.add_argument('-l', '--lines', type=int, default=0, 
                       help='Cut every nth line from output (0 = no cutting, default: 0)')
    parser.add_argument('-o', '--output', 
                       help='Output file path (if not specified, only prints to console)')
    parser.add_argument('-m', '--mask', type=int, choices=[1, 2, 3], default=1,
                       help='Choose predefined ASCII mask: 1=detailed (default), 2=classic, 3=alternative')
    parser.add_argument('-cm', '--custom-mask', 
                       help='Custom ASCII character mask (max 10 characters)')
    
    args = parser.parse_args()
    
    # Use parsed arguments
    output_img_path = args.image
    cut_every_nth_line = args.lines
    output_file = args.output
    mask_choice = args.mask
    custom_mask = args.custom_mask
    
    # Determine which mask to use
    if custom_mask:
        if len(custom_mask) > 10:
            print(f"Error: Custom mask '{custom_mask}' is too long! Maximum 10 characters allowed.")
            print(f"Current length: {len(custom_mask)}, Maximum: 10")
            return 1
        ascii_chars = custom_mask
        print(f"Using custom mask: '{ascii_chars}'")
    else:
        ascii_chars = masks[mask_choice]
        mask_names = {1: "detailed", 2: "classic", 3: "alternative"}
        print(f"Using {mask_names[mask_choice]} mask: '{ascii_chars}'")

    # Check if image file exists
    if not os.path.exists(output_img_path):
        print(f"Error: Image file '{output_img_path}' not found!")
        print("Please make sure the image file exists.")
        return 1

    # Reload the image without background
    img_no_bg = Image.open(output_img_path).convert("RGBA")

    # Convert to grayscale but keep transparency info
    gray = img_no_bg.convert("L")
    alpha = img_no_bg.getchannel("A")

    # Resize for ASCII art
    width, height = gray.size
    aspect_ratio = height / width
    new_width = 80
    new_height = int(aspect_ratio * new_width * 0.55)
    gray_resized = gray.resize((new_width, new_height))
    alpha_resized = alpha.resize((new_width, new_height))

    # ASCII characters are now determined by mask selection above

    # Convert to ASCII considering transparency
    pixels_gray = np.array(gray_resized)
    pixels_alpha = np.array(alpha_resized)

    ascii_art_no_bg = "\n".join(
        "*                      " + "".join(ascii_chars[min(pixel // 25, len(ascii_chars) - 1)] if alpha > 50 else " " for pixel, alpha in zip(row_gray, row_alpha))
        for row_gray, row_alpha in zip(pixels_gray, pixels_alpha)
    )

    # Apply line cutting if specified
    if cut_every_nth_line > 0:
        lines = ascii_art_no_bg.split('\n')
        original_line_count = len(lines)
        # Keep lines that are not every nth line (1-indexed)
        filtered_lines = [line for i, line in enumerate(lines, 1) if i % cut_every_nth_line != 0]
        ascii_art_no_bg = '\n'.join(filtered_lines)
        lines_cut = original_line_count - len(filtered_lines)
        print(f"Cut every {cut_every_nth_line}th line: removed {lines_cut} lines (from {original_line_count} to {len(filtered_lines)})")


    ascii_art_no_bg = "/*\n" + ascii_art_no_bg + "\n"
    ascii_art_no_bg = ascii_art_no_bg + "*\n*\n* GitHub: https://github.com/AlexScherbatyuk/ascii-image-generator" + "\n*/"


    # Always print to console
    print(ascii_art_no_bg)

    # Save to file if output path specified
    if output_file:
        with open(output_file, "w") as f:
            f.write(ascii_art_no_bg)
        print(f"ASCII art saved to: {output_file}")

    # Copy ASCII art to clipboard
    try:
        import pyperclip
        pyperclip.copy(ascii_art_no_bg)
        print("ASCII art copied to clipboard!")
    except ImportError:
        print("pyperclip module not found. Could not copy to clipboard.")

    return 0

if __name__ == "__main__":
    exit(main())