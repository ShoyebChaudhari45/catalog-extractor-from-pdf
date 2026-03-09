import fitz  # PyMuPDF
import json
import re
import os

def extract_products_from_pdf(pdf_path):
    """Extract product names and descriptions from a Noise catalog PDF."""
    doc = fitz.open(pdf_path)
    products = []
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        
        # Skip pages that don't have product info (page 1 is cover, page 2 is about)
        if page_num < 2:
            continue
        
        # Determine category based on page
        category = "Unknown"
        for line in lines:
            if "SMARTWATCH" in line.upper() or "S M A R T" in line.upper():
                category = "Smartwatch"
                break
            elif "AUDIO" in line.upper() or "A U D I O" in line.upper():
                category = "Audio"
                break
            elif "ACCESSORIES" in line.upper():
                category = "Accessories"
                break
        
        # If we couldn't detect category from header, infer from page number
        if category == "Unknown":
            if page_num in [2, 3]:
                category = "Smartwatch"
            elif page_num in [4, 5]:
                category = "Audio"
            elif page_num == 6:
                category = "Accessories"
        
        # Parse products - scan for MRP patterns and work backwards to find names
        i = 0
        while i < len(lines):
            line = lines[i]
            
            # Check if this line contains MRP
            mrp_match = re.search(r'MRP\.\s*₹(\d+)', line)
            if mrp_match:
                mrp = mrp_match.group(1)
                
                # Look backwards to find product name (lines before MRP that aren't features)
                name_parts = []
                j = i - 1
                while j >= 0:
                    prev_line = lines[j]
                    # Stop if we hit another MRP, a category header, or a feature line
                    if re.search(r'MRP\.\s*₹', prev_line):
                        break
                    if any(kw in prev_line.upper() for kw in ['SMARTWATCH', 'S M A R T', 'AUDIO', 'A U D I O', 'ACCESSORIES']):
                        break
                    # Feature lines typically contain specific specs
                    is_feature = any(kw in prev_line.lower() for kw in [
                        'display', 'playtime', 'driver', 'calling', 'watch face',
                        'sports mode', 'health suite', 'metallic build', 'amoled',
                        'anc', 'enc', 'latency', 'pairing', 'gps', 'battery',
                        'processor', 'crown', 'bezel', 'sos', 'diy', 'tracker',
                        'integration', 'spatial', 'transparency', 'detection',
                        'compatible', 'technology', 'resistance', 'volume',
                        'output', 'speed', 'resistant', 'braided', 'meter',
                        'foldable', 'touch control', 'smaller', 'region',
                        'splash', 'tracking', 'acoustics', 'finish',
                        'companion', 'report', 'analysis', 'transition',
                        'workout', 'diamond', 'calculator', 'calender',
                        'motion sensor', 'titanium', 'design', 'strava',
                        'apple health', 'alloy', 'dual-band', 'scratch',
                        'satelite', 'chain', 'lhdc', 'bose', 'beam',
                        'personalised', 'ring', 'ports', 'weave', 'length',
                        'adaptive', 'hybrid', 'fidelity', 'open beam'
                    ])
                    if is_feature:
                        break
                    # This could be part of the product name
                    name_parts.insert(0, prev_line)
                    j -= 1
                
                # Collect features (lines after MRP)
                features = []
                k = i + 1
                while k < len(lines):
                    feat_line = lines[k]
                    # Stop if we hit another product name or MRP
                    if re.search(r'MRP\.\s*₹', feat_line):
                        break
                    # Stop if line looks like a new product name (short, no specs)
                    features.append(feat_line)
                    k += 1
                
                # Build product name
                product_name = " ".join(name_parts).strip()
                if not product_name:
                    product_name = "Unknown Product"
                
                # Clean up product name - prefix with "Noise" or brand if not present
                if not any(product_name.startswith(prefix) for prefix in ['Noise', 'ColorFit', 'NoiseFit', 'Air', 'Buds', 'Neckband', 'GaN', 'Airwave', 'Airbuds', 'Masterbuds']):
                    pass  # Keep as is
                
                # Build description from features
                # Filter features - stop at lines that look like next product
                clean_features = []
                for feat in features:
                    # Skip if it looks like a product name for next item
                    if re.search(r'MRP\.\s*₹', feat):
                        break
                    clean_features.append(feat)
                
                description = " | ".join(clean_features) if clean_features else "No description available"
                
                products.append({
                    "name": product_name,
                    "mrp": f"₹{mrp}",
                    "category": category,
                    "features": clean_features,
                    "description": description,
                    "page": page_num + 1
                })
                
                i = k  # Skip to after features
            else:
                i += 1
    
    doc.close()
    return products


def refine_products(products):
    """Post-process and clean up extracted products."""
    refined = []
    
    for p in products:
        name = p["name"]
        
        # Clean up multi-word names with line breaks
        name = re.sub(r'\s+', ' ', name).strip()
        
        # Remove any trailing/leading punctuation
        name = name.strip('.')
        
        # Build a clean description
        features = p.get("features", [])
        
        # Filter out contact info, social media, category headers
        features = [f for f in features if not any(kw in f.lower() for kw in [
            'queries', 'orders', 'write to', 'nexxbase', 'tel:',
            'gonoise', '@gonoise', 'go_noise', 'www.gonoise',
            'noise_official'
        ])]
        
        desc = " | ".join(features) if features else "No description available"
        
        refined.append({
            "id": len(refined) + 1,
            "name": name,
            "mrp": p["mrp"],
            "category": p["category"],
            "description": desc,
            "page": p["page"],
            "source_pdf": os.path.basename(p.get("source_pdf", "Institutional business catalogue_Feb 26.pdf"))
        })
    
    return refined


if __name__ == "__main__":
    pdf_path = r"c:\Shoyeb\code\catalog\Institutional business catalogue_Feb 26.pdf"
    
    print("Extracting products from PDF...")
    raw_products = extract_products_from_pdf(pdf_path)
    
    # Add source info
    for p in raw_products:
        p["source_pdf"] = pdf_path
    
    refined = refine_products(raw_products)
    
    print(f"\nFound {len(refined)} products\n")
    
    for p in refined:
        print(f"[{p['category']}] {p['name']} - {p['mrp']}")
        print(f"  Description: {p['description'][:100]}...")
        print()
    
    # Save to JSON for the UI
    output_path = r"c:\Shoyeb\code\catalog\products.json"
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(refined, f, ensure_ascii=False, indent=2)
    
    print(f"\nSaved {len(refined)} products to {output_path}")
