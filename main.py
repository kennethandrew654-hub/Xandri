from flask import Flask, render_template_string

app = Flask(__name__)

HTML_LAYOUT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Xandria Fashion House</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', sans-serif; }
        body { background-color: #0b0b0b; color: #ffffff; line-height: 1.6; }
        .demo-notice { background-color: #d4af37; color: #000; text-align: center; padding: 8px; font-size: 0.85rem; font-weight: bold; }
        nav { display: flex; justify-content: space-between; align-items: center; padding: 20px 5%; background-color: #111; border-bottom: 1px solid #222; }
        .logo { font-size: 1.4rem; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; }
        .logo span { color: #d4af37; }
        .hero { height: 60vh; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; background: linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.75)), url('https://images.unsplash.com/photo-1490481651871-ab68de25d43d?q=80&w=1200&auto=format&fit=crop') center/cover; padding: 0 20px; }
        .hero h1 { font-size: 2.2rem; text-transform: uppercase; letter-spacing: 3px; margin-bottom: 15px; }
        .hero p { color: #ccc; max-width: 500px; margin-bottom: 25px; }
        .btn-whatsapp { background-color: #25d366; color: #fff; padding: 12px 25px; text-decoration: none; border-radius: 5px; font-weight: bold; text-transform: uppercase; display: inline-block; }
        .gallery-section { padding: 40px 5%; }
        .section-title { text-align: center; font-size: 1.6rem; letter-spacing: 2px; margin-bottom: 25px; text-transform: uppercase; color: #d4af37; }
        .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 20px; }
        .card { background-color: #161616; border: 1px solid #222; border-radius: 8px; overflow: hidden; }
        .card img { width: 100%; height: 300px; object-fit: cover; }
        .card-body { padding: 15px; text-align: center; }
        .card-body h3 { font-size: 1.1rem; margin-bottom: 5px; }
        .card-body p { color: #d4af37; font-weight: bold; }
        footer { text-align: center; padding: 25px; background-color: #111; border-top: 1px solid #222; color: #777; font-size: 0.85rem; }
    </style>
</head>
<body>
    <div class="demo-notice">CONCEPT DEMO PREPARED FOR XANDRIA FASHION HOUSE</div>
    <nav><div class="logo">Xandria <span>House</span></div></nav>
    <section class="hero">
        <h1>Bespoke Fashion & Style</h1>
        <p>Custom tailored designs, signature couture, and luxury apparel handcrafted for perfection.</p>
        <a href="https://wa.me/" class="btn-whatsapp" target="_blank">Order via WhatsApp</a>
    </section>
    <section class="gallery-section">
        <h2 class="section-title">Featured Collections</h2>
        <div class="grid">
            <div class="card">
                <img src="https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?q=80&w=600&auto=format&fit=crop" alt="Haute Couture">
                <div class="card-body"><h3>Velvet Evening Gown</h3><p>Haute Couture</p></div>
            </div>
            <div class="card">
                <img src="https://images.unsplash.com/photo-1539109136881-3be0616acf4b?q=80&w=600&auto=format&fit=crop" alt="Tailored Suit">
                <div class="card-body"><h3>Structured Suit</h3><p>Ready To Wear</p></div>
            </div>
            <div class="card">
                <img src="https://images.unsplash.com/photo-1566174053879-31528523f8ae?q=80&w=600&auto=format&fit=crop" alt="Silk Dress">
                <div class="card-body"><h3>Silk Evening Wear</h3><p>Haute Couture</p></div>
            </div>
        </div>
    </section>
    <footer><p>&copy; 2026 Xandria Fashion House Concept Demo. Designed by Drew.</p></footer>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_LAYOUT)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
