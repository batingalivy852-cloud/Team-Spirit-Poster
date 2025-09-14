from PIL import Image, ImageDraw, ImageFont, ImageOps

def create_team_poster(team_name, values_text, output_filename="ProfElec2_BSCS4_BatingalIvy_Activity1.png"):
    
    
    width, height = 1080, 1080  
    background_color = "#FA0799" 
    text_color = "white"
    border_width = 50
    border_color = "#463940" 
    poster = Image.new("RGB", (width, height), background_color)
    draw = ImageDraw.Draw(poster)

    try:
        font_team_name = ImageFont.truetype("arial.ttf", 90)
        font_values = ImageFont.truetype("arial.ttf", 60)
    except IOError:
        print("Font not found. Using a default sans-serif font.")
        font_team_name = ImageFont.load_default()
        font_values = ImageFont.load_default()

    text_bbox = draw.textbbox((0, 0), team_name, font=font_team_name)
    text_width = text_bbox[2] - text_bbox[0]
    text_x = (width - text_width) / 2
    text_y = height * 0.1  
    
    draw.text((text_x, text_y), team_name, fill=text_color, font=font_team_name)

    try:
    
        mascot = Image.open("maskot.jpg").convert("RGBA")
        
        mascot_width, mascot_height = mascot.size
        new_mascot_height = int(height * 0.4)
        resize_ratio = new_mascot_height / mascot_height
        new_mascot_width = int(mascot_width * resize_ratio)
        mascot = mascot.resize((new_mascot_width, new_mascot_height), Image.LANCZOS)
        
        mascot_x = (width - new_mascot_width) // 2
        mascot_y = int(height * 0.25) 
    
        poster.paste(mascot, (mascot_x, mascot_y), mascot)
    except FileNotFoundError:
        print("Mascot image not found. Poster will be generated without it.")


    words = values_text.split()
    wrapped_text = ""
    max_line_width = 800  
    
    for word in words:
        test_line = (wrapped_text + " " + word).strip()
        test_bbox = draw.textbbox((0, 0), test_line, font=font_values)
        test_width = test_bbox[2] - test_bbox[0]

        if test_width < max_line_width:
            wrapped_text += " " + word
        else:
            wrapped_text += "\n" + word
    
    wrapped_text = wrapped_text.strip()
    
    values_bbox = draw.textbbox((0, 0), wrapped_text, font=font_values)
    values_width = values_bbox[2] - values_bbox[0]
    values_height = values_bbox[3] - values_bbox[1]
    values_x = (width - values_width) / 2
    values_y = height * 0.75  
    
    draw.text((values_x, values_y), wrapped_text, fill=text_color, font=font_values, align="center")
    poster = ImageOps.expand(poster, border=border_width, fill=border_color)
    poster.save(output_filename)
    print(f"Poster '{output_filename}' created successfully!")

if __name__ == "__main__":
    team_name = "Team Spirit"
    values = "One Team, One Dream."
    create_team_poster(team_name, values)
