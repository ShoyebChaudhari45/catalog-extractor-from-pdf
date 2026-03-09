"""
Catalog Product Extractor - Flask Backend
Extracts product names, descriptions, and images from PDF catalogs.
"""

import fitz  # PyMuPDF
import json
import os
import re
import base64
import io
import uuid
from flask import Flask, request, jsonify, send_from_directory, send_file
from flask_cors import CORS

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)

UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploads')
IMAGES_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'product_images')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(IMAGES_FOLDER, exist_ok=True)

# Store processed catalogs in memory
catalogs = {}


def extract_images_from_page(page, page_num, catalog_id):
    """Extract all images from a PDF page and save them."""
    images = []
    image_list = page.get_images(full=True)
    
    for img_index, img_info in enumerate(image_list):
        xref = img_info[0]
        try:
            base_image = page.parent.extract_image(xref)
            if base_image:
                image_bytes = base_image["image"]
                image_ext = base_image.get("ext", "png")
                
                # Skip very small images (likely icons/decorations) under 2KB
                if len(image_bytes) < 2000:
                    continue
                
                # Generate filename
                img_filename = f"{catalog_id}_p{page_num + 1}_img{img_index}.{image_ext}"
                img_path = os.path.join(IMAGES_FOLDER, img_filename)
                
                # Save image to disk
                with open(img_path, 'wb') as f:
                    f.write(image_bytes)
                
                # Get image position on page (bounding box)
                img_rects = page.get_image_rects(xref)
                bbox = None
                if img_rects:
                    rect = img_rects[0]
                    bbox = {
                        "x0": rect.x0,
                        "y0": rect.y0,
                        "x1": rect.x1,
                        "y1": rect.y1,
                        "center_y": (rect.y0 + rect.y1) / 2,
                        "center_x": (rect.x0 + rect.x1) / 2,
                        "width": rect.x1 - rect.x0,
                        "height": rect.y1 - rect.y0
                    }
                
                # Create base64 for preview
                b64_data = base64.b64encode(image_bytes).decode('utf-8')
                mime_type = f"image/{image_ext}" if image_ext != "jpg" else "image/jpeg"
                
                images.append({
                    "filename": img_filename,
                    "path": img_path,
                    "base64": f"data:{mime_type};base64,{b64_data}",
                    "size": len(image_bytes),
                    "ext": image_ext,
                    "bbox": bbox,
                    "page": page_num + 1
                })
        except Exception as e:
            print(f"Error extracting image {img_index} from page {page_num + 1}: {e}")
            continue
    
    return images


def extract_products_with_images(pdf_path, catalog_id):
    """Extract products with associated images from a PDF catalog."""
    doc = fitz.open(pdf_path)
    all_products = []
    all_images = []
    
    # Feature indicators used to distinguish spec lines from product names
    FEATURE_KEYWORDS = [
        'display', 'playtime', 'driver', 'calling', 'watch face',
        'sports mode', 'health suite', 'metallic build', 'amoled',
        'anc', 'enc', 'latency', 'pairing', 'gps', 'battery',
        'processor', 'crown', 'bezel', 'sos', 'diy', 'tracker',
        'compatible', 'technology', 'resistance', 'volume',
        'output', 'speed', 'resistant', 'braided', 'meter',
        'foldable', 'touch control', 'smaller', 'region',
        'integration', 'spatial', 'transparency', 'detection',
        'titan', 'stainless', 'diamond', 'calculator', 'calender',
        'motion sensor', 'strava', 'apple health',
        'alloy', 'dual-band', 'scratch', 'satelite', 'chain',
        'lhdc', 'bose', 'beam', 'personalised', 'ring volume',
        'weave', 'length', 'adaptive', 'hybrid', 'fidelity',
        'compact', 'leatherite', '10mm', '11mm',
        '13mm', '16mm', '40mm', 'eq mode', 'hyper sync',
        'instacharge', 'noise health', 'gesture', 'always on',
        'rotating', 'customizable', 'quick health', 'workout',
        'female cycle', 'limited edition', 'ai companion',
        'ai watchface', 'emergency', 'built in', '9-axis',
        'en1 processor', 'functional crown', 'quad mic', 'sound by',
        'up to', 'splash', 'tracking range', 'bend-resistant',
        'ipx', '3 c-port', 'c-ports', 'transition effect',
        'strava', 'in-ear', 'google fast', 'touch controls',
        'metallic finish', 'metallic body', 'metallic dial',
        'metal strap', 'premium metal', 'sleek metallic',
        'hr playtime', 'sports modes', 'watch faces',
        'dual device', 'open beam', 'airwave', 'low latency',
        'ultra low', 'high-fidelity', 'premium finish',
        'tft display', 'hd display', 'ios &', 'android',
        '1-year', 'battery life', 'dbring', '90 db',
        '100w output', '480 mbps', 'braided weave',
        'universally', 'gan technology', 'dual region',
        'detailed workout', 'health report', 'dynamic watch',
        'ai create', 'ai search', 'steel back'
    ]
    
    CATEGORY_HEADERS = ['SMARTWATCH', 'S M A R T', 'AUDIO', 'A U D I O',
                        'ACCESSORIES', 'A C C E S S', 'SPEAKER']
    
    def is_feature_line(text):
        lower = text.lower()
        return any(kw in lower for kw in FEATURE_KEYWORDS)
    
    def is_category_header(text):
        upper = text.upper()
        return any(kw in upper for kw in CATEGORY_HEADERS)
    
    # Track category across pages (catalogs usually group categories over pages)
    last_known_category = "Unknown"
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        
        # Extract images from this page
        page_images = extract_images_from_page(page, page_num, catalog_id)
        all_images.extend(page_images)
        
        # Determine category from text on this page
        full_text_upper = text.upper()
        page_category = None
        if "SMARTWATCH" in full_text_upper or "S M A R T" in full_text_upper:
            page_category = "Smartwatch"
        elif "AUDIO" in full_text_upper or "A U D I O" in full_text_upper:
            page_category = "Audio"
        elif "ACCESSORIES" in full_text_upper or "A C C E S S" in full_text_upper:
            page_category = "Accessories"
        elif "SPEAKER" in full_text_upper:
            page_category = "Speaker"
        elif "CHARGER" in full_text_upper or "CABLE" in full_text_upper or "POWER" in full_text_upper:
            page_category = "Accessories"
        
        # Use this page's detected category or carry forward from last page
        if page_category:
            last_known_category = page_category
        category = last_known_category
        
        # Parse products from lines - find MRP patterns
        product_blocks = []
        i = 0
        while i < len(lines):
            line = lines[i]
            mrp_match = re.search(r'MRP\.?\s*₹\s*(\d[\d,]*)', line)
            if not mrp_match:
                mrp_match = re.search(r'₹\s*(\d[\d,]*)', line)
            
            if mrp_match:
                mrp = mrp_match.group(1).replace(',', '')
                
                # Look backwards for product name
                name_parts = []
                j = i - 1
                while j >= 0:
                    prev_line = lines[j]
                    # Stop at another MRP
                    if re.search(r'MRP\.?\s*₹|₹\s*\d', prev_line):
                        break
                    # Stop at feature lines
                    if is_feature_line(prev_line):
                        break
                    # Stop at category headers
                    if is_category_header(prev_line):
                        break
                    # Stop at contact/social media info
                    if any(kw in prev_line.lower() for kw in ['@', 'www.', '.com', 'tel:', 'queries']):
                        break
                    name_parts.insert(0, prev_line)
                    j -= 1
                    # Product names rarely exceed 3 words across lines
                    if len(name_parts) >= 4:
                        break
                
                # Collect features after MRP — stop as soon as we hit something
                # that doesn't look like a feature spec
                features = []
                k = i + 1
                while k < len(lines):
                    feat_line = lines[k]
                    # Stop at another MRP
                    if re.search(r'MRP\.?\s*₹|₹\s*\d', feat_line):
                        break
                    # Stop at category headers
                    if is_category_header(feat_line):
                        break
                    # Stop at contact/footer lines
                    if any(kw in feat_line.lower() for kw in ['@', 'www.', '.com', 'tel:', 'queries', 'orders']):
                        break
                    # If this line is a feature, add it
                    if is_feature_line(feat_line):
                        features.append(feat_line)
                        k += 1
                        continue
                    # If this line is NOT a feature and it's short (1-3 words),
                    # check if the NEXT line has an MRP — if so, it's a product name
                    if len(feat_line.split()) <= 3:
                        next_line = lines[k + 1] if k + 1 < len(lines) else ""
                        next_next = lines[k + 2] if k + 2 < len(lines) else ""
                        if re.search(r'MRP\.?\s*₹|₹\s*\d', next_line) or re.search(r'MRP\.?\s*₹|₹\s*\d', next_next):
                            break
                    # Otherwise it might still be a feature line with unusual wording
                    features.append(feat_line)
                    k += 1
                
                product_name = " ".join(name_parts).strip()
                if not product_name:
                    product_name = "Unknown Product"
                
                # Clean the product name
                product_name = re.sub(r'\s+', ' ', product_name).strip()
                
                # Clean features — remove any that look like product names or category headers
                clean_features = []
                for feat in features:
                    if is_category_header(feat):
                        continue
                    # Skip lines that are just short product-name fragments
                    clean_features.append(feat)
                
                # Build description — only use genuine feature lines
                desc_parts = [f for f in clean_features if is_feature_line(f)]
                # If we didn't find enough feature lines, use all clean ones
                if len(desc_parts) < 2:
                    desc_parts = clean_features
                
                description = " | ".join(desc_parts) if desc_parts else "No description available"
                
                product_blocks.append({
                    "name": product_name,
                    "mrp": f"₹{mrp}",
                    "category": category,
                    "features": desc_parts,
                    "description": description,
                    "page": page_num + 1,
                    "line_index": i,
                    "image": None
                })
                
                i = k
            else:
                i += 1
        
        # Associate images with products on this page using positional data
        if page_images and product_blocks:
            # Sort images by their vertical position (top to bottom)
            positioned_images = [img for img in page_images if img.get("bbox")]
            unpositioned_images = [img for img in page_images if not img.get("bbox")]
            positioned_images.sort(key=lambda img: (img["bbox"]["center_y"], img["bbox"]["center_x"]))
            
            all_page_imgs = positioned_images + unpositioned_images
            
            if len(all_page_imgs) >= len(product_blocks):
                # More images than products — distribute evenly
                chunk_size = max(1, len(all_page_imgs) // len(product_blocks))
                for idx, product in enumerate(product_blocks):
                    img_idx = idx * chunk_size
                    if img_idx < len(all_page_imgs):
                        product["image"] = all_page_imgs[img_idx]
            elif len(all_page_imgs) > 0:
                # Fewer images than products — cycle through
                for idx, product in enumerate(product_blocks):
                    img_idx = idx % len(all_page_imgs)
                    product["image"] = all_page_imgs[img_idx]
        
        all_products.extend(product_blocks)
    
    doc.close()
    
    # Assign IDs and finalize
    final_products = []
    for idx, p in enumerate(all_products):
        image_info = p.get("image")
        product = {
            "id": idx + 1,
            "name": p["name"],
            "mrp": p["mrp"],
            "category": p["category"],
            "description": p["description"],
            "page": p["page"],
            "source_pdf": os.path.basename(pdf_path),
            "image": {
                "filename": image_info["filename"],
                "base64": image_info["base64"],
                "size": image_info["size"]
            } if image_info else None
        }
        final_products.append(product)
    
    return final_products, all_images


@app.route('/')
def serve_index():
    return send_from_directory('.', 'index.html')


@app.route('/api/upload', methods=['POST'])
def upload_pdf():
    """Upload and process a PDF catalog."""
    if 'pdf' not in request.files:
        return jsonify({"error": "No PDF file provided"}), 400
    
    file = request.files['pdf']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not file.filename.lower().endswith('.pdf'):
        return jsonify({"error": "File must be a PDF"}), 400
    
    # Save uploaded file
    catalog_id = str(uuid.uuid4())[:8]
    safe_filename = file.filename.replace(' ', '_')
    filepath = os.path.join(UPLOAD_FOLDER, f"{catalog_id}_{safe_filename}")
    file.save(filepath)
    
    try:
        # Extract products with images
        products, images = extract_products_with_images(filepath, catalog_id)
        
        # Store in memory
        catalogs[catalog_id] = {
            "id": catalog_id,
            "filename": file.filename,
            "filepath": filepath,
            "products": products,
            "total_images": len(images),
            "total_products": len(products)
        }
        
        return jsonify({
            "success": True,
            "catalog_id": catalog_id,
            "filename": file.filename,
            "total_products": len(products),
            "total_images": len(images),
            "products": products
        })
    
    except Exception as e:
        return jsonify({"error": f"Failed to process PDF: {str(e)}"}), 500


@app.route('/api/catalogs', methods=['GET'])
def list_catalogs():
    """List all processed catalogs."""
    result = []
    for cid, catalog in catalogs.items():
        result.append({
            "id": cid,
            "filename": catalog["filename"],
            "total_products": catalog["total_products"],
            "total_images": catalog["total_images"]
        })
    return jsonify(result)


@app.route('/api/catalog/<catalog_id>', methods=['GET'])
def get_catalog(catalog_id):
    """Get products for a specific catalog."""
    if catalog_id not in catalogs:
        return jsonify({"error": "Catalog not found"}), 404
    return jsonify(catalogs[catalog_id])


@app.route('/api/catalog/<catalog_id>/product/<int:product_id>', methods=['PUT'])
def update_product(catalog_id, product_id):
    """Update a product's details."""
    if catalog_id not in catalogs:
        return jsonify({"error": "Catalog not found"}), 404
    
    data = request.json
    products = catalogs[catalog_id]["products"]
    
    for product in products:
        if product["id"] == product_id:
            product["name"] = data.get("name", product["name"])
            product["description"] = data.get("description", product["description"])
            product["mrp"] = data.get("mrp", product["mrp"])
            product["category"] = data.get("category", product["category"])
            return jsonify({"success": True, "product": product})
    
    return jsonify({"error": "Product not found"}), 404


@app.route('/api/catalog/<catalog_id>/product/<int:product_id>', methods=['DELETE'])
def delete_product(catalog_id, product_id):
    """Delete a product from a catalog."""
    if catalog_id not in catalogs:
        return jsonify({"error": "Catalog not found"}), 404
    
    products = catalogs[catalog_id]["products"]
    catalogs[catalog_id]["products"] = [p for p in products if p["id"] != product_id]
    catalogs[catalog_id]["total_products"] = len(catalogs[catalog_id]["products"])
    
    return jsonify({"success": True})


@app.route('/api/catalog/<catalog_id>/sql', methods=['GET'])
def generate_sql(catalog_id):
    """Generate SQL insert statements for a catalog."""
    if catalog_id not in catalogs:
        return jsonify({"error": "Catalog not found"}), 404
    
    try:
        include_images = request.args.get('images', 'true').lower() == 'true'
        products = catalogs[catalog_id]["products"]
        
        sql_parts = []
        sql_parts.append(f"-- SQL Insert Statements for: {catalogs[catalog_id]['filename']}\n")
        sql_parts.append(f"-- Generated: {__import__('datetime').datetime.now().isoformat()}\n")
        sql_parts.append(f"-- Total Products: {len(products)}\n\n")
        
        if include_images:
            sql_parts.append("CREATE TABLE IF NOT EXISTS catalog_products (\n"
                             "    id INT PRIMARY KEY AUTO_INCREMENT,\n"
                             "    name VARCHAR(255) NOT NULL,\n"
                             "    description TEXT,\n"
                             "    mrp VARCHAR(50),\n"
                             "    category VARCHAR(100),\n"
                             "    image_data LONGBLOB,\n"
                             "    image_filename VARCHAR(255),\n"
                             "    source_pdf VARCHAR(255),\n"
                             "    page_number INT,\n"
                             "    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
                             ");\n\n")
        else:
            sql_parts.append("CREATE TABLE IF NOT EXISTS catalog_products (\n"
                             "    id INT PRIMARY KEY AUTO_INCREMENT,\n"
                             "    name VARCHAR(255) NOT NULL,\n"
                             "    description TEXT,\n"
                             "    mrp VARCHAR(50),\n"
                             "    category VARCHAR(100),\n"
                             "    source_pdf VARCHAR(255),\n"
                             "    page_number INT,\n"
                             "    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
                             ");\n\n")
        
        for p in products:
            name = p['name'].replace("'", "''")
            desc = p['description'].replace("'", "''")
            mrp = p['mrp'].replace("'", "''")
            cat = p['category'].replace("'", "''")
            source = p['source_pdf'].replace("'", "''")
            
            if include_images and p.get('image'):
                img_filename = p['image']['filename'].replace("'", "''")
                img_b64 = p['image']['base64'].split(',')[1] if ',' in p['image']['base64'] else p['image']['base64']
                sql_parts.append(f"INSERT INTO catalog_products (name, description, mrp, category, image_data, image_filename, source_pdf, page_number) VALUES\n")
                sql_parts.append(f"    ('{name}', '{desc}', '{mrp}', '{cat}', FROM_BASE64('{img_b64}'), '{img_filename}', '{source}', {p['page']});\n\n")
            else:
                sql_parts.append(f"INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES\n")
                sql_parts.append(f"    ('{name}', '{desc}', '{mrp}', '{cat}', '{source}', {p['page']});\n\n")
        
        return jsonify({"sql": "".join(sql_parts)})
    except Exception as e:
        print(f"Error generating SQL for {catalog_id}: {e}")
        return jsonify({"error": str(e)}), 500


@app.route('/api/catalog/<catalog_id>/download-sql', methods=['GET'])
def download_sql(catalog_id):
    """Download SQL file for a catalog."""
    if catalog_id not in catalogs:
        return jsonify({"error": "Catalog not found"}), 404
    
    include_images = request.args.get('images', 'false').lower() == 'true'
    products = catalogs[catalog_id]["products"]
    filename = catalogs[catalog_id]["filename"].replace('.pdf', '')
    
    sql = f"-- SQL Insert Statements for: {catalogs[catalog_id]['filename']}\n"
    sql += f"-- Total Products: {len(products)}\n\n"
    
    sql += "CREATE TABLE IF NOT EXISTS catalog_products (\n"
    sql += "    id INT PRIMARY KEY AUTO_INCREMENT,\n"
    sql += "    name VARCHAR(255) NOT NULL,\n"
    sql += "    description TEXT,\n"
    sql += "    mrp VARCHAR(50),\n"
    sql += "    category VARCHAR(100),\n"
    if include_images:
        sql += "    image_data LONGBLOB,\n"
        sql += "    image_filename VARCHAR(255),\n"
    sql += "    source_pdf VARCHAR(255),\n"
    sql += "    page_number INT,\n"
    sql += "    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
    sql += ");\n\n"
    
    for p in products:
        name = p['name'].replace("'", "''")
        desc = p['description'].replace("'", "''")
        mrp = p['mrp'].replace("'", "''")
        cat = p['category'].replace("'", "''")
        source = p['source_pdf'].replace("'", "''")
        
        if include_images and p.get('image'):
            img_filename = p['image']['filename'].replace("'", "''")
            img_b64 = p['image']['base64'].split(',')[1] if ',' in p['image']['base64'] else ''
            sql += f"INSERT INTO catalog_products (name, description, mrp, category, image_data, image_filename, source_pdf, page_number) VALUES\n"
            sql += f"    ('{name}', '{desc}', '{mrp}', '{cat}', FROM_BASE64('{img_b64}'), '{img_filename}', '{source}', {p['page']});\n\n"
        else:
            sql += f"INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES\n"
            sql += f"    ('{name}', '{desc}', '{mrp}', '{cat}', '{source}', {p['page']});\n\n"
    
    # Save to temp file and send
    sql_path = os.path.join(UPLOAD_FOLDER, f"{filename}_products.sql")
    with open(sql_path, 'w', encoding='utf-8') as f:
        f.write(sql)
    
    return send_file(sql_path, as_attachment=True, download_name=f"{filename}_products.sql")


@app.route('/api/catalogs/download-sql/combined', methods=['GET'])
def download_combined_sql():
    """Download combined SQL file for all processed catalogs."""
    if not catalogs:
        return jsonify({"error": "No catalogs processed"}), 400
    
    include_images = request.args.get('images', 'false').lower() == 'true'
    
    sql = f"-- Combined SQL Insert Statements\n"
    sql += f"-- Generated: {__import__('datetime').datetime.now().isoformat()}\n"
    sql += f"-- Total Catalogs: {len(catalogs)}\n\n"
    
    sql += "CREATE TABLE IF NOT EXISTS catalog_products (\n"
    sql += "    id INT PRIMARY KEY AUTO_INCREMENT,\n"
    sql += "    name VARCHAR(255) NOT NULL,\n"
    sql += "    description TEXT,\n"
    sql += "    mrp VARCHAR(50),\n"
    sql += "    category VARCHAR(100),\n"
    if include_images:
        sql += "    image_data LONGBLOB,\n"
        sql += "    image_filename VARCHAR(255),\n"
    sql += "    source_pdf VARCHAR(255),\n"
    sql += "    page_number INT,\n"
    sql += "    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
    sql += ");\n\n"
    
    for cid, catalog in catalogs.items():
        products = catalog["products"]
        sql += f"-- BEGIN CATALOG: {catalog['filename']}\n"
        for p in products:
            name = p['name'].replace("'", "''")
            desc = p['description'].replace("'", "''")
            mrp = p['mrp'].replace("'", "''")
            cat = p['category'].replace("'", "''")
            source = p['source_pdf'].replace("'", "''")
            
            if include_images and p.get('image'):
                img_filename = p['image']['filename'].replace("'", "''")
                img_b64 = p['image']['base64'].split(',')[1] if ',' in p['image']['base64'] else ''
                sql += f"INSERT INTO catalog_products (name, description, mrp, category, image_data, image_filename, source_pdf, page_number) VALUES\n"
                sql += f"    ('{name}', '{desc}', '{mrp}', '{cat}', FROM_BASE64('{img_b64}'), '{img_filename}', '{source}', {p['page']});\n\n"
            else:
                sql += f"INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES\n"
                sql += f"    ('{name}', '{desc}', '{mrp}', '{cat}', '{source}', {p['page']});\n\n"
        sql += f"-- END CATALOG: {catalog['filename']}\n\n"
    
    sql_path = os.path.join(UPLOAD_FOLDER, "combined_catalog_products.sql")
    with open(sql_path, 'w', encoding='utf-8') as f:
        f.write(sql)
    
    return send_file(sql_path, as_attachment=True, download_name="combined_catalog_products.sql")


@app.route('/product_images/<filename>')
def serve_image(filename):
    return send_from_directory(IMAGES_FOLDER, filename)


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("  📦 Catalog Product Extractor")
    print("  🌐 Open http://localhost:5000 in your browser")
    print("=" * 60 + "\n")
    app.run(debug=True, port=5000)
