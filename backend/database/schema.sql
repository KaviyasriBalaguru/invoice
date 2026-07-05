CREATE DATABASE IF NOT EXISTS invoice_ai;

USE invoice_ai;

-- =====================================
-- INVOICES
-- =====================================

CREATE TABLE IF NOT EXISTS invoices (

    invoice_id INT AUTO_INCREMENT PRIMARY KEY,

    invoice_number VARCHAR(100),

    invoice_date DATE,

    currency VARCHAR(20),

    payment_terms VARCHAR(100),

    purchase_order VARCHAR(100),

    subtotal DECIMAL(12,2),

    discount DECIMAL(12,2),

    gst_amount DECIMAL(12,2),

    tax_amount DECIMAL(12,2),

    shipping DECIMAL(12,2),

    grand_total DECIMAL(12,2),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- =====================================
-- VENDORS
-- =====================================

CREATE TABLE IF NOT EXISTS vendors (

    vendor_id INT AUTO_INCREMENT PRIMARY KEY,

    invoice_id INT NOT NULL,

    company_name VARCHAR(255),

    gst_number VARCHAR(100),

    address TEXT,

    phone VARCHAR(100),

    email VARCHAR(255),

    CONSTRAINT fk_vendor_invoice
        FOREIGN KEY (invoice_id)
        REFERENCES invoices(invoice_id)
        ON DELETE CASCADE

);

-- =====================================
-- BUYERS
-- =====================================

CREATE TABLE IF NOT EXISTS buyers (

    buyer_id INT AUTO_INCREMENT PRIMARY KEY,

    invoice_id INT NOT NULL,

    company_name VARCHAR(255),

    contact_person VARCHAR(255),

    address TEXT,

    phone VARCHAR(100),

    email VARCHAR(255),

    CONSTRAINT fk_buyer_invoice
        FOREIGN KEY (invoice_id)
        REFERENCES invoices(invoice_id)
        ON DELETE CASCADE

);

-- =====================================
-- INVOICE ITEMS
-- =====================================

CREATE TABLE IF NOT EXISTS invoice_items (

    item_id INT AUTO_INCREMENT PRIMARY KEY,

    invoice_id INT NOT NULL,

    item_no INT,

    item_name VARCHAR(255),

    description TEXT,

    quantity DECIMAL(12,2),

    unit VARCHAR(50),

    unit_price DECIMAL(12,2),

    discount DECIMAL(12,2),

    gst_amount DECIMAL(12,2),

    tax_amount DECIMAL(12,2),

    total_price DECIMAL(12,2),

    CONSTRAINT fk_item_invoice
        FOREIGN KEY (invoice_id)
        REFERENCES invoices(invoice_id)
        ON DELETE CASCADE

);

SHOW TABLES;