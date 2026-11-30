import os
from PIL import Image, ImageDraw, ImageFont

def build_figure2():
    src_dir = r'C:\Users\Nazia\.gemini\antigravity\scratch\teamwork\bdd27f2c-efba-438c-9c77-563f5ee912a0\.agents\teamwork\teamwork_explorer_survey_2\extracted_images'
    
    # Load source images
    img_a = Image.open(os.path.join(src_dir, 'image6.png')).convert('RGBA') # Owner
    img_b = Image.open(os.path.join(src_dir, 'image3.png')).convert('RGBA') # Renter
    img_c = Image.open(os.path.join(src_dir, 'image1.png')).convert('RGBA') # Passenger
    img_d = Image.open(os.path.join(src_dir, 'image2.png')).convert('RGBA') # Chat
    img_e = Image.open(os.path.join(src_dir, 'image4.png')).convert('RGBA') # Tracker

    # Canvas dimensions
    canvas_w = 1750
    canvas_h = 1080
    bg = Image.new('RGB', (canvas_w, canvas_h), '#F8FAFC')
    draw = ImageDraw.Draw(bg)

    # Fonts
    try:
        title_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 18)
        sub_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 12)
        panel_hdr_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeuib.ttf', 13)
        caption_font = ImageFont.truetype(r'C:\Windows\Fonts\segoeui.ttf', 12)
    except Exception:
        title_font = sub_font = panel_hdr_font = caption_font = ImageFont.load_default()

    # Title Banner
    draw.rounded_rectangle([30, 15, canvas_w - 30, 65], radius=6, fill='#FFFFFF', outline='#CBD5E1', width=1)
    draw.text((canvas_w / 2, 30), "Fig. 2. OurRide Prototype Interfaces across Tri-Party Marketplace Roles & Security Mechanisms", font=title_font, fill='#0F172A', anchor='mm')
    draw.text((canvas_w / 2, 50), "Empirically evaluated Progressive Web App (React 18 + FastAPI + Supabase Realtime)", font=sub_font, fill='#64748B', anchor='mm')

    # ROW 1: (a), (b), (c)
    # Available width for 3 panels: canvas_w - 60 - 2*20 = 1750 - 60 - 40 = 1650 -> 550 each
    r1_y = 80
    r1_panel_w = 540
    r1_panel_h = 330
    r1_img_h = 280
    spacing = 25
    r1_x_starts = [30, 30 + r1_panel_w + spacing, 30 + (r1_panel_w + spacing) * 2]

    # Panel (a): Owner Dashboard
    xa = r1_x_starts[0]
    draw.rounded_rectangle([xa, r1_y, xa + r1_panel_w, r1_y + r1_panel_h], radius=8, fill='#FFFFFF', outline='#94A3B8', width=1)
    draw.rounded_rectangle([xa + 8, r1_y + 8, xa + r1_panel_w - 8, r1_y + 36], radius=5, fill='#2563EB')
    draw.text((xa + r1_panel_w / 2, r1_y + 22), "(a) Owner Dashboard — Listing & Requests", font=panel_hdr_font, fill='#FFFFFF', anchor='mm')
    im_a_scaled = img_a.resize((r1_panel_w - 20, r1_img_h - 40), Image.Resampling.LANCZOS)
    bg.paste(im_a_scaled, (xa + 10, r1_y + 42), im_a_scaled)

    # Panel (b): Renter Dashboard
    xb = r1_x_starts[1]
    draw.rounded_rectangle([xb, r1_y, xb + r1_panel_w, r1_y + r1_panel_h], radius=8, fill='#FFFFFF', outline='#94A3B8', width=1)
    draw.rounded_rectangle([xb + 8, r1_y + 8, xb + r1_panel_w - 8, r1_y + 36], radius=5, fill='#059669')
    draw.text((xb + r1_panel_w / 2, r1_y + 22), "(b) Renter Dashboard — Vehicle Search & Booking", font=panel_hdr_font, fill='#FFFFFF', anchor='mm')
    im_b_scaled = img_b.resize((r1_panel_w - 20, r1_img_h - 40), Image.Resampling.LANCZOS)
    bg.paste(im_b_scaled, (xb + 10, r1_y + 42), im_b_scaled)

    # Panel (c): Passenger Confirmed Ride
    xc = r1_x_starts[2]
    draw.rounded_rectangle([xc, r1_y, xc + r1_panel_w, r1_y + r1_panel_h], radius=8, fill='#FFFFFF', outline='#94A3B8', width=1)
    draw.rounded_rectangle([xc + 8, r1_y + 8, xc + r1_panel_w - 8, r1_y + 36], radius=5, fill='#4F46E5')
    draw.text((xc + r1_panel_w / 2, r1_y + 22), "(c) Passenger Confirmed Ride — Agreed Fare", font=panel_hdr_font, fill='#FFFFFF', anchor='mm')
    im_c_scaled = img_c.resize((r1_panel_w - 20, r1_img_h - 40), Image.Resampling.LANCZOS)
    bg.paste(im_c_scaled, (xc + 10, r1_y + 42), im_c_scaled)

    # ROW 2: (d) Chat (narrower, left) and (e) Tracker (wider, right)
    r2_y = r1_y + r1_panel_h + 20
    r2_panel_h = 600

    # Panel (d): Booking-Scoped Chat Privacy Notice
    xd = 30
    panel_d_w = 580
    draw.rounded_rectangle([xd, r2_y, xd + panel_d_w, r2_y + r2_panel_h], radius=8, fill='#FFFFFF', outline='#94A3B8', width=1)
    draw.rounded_rectangle([xd + 8, r2_y + 8, xd + panel_d_w - 8, r2_y + 36], radius=5, fill='#D97706')
    draw.text((xd + panel_d_w / 2, r2_y + 22), "(d) Booking-Scoped Chat — Privacy Notice", font=panel_hdr_font, fill='#FFFFFF', anchor='mm')
    im_d_scaled = img_d.resize((panel_d_w - 20, r2_panel_h - 52), Image.Resampling.LANCZOS)
    bg.paste(im_d_scaled, (xd + 10, r2_y + 44), im_d_scaled)

    # Panel (e): Session-Scoped Location Tracking Radius & Geofence
    xe = xd + panel_d_w + spacing
    panel_e_w = canvas_w - 30 - xe
    draw.rounded_rectangle([xe, r2_y, xe + panel_e_w, r2_y + r2_panel_h], radius=8, fill='#FFFFFF', outline='#94A3B8', width=1)
    draw.rounded_rectangle([xe + 8, r2_y + 8, xe + panel_e_w - 8, r2_y + 36], radius=5, fill='#0D9488')
    draw.text((xe + panel_e_w / 2, r2_y + 22), "(e) Session-Scoped Location Tracking Radius & 10 km Geofence Alert", font=panel_hdr_font, fill='#FFFFFF', anchor='mm')
    im_e_scaled = img_e.resize((panel_e_w - 20, r2_panel_h - 52), Image.Resampling.LANCZOS)
    bg.paste(im_e_scaled, (xe + 10, r2_y + 44), im_e_scaled)

    # Save final composite
    os.makedirs('figures', exist_ok=True)
    out_path = 'figures/figure2_prototype_screens.png'
    bg.save(out_path, 'PNG', optimize=True)
    print(f"Generated Figure 2: {out_path} ({bg.size})")

if __name__ == '__main__':
    build_figure2()
