from PIL import Image

def fix_favicon():
    input_filename = 'logo.png'
    output_filename = 'favicon.ico'

    try:
        # Open image and convert to RGBA (allows transparency)
        img = Image.open(input_filename).convert("RGBA")
        
        # --- 1. REMOVE WHITE BACKGROUND ---
        datas = img.getdata()
        new_data = []
        for item in datas:
            # If the pixel is very light/white (R>200, G>200, B>200), make it transparent
            if item[0] > 200 and item[1] > 200 and item[2] > 200:
                new_data.append((255, 255, 255, 0))
            else:
                new_data.append(item)
        img.putdata(new_data)

        # --- 2. AUTO-CROP (Make it BIG) ---
        # Now that white is gone, we crop the transparent space
        bbox = img.getbbox()
        if bbox:
            img = img.crop(bbox)
            print("Cropped empty space.")

        # --- 3. SQUARE & SAVE ---
        # Center it in a square so it doesn't stretch
        dim = max(img.width, img.height)
        square_img = Image.new('RGBA', (dim, dim), (0, 0, 0, 0))
        square_img.paste(img, ((dim - img.width) // 2, (dim - img.height) // 2))

        # Save with multiple sizes for crispness
        square_img.save(output_filename, format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
        
        print(f"Done! {output_filename} is created with background removed.")

    except Exception as e:
        print(f"Error: {e}")

fix_favicon()
