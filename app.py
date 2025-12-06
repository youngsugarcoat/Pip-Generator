import streamlit as st
from PIL import Image, ImageDraw
import io

st.title("Pip Generator")

uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image', use_column_width=True)

    if st.button("Generate"):
        # Create voxel-style image
        # Make blocky
        block_size = 8
        small = image.resize((image.width // block_size, image.height // block_size), Image.NEAREST)
        blocky = small.resize(image.size, Image.NEAREST)

        # Resize blocky to fit as character
        char_height = 200
        aspect = blocky.width / blocky.height
        char_width = int(char_height * aspect)
        blocky = blocky.resize((char_width, char_height), Image.NEAREST)

        # Create floor scene
        scene_width = max(400, char_width + 100)
        scene_height = char_height + 150  # space for floor
        floor = Image.new('RGB', (scene_width, scene_height), (10,10,10))  # dark background
        draw = ImageDraw.Draw(floor)

        # Grid lines
        grid_size = 20
        for x in range(0, scene_width, grid_size):
            draw.line((x, char_height, x, scene_height), fill=(30,30,30), width=1)
        for y in range(char_height, scene_height, grid_size):
            draw.line((0, y, scene_width, y), fill=(30,30,30), width=1)

        # Green glow beneath character
        glow_width = char_width + 40
        glow_height = 30
        glow = Image.new('RGBA', (glow_width, glow_height), (0,255,0,80))
        glow_x = (scene_width - glow_width) // 2
        glow_y = char_height - glow_height // 2
        floor.paste(glow, (glow_x, glow_y), glow)

        # Place character on floor
        char_x = (scene_width - char_width) // 2
        char_y = 0
        floor.paste(blocky, (char_x, char_y), blocky)

        generated_image = floor
        st.image(generated_image, caption='Generated Voxel Character', use_column_width=True)