-- SQL Insert Statements for: Institutional business catalogue_Feb 26.pdf
-- Total Products: 47

CREATE TABLE IF NOT EXISTS catalog_products (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    mrp VARCHAR(50),
    category VARCHAR(100),
    source_pdf VARCHAR(255),
    page_number INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pulse Grand 3', '1.85” TFT display | BT calling | 150+ watch faces | Multiple sports modes | Noise Health SuiteTM', '₹6999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Halo Plus', '1.46” AMOLED display | Metallic build | BT calling | 100+ watch faces | 100 sports modes | 1.39” HD display | Sleek metallic build dial | BT calling | 100+ sports mode | 100+ watch faces', '₹8999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Unknown Product', 'No description available', '₹4999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Halo', '1.43” AMOLED display | Metallic build | Noise Health SuiteTM | Gesture control | Always On display', '₹7999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Vision 3 Elite', '1.96” AMOLED display | Metallic build | Functional crown | 150+ watch faces | 100+ sports modes', '₹8999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Vision 3', '1.96” AMOLED display | Functional crown | BT calling | 150+ watch faces | 100+ sports modes', '₹7999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Victor 2', '1.96” AMOLED display | Metallic dial | Functional crown | 100+ Sports mode | Noise Health SuiteTM', '₹7999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Twist Go Elite', '1.39” HD display | Premium metal strap | Sleek metallic dial | BT calling | 100+ watch faces', '₹5999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pulse 2 Pro Elite', '1.8” HD display | Metallic body | BT calling | 100+ watch faces | AI voice assistance', '₹6999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pulse 2 Pro', '1.8” HD display | Metallic body | BT calling | 100+ watch faces | AI voice assistance', '₹5999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Twist 2', '1.43” AMOLED display | AI create & AI search | Stainless steel back | BT calling | Noise Health SuiteTM', '₹6999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 3);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pro 5', '1.85” AMOLED display | Metallic build | Functional crown | DIY watch faces | SOS feature', '₹8999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Halo 2', '1.43” AMOLED display | Rotating bezel | Calender & calculator | Noise Health SuiteTM | Customizable transition eﬀect', '₹6999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pro 5 Elite', '1.85” AMOLED display | Limited edition mesh metal strap | Noise Health SuiteTM | SOS feature | DIY watch faces', '₹9999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pro 5 Max', '1.96” AMOLED display | Quick health report | Detailed workout analysis | SOS feature | DIY watch faces', '₹9999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Diva', '1.1” AMOLED display | Metallic build | BT calling | Diamond cut dial | Female cycle tracker | 1.96” AMOLED display | Limited edition metal strap | Detailed workout analysis | DIY & dynamic watch faces | SOS feature', '₹5999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Unknown Product', 'No description available', '₹10999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pro 6', '1.85” AMOLED display | AI companion | AI watchfaces | EN1 Processor | Emergency SOS', '₹8999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('ColorFit Pro 6 Max', '1.96” AMOLED display | AI watchfaces | Built in GPS | 9-axis motion sensor | EN1 Processor | Titanium', '₹9999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Unknown Product', '1.96” AMOLED display | Titanium body | Built in GPS | 9-axis motion sensor | EN1 Processor', '₹10999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Endeavour 2', '1.46” AMOLED display | 5 satelite system GPS | Scratch resistant built | AI companion | Strava integration', '₹7999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('NoiseFit Endeavour Pro', '1.5” AMOLED display | Titanium alloy bezel | Dual-band GPS | Up to 28 days battery life | Strava & Apple health integration', '₹10999', 'Smartwatch', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 4);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds VS102 Neo', 'Up to 40 hr playtime | Compact design | Hyper SyncTM tech | Quad mic with ENC | InstachargeTM', '₹3499', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Unknown Product', 'Up to 60 hr playtime | 3 EQ modes | Low latency (up to 50ms) | Hyper SyncTM tech | 10mm driver', '₹2499', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds Nero', 'Up to 45 hr playtime | Quad mic with ENC | Low latency (up to 40ms) | Hyper SyncTM tech | 10mm driver', '₹3499', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds Evoke', 'Up to 40 hr playtime | Leatherite finish | Low latency (up to 55ms) | Hyper SyncTM tech | 10mm titanium driver', '₹3499', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds N1 Pro', 'Up to 60 hr playtime | Metallic finish | ANC (up to 32dB) | Ultra Low latency | Quad mic with ENC', '₹4999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds VS102 Pro', 'Up to 70 hr playtime | ANC (up to 25dB) | Transparency mode | 11mm driver | Quad mic with ENC', '₹4999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Air Buds Pro 4', 'Up to 50 hr playtime | Hybrid ANC (up to 40dB)', '₹5499', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds R1', 'Up to 40 hr playtime | Quad mic with ENC | Low latency (up to 40ms) | Hyper SyncTM tech | 11mm driver', '₹2999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 5);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds Marine', 'Alloy case with chain | ANC upto 32dB | Quad mic with ENC | Low latency | 13mm driver', '₹3999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Noise Master Buds', 'Sound by Bose | LHDC support', '₹7999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Buds Air Clips', 'Metallic finish | AirwaveTM technology | Up to 40 hr playtime | Dual device pairing | InstachargeTM', '₹3999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Noise Pure Pods', 'Up to 80 hr playtime | AirwaveTM technology | Quad mic with ENC | Touch controls | 16mm drivers', '₹6999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Airbuds 6', 'Up to 50 hr playtime | ANC (up to 32dB) | In-ear detection | Google fast pairing | Personalised app', '₹3499', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Air Buds Pro 6', 'Premium metallic finish case | Hybrid ANC (up to 49dB) | LHDC support | Google fast pairing | In-ear detection | Airwave', '₹3999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Max 3', 'Up to 70 hr playtime | Dual device pairing | Foldable design | 40mm driver | Low latency (up to 45ms) | Airwave', '₹5499', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Max XR', 'Up to 120 hr playtime | ANC (up to 22dB)', '₹4999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Masterbuds Max', 'Sound by Bose | Up to 60 hr playtime | LHDC support | Adaptive ANC', '₹11999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Max 4', 'Up to 70 hr playtime | Ultra low latency | ENC | 40mm driver | Dual device pairing | Airwave', '₹5999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Max 5', 'Adaptive hybrid ANC (up to 50dB) | Up to 80 hr playtime | Premium finish | High-fidelity acoustics | 40mm driver', '₹4999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Air Clips 2', 'AirwaveTM technology | Open beam design GEN 2 | Up to 40 hr playtime | Dual device pairing | Low latency', '₹3999', 'Audio', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 6);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('GaN Charger 30W', 'Up to 50% smaller | Universally compatible | GaN technology | Premium metallic finish | Dual region compatible', '₹1499', 'Accessories', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 7);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('GaN Charger 65W', 'Up to 50% smaller | Universally compatible | GaN technology | Premium metallic finish | Dual region compatible', '₹3999', 'Accessories', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 7);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('GaN Charger 100W', '3 C-Ports | Universally compatible | GaN technology | Premium metallic finish | Dual region compatible', '₹4999', 'Accessories', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 7);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Noise Air Tag', 'iOS & Android compatible | Up to 1-year battery life | IPX4 splash resistance | 30m tracking range | 90 dB ring volume | 100W Braided', '₹2999', 'Accessories', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 7);

INSERT INTO catalog_products (name, description, mrp, category, source_pdf, page_number) VALUES
    ('Cable', '100W output at 5A | Speed of 480 Mbps | bend-resistant | Premium braided weave | 1 meter length', '₹1499', 'Accessories', 'fc0f8035_Institutional_business_catalogue_Feb_26.pdf', 7);

