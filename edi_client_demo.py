import tkinter as tk
from tkinter import messagebox, Listbox, Scrollbar
import random
import json  # For simulating ASN parsing

# Define departments and sample items with categories (same as warehouse demo)
departments = {
    'Produce': [
        {'sku': 'APL001', 'name': 'Gala Apples', 'category': 'Apples'},
        {'sku': 'BAN002', 'name': 'Chiquita Bananas', 'category': 'Bananas'},
        {'sku': 'CAR003', 'name': 'Organic Carrots', 'category': 'Root Vegetables'},
        {'sku': 'SPN004', 'name': 'Baby Spinach', 'category': 'Leafy Greens'},
        {'sku': 'TOM005', 'name': 'Roma Tomatoes', 'category': 'Tomatoes'},
        {'sku': 'AVO006', 'name': 'Hass Avocados', 'category': 'Avocados'},
        {'sku': 'BRY007', 'name': 'Blueberries', 'category': 'Berries'},
        {'sku': 'STR008', 'name': 'Strawberries', 'category': 'Berries'},
        {'sku': 'POT009', 'name': 'Russet Potatoes', 'category': 'Root Vegetables'},
        {'sku': 'ONN010', 'name': 'Yellow Onions', 'category': 'Onions'},
        {'sku': 'GRN011', 'name': 'Green Bell Peppers', 'category': 'Peppers'},
        {'sku': 'BRK012', 'name': 'Broccoli Crowns', 'category': 'Cruciferous'},
        {'sku': 'CUC013', 'name': 'English Cucumbers', 'category': 'Cucumbers'},
        {'sku': 'LET014', 'name': 'Romaine Lettuce', 'category': 'Leafy Greens'},
        {'sku': 'GRA015', 'name': 'Red Grapes', 'category': 'Grapes'},
        {'sku': 'MAN016', 'name': 'Mangoes', 'category': 'Tropical Fruits'},
        {'sku': 'PIN017', 'name': 'Pineapples', 'category': 'Tropical Fruits'},
        {'sku': 'CEL018', 'name': 'Celery Stalks', 'category': 'Stalk Vegetables'},
        {'sku': 'MUS019', 'name': 'Cremini Mushrooms', 'category': 'Mushrooms'},
        {'sku': 'ZUC020', 'name': 'Zucchini', 'category': 'Squash'}
    ],
    'Dairy': [
        {'sku': 'MIL021', 'name': 'Horizon Organic Whole Milk', 'category': 'Milk'},
        {'sku': 'CHZ022', 'name': 'Kraft Cheddar Cheese', 'category': 'Cheese'},
        {'sku': 'YOG023', 'name': 'Chobani Greek Yogurt', 'category': 'Yogurt'},
        {'sku': 'BUT024', 'name': 'Land O Lakes Butter', 'category': 'Butter'},
        {'sku': 'CRM025', 'name': 'Philadelphia Cream Cheese', 'category': 'Cream Cheese'},
        {'sku': 'SMC026', 'name': 'Daisy Sour Cream', 'category': 'Sour Cream'},
        {'sku': 'EGG027', 'name': 'Eggland’s Best Eggs', 'category': 'Eggs'},
        {'sku': 'MIL028', 'name': 'Almond Breeze Almond Milk', 'category': 'Plant-Based Milk'},
        {'sku': 'CHZ029', 'name': 'Sargento Mozzarella', 'category': 'Cheese'},
        {'sku': 'YOG030', 'name': 'Yoplait Original Yogurt', 'category': 'Yogurt'},
        {'sku': 'MIL031', 'name': 'Lactaid 2% Milk', 'category': 'Milk'},
        {'sku': 'BUT032', 'name': 'Kerrygold Salted Butter', 'category': 'Butter'},
        {'sku': 'CRM033', 'name': 'Organic Valley Cream', 'category': 'Cream'},
        {'sku': 'CHZ034', 'name': 'Tillamook Pepper Jack', 'category': 'Cheese'},
        {'sku': 'YOG035', 'name': 'Fage Total Greek Yogurt', 'category': 'Yogurt'},
        {'sku': 'MIL036', 'name': 'Oatly Oat Milk', 'category': 'Plant-Based Milk'},
        {'sku': 'EGG037', 'name': 'Vital Farms Pasture-Raised Eggs', 'category': 'Eggs'},
        {'sku': 'CHZ038', 'name': 'Parmesan Reggiano', 'category': 'Cheese'},
        {'sku': 'BUT039', 'name': 'I Can’t Believe It’s Not Butter', 'category': 'Butter Alternatives'},
        {'sku': 'SMC040', 'name': 'Breakstone’s Sour Cream', 'category': 'Sour Cream'}
    ],
    'Meat': [
        {'sku': 'BEE041', 'name': 'Angus Ground Beef', 'category': 'Beef'},
        {'sku': 'CHK042', 'name': 'Perdue Chicken Breast', 'category': 'Chicken'},
        {'sku': 'PRK043', 'name': 'Pork Tenderloin', 'category': 'Pork'},
        {'sku': 'BEE044', 'name': 'Ribeye Steak', 'category': 'Beef'},
        {'sku': 'CHK045', 'name': 'Tyson Chicken Thighs', 'category': 'Chicken'},
        {'sku': 'SAU046', 'name': 'Jimmy Dean Pork Sausage', 'category': 'Sausage'},
        {'sku': 'BAC047', 'name': 'Oscar Mayer Bacon', 'category': 'Bacon'},
        {'sku': 'BEE048', 'name': 'Sirloin Steak', 'category': 'Beef'},
        {'sku': 'PRK049', 'name': 'Pork Chops', 'category': 'Pork'},
        {'sku': 'CHK050', 'name': 'Foster Farms Drumsticks', 'category': 'Chicken'},
        {'sku': 'BEE051', 'name': 'Chuck Roast', 'category': 'Beef'},
        {'sku': 'SAU052', 'name': 'Italian Sausage Links', 'category': 'Sausage'},
        {'sku': 'BAC053', 'name': 'Applewood Smoked Bacon', 'category': 'Bacon'},
        {'sku': 'PRK054', 'name': 'Pork Shoulder', 'category': 'Pork'},
        {'sku': 'CHK055', 'name': 'Organic Chicken Breast', 'category': 'Chicken'},
        {'sku': 'BEE056', 'name': 'Brisket', 'category': 'Beef'},
        {'sku': 'SAU057', 'name': 'Breakfast Sausage Patties', 'category': 'Sausage'},
        {'sku': 'BAC058', 'name': 'Turkey Bacon', 'category': 'Bacon'},
        {'sku': 'PRK059', 'name': 'Baby Back Ribs', 'category': 'Pork'},
        {'sku': 'CHK060', 'name': 'Chicken Wings', 'category': 'Chicken'}
    ],
    'Seafood': [
        {'sku': 'SLM061', 'name': 'Atlantic Salmon Fillet', 'category': 'Fish'},
        {'sku': 'SHR062', 'name': 'Gulf Shrimp', 'category': 'Shrimp'},
        {'sku': 'CRB063', 'name': 'Lump Crab Meat', 'category': 'Crab'},
        {'sku': 'TUN064', 'name': 'Yellowfin Tuna Steak', 'category': 'Fish'},
        {'sku': 'COD065', 'name': 'Cod Fillet', 'category': 'Fish'},
        {'sku': 'LOB066', 'name': 'Lobster Tails', 'category': 'Lobster'},
        {'sku': 'SCL067', 'name': 'Sea Scallops', 'category': 'Scallops'},
        {'sku': 'SHR068', 'name': 'Peeled Deveined Shrimp', 'category': 'Shrimp'},
        {'sku': 'SLM069', 'name': 'Wild-Caught Salmon', 'category': 'Fish'},
        {'sku': 'TIL070', 'name': 'Tilapia Fillet', 'category': 'Fish'},
        {'sku': 'CRB071', 'name': 'Snow Crab Legs', 'category': 'Crab'},
        {'sku': 'MUS072', 'name': 'Mussels', 'category': 'Shellfish'},
        {'sku': 'CLA073', 'name': 'Littleneck Clams', 'category': 'Shellfish'},
        {'sku': 'SHR074', 'name': 'Jumbo Shrimp', 'category': 'Shrimp'},
        {'sku': 'SWF075', 'name': 'Swordfish Steak', 'category': 'Fish'},
        {'sku': 'SLM076', 'name': 'Smoked Salmon', 'category': 'Fish'},
        {'sku': 'COD077', 'name': 'Haddock Fillet', 'category': 'Fish'},
        {'sku': 'SCL078', 'name': 'Bay Scallops', 'category': 'Scallops'},
        {'sku': 'LOB079', 'name': 'Spiny Lobster Tails', 'category': 'Lobster'},
        {'sku': 'TUN080', 'name': 'Ahi Tuna', 'category': 'Fish'}
    ],
    'Bakery': [
        {'sku': 'BRD081', 'name': 'Pepperidge Farm White Bread', 'category': 'Bread'},
        {'sku': 'BGL082', 'name': 'Thomas’ Everything Bagels', 'category': 'Bagels'},
        {'sku': 'CKE083', 'name': 'Entenmann’s Chocolate Cake', 'category': 'Cakes'},
        {'sku': 'MUF084', 'name': 'Blueberry Muffins', 'category': 'Muffins'},
        {'sku': 'DON085', 'name': 'Krispy Kreme Glazed Donuts', 'category': 'Donuts'},
        {'sku': 'CRO086', 'name': 'Croissants', 'category': 'Pastries'},
        {'sku': 'BRD087', 'name': 'Sourdough Loaf', 'category': 'Bread'},
        {'sku': 'BGL088', 'name': 'Plain Bagels', 'category': 'Bagels'},
        {'sku': 'CKE089', 'name': 'Carrot Cake', 'category': 'Cakes'},
        {'sku': 'MUF090', 'name': 'Banana Nut Muffins', 'category': 'Muffins'},
        {'sku': 'BRD091', 'name': 'Rye Bread', 'category': 'Bread'},
        {'sku': 'DON092', 'name': 'Chocolate Glazed Donuts', 'category': 'Donuts'},
        {'sku': 'CRO093', 'name': 'Almond Croissants', 'category': 'Pastries'},
        {'sku': 'BGL094', 'name': 'Sesame Bagels', 'category': 'Bagels'},
        {'sku': 'CKE095', 'name': 'Red Velvet Cake', 'category': 'Cakes'},
        {'sku': 'MUF096', 'name': 'Chocolate Chip Muffins', 'category': 'Muffins'},
        {'sku': 'BRD097', 'name': 'Ciabatta Loaf', 'category': 'Bread'},
        {'sku': 'DON098', 'name': 'Powdered Donuts', 'category': 'Donuts'},
        {'sku': 'CRO099', 'name': 'Pain au Chocolat', 'category': 'Pastries'},
        {'sku': 'BGL100', 'name': 'Cinnamon Raisin Bagels', 'category': 'Bagels'}
    ],
    'Frozen': [
        {'sku': 'ICE101', 'name': 'Ben & Jerry’s Chocolate Fudge', 'category': 'Ice Cream'},
        {'sku': 'PIZ102', 'name': 'DiGiorno Pepperoni Pizza', 'category': 'Frozen Pizza'},
        {'sku': 'VEG103', 'name': 'Birds Eye Mixed Vegetables', 'category': 'Frozen Vegetables'},
        {'sku': 'FRE104', 'name': 'Ore-Ida French Fries', 'category': 'Frozen Potatoes'},
        {'sku': 'DIN105', 'name': 'Stouffer’s Lasagna', 'category': 'Frozen Meals'},
        {'sku': 'ICE106', 'name': 'Haagen-Dazs Vanilla', 'category': 'Ice Cream'},
        {'sku': 'PIZ107', 'name': 'Tombstone Cheese Pizza', 'category': 'Frozen Pizza'},
        {'sku': 'VEG108', 'name': 'Green Giant Corn', 'category': 'Frozen Vegetables'},
        {'sku': 'FRE109', 'name': 'Tater Tots', 'category': 'Frozen Potatoes'},
        {'sku': 'DIN110', 'name': 'Marie Callender’s Pot Pie', 'category': 'Frozen Meals'},
        {'sku': 'ICE111', 'name': 'Breyers Cookies & Cream', 'category': 'Ice Cream'},
        {'sku': 'PIZ112', 'name': 'Red Baron Supreme Pizza', 'category': 'Frozen Pizza'},
        {'sku': 'VEG113', 'name': 'Peas & Carrots', 'category': 'Frozen Vegetables'},
        {'sku': 'FRE114', 'name': 'Sweet Potato Fries', 'category': 'Frozen Potatoes'},
        {'sku': 'DIN115', 'name': 'Lean Cuisine Alfredo', 'category': 'Frozen Meals'},
        {'sku': 'ICE116', 'name': 'Talenti Gelato', 'category': 'Ice Cream'},
        {'sku': 'PIZ117', 'name': 'California Pizza Kitchen BBQ', 'category': 'Frozen Pizza'},
        {'sku': 'VEG118', 'name': 'Frozen Broccoli Florets', 'category': 'Frozen Vegetables'},
        {'sku': 'FRE119', 'name': 'Onion Rings', 'category': 'Frozen Potatoes'},
        {'sku': 'DIN120', 'name': 'Amy’s Vegetable Lasagna', 'category': 'Frozen Meals'}
    ],
    'Grocery': [
        {'sku': 'CER121', 'name': 'Kellogg’s Corn Flakes', 'category': 'Cereal'},
        {'sku': 'PAS122', 'name': 'Barilla Spaghetti', 'category': 'Pasta'},
        {'sku': 'CAN123', 'name': 'Campbell’s Tomato Soup', 'category': 'Canned Soup'},
        {'sku': 'RIC124', 'name': 'Uncle Ben’s White Rice', 'category': 'Rice'},
        {'sku': 'SNA125', 'name': 'Lay’s Classic Chips', 'category': 'Chips'},
        {'sku': 'CER126', 'name': 'Cheerios', 'category': 'Cereal'},
        {'sku': 'PAS127', 'name': 'Ronzoni Penne', 'category': 'Pasta'},
        {'sku': 'CAN128', 'name': 'Progresso Chicken Noodle', 'category': 'Canned Soup'},
        {'sku': 'RIC129', 'name': 'Minute Brown Rice', 'category': 'Rice'},
        {'sku': 'SNA130', 'name': 'Doritos Nacho Cheese', 'category': 'Chips'},
        {'sku': 'CER131', 'name': 'Special K Red Berries', 'category': 'Cereal'},
        {'sku': 'PAS132', 'name': 'De Cecco Fettuccine', 'category': 'Pasta'},
        {'sku': 'CAN133', 'name': 'Amy’s Lentil Soup', 'category': 'Canned Soup'},
        {'sku': 'RIC134', 'name': 'Jasmine Rice', 'category': 'Rice'},
        {'sku': 'SNA135', 'name': 'Cheetos Puffs', 'category': 'Chips'},
        {'sku': 'CER136', 'name': 'Frosted Flakes', 'category': 'Cereal'},
        {'sku': 'PAS137', 'name': 'Buitoni Ravioli', 'category': 'Pasta'},
        {'sku': 'CAN138', 'name': 'Heinz Beanz', 'category': 'Canned Beans'},
        {'sku': 'RIC139', 'name': 'Basmati Rice', 'category': 'Rice'},
        {'sku': 'SNA140', 'name': 'Pringles Original', 'category': 'Chips'}
    ],
    'Beverages': [
        {'sku': 'COK141', 'name': 'Coca-Cola Classic', 'category': 'Soda'},
        {'sku': 'WAT142', 'name': 'Fiji Bottled Water', 'category': 'Water'},
        {'sku': 'JUI143', 'name': 'Tropicana Orange Juice', 'category': 'Juice'},
        {'sku': 'TEA144', 'name': 'Lipton Iced Tea', 'category': 'Tea'},
        {'sku': 'COF145', 'name': 'Starbucks Ground Coffee', 'category': 'Coffee'},
        {'sku': 'COK146', 'name': 'Pepsi', 'category': 'Soda'},
        {'sku': 'WAT147', 'name': 'Evian Water', 'category': 'Water'},
        {'sku': 'JUI148', 'name': 'Ocean Spray Cranberry', 'category': 'Juice'},
        {'sku': 'TEA149', 'name': 'Pure Leaf Green Tea', 'category': 'Tea'},
        {'sku': 'COF150', 'name': 'Folgers Classic Roast', 'category': 'Coffee'},
        {'sku': 'COK151', 'name': 'Sprite', 'category': 'Soda'},
        {'sku': 'WAT152', 'name': 'Dasani Water', 'category': 'Water'},
        {'sku': 'JUI153', 'name': 'Minute Maid Apple Juice', 'category': 'Juice'},
        {'sku': 'TEA154', 'name': 'Arizona Green Tea', 'category': 'Tea'},
        {'sku': 'COF155', 'name': 'Dunkin’ Donuts Coffee', 'category': 'Coffee'},
        {'sku': 'COK156', 'name': 'Dr Pepper', 'category': 'Soda'},
        {'sku': 'WAT157', 'name': 'Poland Spring Water', 'category': 'Water'},
        {'sku': 'JUI158', 'name': 'Welch’s Grape Juice', 'category': 'Juice'},
        {'sku': 'TEA159', 'name': 'Tazo Black Tea', 'category': 'Tea'},
        {'sku': 'COF160', 'name': 'Peet’s Major Dickason’s', 'category': 'Coffee'}
    ],
    'Deli': [
        {'sku': 'HAM161', 'name': 'Boar’s Head Honey Ham', 'category': 'Deli Meat'},
        {'sku': 'TUR162', 'name': 'Butterball Turkey Breast', 'category': 'Deli Meat'},
        {'sku': 'CHS163', 'name': 'Boar’s Head Swiss Cheese', 'category': 'Deli Cheese'},
        {'sku': 'SAL164', 'name': 'Chicken Salad', 'category': 'Prepared Salads'},
        {'sku': 'HUM165', 'name': 'Sabra Classic Hummus', 'category': 'Hummus'},
        {'sku': 'HAM166', 'name': 'Black Forest Ham', 'category': 'Deli Meat'},
        {'sku': 'TUR167', 'name': 'Oven-Roasted Turkey', 'category': 'Deli Meat'},
        {'sku': 'CHS168', 'name': 'Provolone Cheese', 'category': 'Deli Cheese'},
        {'sku': 'SAL169', 'name': 'Tuna Salad', 'category': 'Prepared Salads'},
        {'sku': 'HUM170', 'name': 'Roasted Red Pepper Hummus', 'category': 'Hummus'},
        {'sku': 'HAM171', 'name': 'Virginia Ham', 'category': 'Deli Meat'},
        {'sku': 'TUR172', 'name': 'Smoked Turkey Breast', 'category': 'Deli Meat'},
        {'sku': 'CHS173', 'name': 'Cheddar Slices', 'category': 'Deli Cheese'},
        {'sku': 'SAL174', 'name': 'Egg Salad', 'category': 'Prepared Salads'},
        {'sku': 'HUM175', 'name': 'Garlic Hummus', 'category': 'Hummus'},
        {'sku': 'HAM176', 'name': 'Prosciutto', 'category': 'Deli Meat'},
        {'sku': 'TUR177', 'name': 'Peppered Turkey', 'category': 'Deli Meat'},
        {'sku': 'CHS178', 'name': 'Muenster Cheese', 'category': 'Deli Cheese'},
        {'sku': 'SAL179', 'name': 'Potato Salad', 'category': 'Prepared Salads'},
        {'sku': 'HUM180', 'name': 'Spicy Hummus', 'category': 'Hummus'}
    ],
    'Health & Beauty': [
        {'sku': 'SHP181', 'name': 'Dove Shampoo', 'category': 'Shampoo'},
        {'sku': 'CON182', 'name': 'Pantene Conditioner', 'category': 'Conditioner'},
        {'sku': 'SOAP183', 'name': 'Irish Spring Soap', 'category': 'Soap'},
        {'sku': 'TTH184', 'name': 'Colgate Toothpaste', 'category': 'Toothpaste'},
        {'sku': 'LOT185', 'name': 'CeraVe Lotion', 'category': 'Lotion'},
        {'sku': 'SHP186', 'name': 'Head & Shoulders', 'category': 'Shampoo'},
        {'sku': 'CON187', 'name': 'Herbal Essences Conditioner', 'category': 'Conditioner'},
        {'sku': 'SOAP188', 'name': 'Dove Body Wash', 'category': 'Body Wash'},
        {'sku': 'TTH189', 'name': 'Crest 3D White', 'category': 'Toothpaste'},
        {'sku': 'LOT190', 'name': 'Nivea Body Lotion', 'category': 'Lotion'},
        {'sku': 'SHP191', 'name': 'Suave Shampoo', 'category': 'Shampoo'},
        {'sku': 'CON192', 'name': 'Garnier Conditioner', 'category': 'Conditioner'},
        {'sku': 'SOAP193', 'name': 'Dial Antibacterial Soap', 'category': 'Soap'},
        {'sku': 'TTH194', 'name': 'Sensodyne Toothpaste', 'category': 'Toothpaste'},
        {'sku': 'LOT195', 'name': 'Aveeno Daily Moisturizer', 'category': 'Lotion'},
        {'sku': 'SHP196', 'name': 'L’Oréal Shampoo', 'category': 'Shampoo'},
        {'sku': 'CON197', 'name': 'Tresemmé Conditioner', 'category': 'Conditioner'},
        {'sku': 'SOAP198', 'name': 'Softsoap Body Wash', 'category': 'Body Wash'},
        {'sku': 'TTH199', 'name': 'Tom’s of Maine Toothpaste', 'category': 'Toothpaste'},
        {'sku': 'LOT200', 'name': 'Eucerin Cream', 'category': 'Lotion'}
    ]
}

# Generate large sample order: 200 items, ~600 cases, 100 categories, 10 aisles
def generate_large_order():
    aisles = [f"Aisle {i+1}" for i in range(10)]
    shelves = [f"Shelf {j+1}" for j in range(20)]  # Assume 20 shelves per aisle
    items = []
    for dept, dept_items in departments.items():
        for item in dept_items:
            item_copy = item.copy()
            item_copy['aisle'] = random.choice(aisles)
            item_copy['shelf'] = random.choice(shelves)  # Add shelf location
            item_copy['quantity'] = random.randint(1, 5)
            item_copy['unit'] = 'cases'
            items.append(item_copy)
    
    # Adjust quantities to reach ~600 cases
    total_cases = sum(item['quantity'] for item in items)
    while total_cases < 600:
        for item in items:
            item['quantity'] += 1
            total_cases += 1
            if total_cases >= 600:
                break
    
    return {
        'order_id': 'PO-2025-0821-LARGE',
        'items': items,
        'notes': 'Group by category/aisle for mixed pallets, ~60 cases per pallet. Covers 100 categories across 10 aisles.',
        'total_cases': total_cases
    }

supermarket_order = generate_large_order()

# Simulate LOC SMS inventory (SKU: stock level)
loc_sms_inventory = {item['sku']: random.randint(0, 10) for item in supermarket_order['items']}

# Simulate e-tags (SKU: {'display': 'Stock: X, Price: $Y, Image: url'})
e_tags = {item['sku']: {'stock': loc_sms_inventory[item['sku']], 'price': random.uniform(1.0, 10.0), 'image': f"img_{item['sku']}.jpg"} for item in supermarket_order['items']}

# Parse mock EDI 856 ASN to extract pallets
def parse_edi_856(mock_edi):
    # Simulated parsing: Extract pallets from EDI lines
    pallets = []
    current_pallet = None
    for line in mock_edi.split('\n'):
        if line.startswith('HL') and 'P' in line:
            if current_pallet:
                pallets.append(current_pallet)
            current_pallet = {'contents': [], 'pallet_id': '', 'label': ''}
        elif line.startswith('MAN*GM*'):
            current_pallet['label'] = line.split('*')[2]
            current_pallet['pallet_id'] = line.split('*')[2]
        elif line.startswith('LIN'):
            sku = line.split('*SK*')[1].split('*')[0]
            name = line.split('*VN*')[1] if '*VN*' in line else ''
            current_pallet['contents'].append({'sku': sku, 'name': name, 'quantity': 0, 'aisle': '', 'shelf': '', 'category': ''})
        elif line.startswith('SN1'):
            qty = line.split('*')[2]
            current_pallet['contents'][-1]['quantity'] = int(qty)
        elif line.startswith('REF*ZZ*'):
            parts = line.split('*')
            current_pallet['contents'][-1]['aisle'] = parts[2]
            current_pallet['contents'][-1]['shelf'] = parts[3]
            current_pallet['contents'][-1]['category'] = parts[4]
    if current_pallet:
        pallets.append(current_pallet)
    return pallets

class RawDataWindow(tk.Toplevel):
    def __init__(self, parent, data, title="Raw Data"):
        super().__init__(parent)
        self.title(title)
        self.geometry("800x600")
        
        listbox = Listbox(self, height=30, width=100)
        listbox.pack(pady=10, padx=10)
        scrollbar = Scrollbar(self)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=listbox.yview)
        
        if title == "Raw EDI 856 ASN Data":
            for line in data.split('\n'):
                listbox.insert(tk.END, line)
        else:
            listbox.insert(tk.END, f"Order ID: {data['order_id']}")
            listbox.insert(tk.END, f"Total Cases: {data['total_cases']}")
            listbox.insert(tk.END, f"Notes: {data['notes']}")
            listbox.insert(tk.END, "Items:")
            for item in data['items']:
                listbox.insert(tk.END, f"  - {item['name']} (SKU: {item['sku']}, Category: {item['category']}, Aisle: {item['aisle']}, Shelf: {item['shelf']}) - Qty: {item['quantity']} {item['unit']}")

class SupermarketGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Supermarket Demo - Receiving & Stocking")
        self.root.geometry("800x600")
        
        self.raw_order_btn = tk.Button(root, text="View Raw Order Data in Another Window", command=self.view_raw_order)
        self.raw_order_btn.pack(pady=10)
        
        self.receive_asn_btn = tk.Button(root, text="Receive EDI 856 ASN from Warehouse", command=self.receive_asn)
        self.receive_asn_btn.pack(pady=20)
        
        self.asn_summary_label = tk.Label(root, text="")
        self.asn_summary_label.pack(pady=10)
        
        self.pre_load_btn = tk.Button(root, text="Pre-Load Expected Pallets into LOC SMS", command=self.pre_load_pallets, state=tk.DISABLED)
        self.pre_load_btn.pack(pady=10)
        
        self.scan_pallet_btn = tk.Button(root, text="Simulate Scanning Pallet Slip", command=self.scan_pallet, state=tk.DISABLED)
        self.scan_pallet_btn.pack(pady=10)
        
        self.update_inventory_btn = tk.Button(root, text="Update Inventory in LOC SMS", command=self.update_inventory, state=tk.DISABLED)
        self.update_inventory_btn.pack(pady=10)
        
        self.sync_etags_btn = tk.Button(root, text="Sync E-tags for Stocking", command=self.sync_etags, state=tk.DISABLED)
        self.sync_etags_btn.pack(pady=10)
        
        self.pallets = []  # Parsed pallets from ASN
        self.scanned_pallets = []  # Simulated scanned pallets
        
        # Mock EDI 856 from warehouse (use generate_edi_856 from warehouse demo)
        self.mock_edi_856 = generate_edi_856(pack_pallets(supermarket_order['items']), supermarket_order['order_id'])  # Simulate warehouse's EDI
    
    def view_raw_order(self):
        RawDataWindow(self.root, supermarket_order, title="Raw Order Data")
    
    def receive_asn(self):
        self.pallets = parse_edi_856(self.mock_edi_856)
        summary = f"ASN Received for Order ID: {supermarket_order['order_id']}\n"
        summary += f"Total Pallets: {len(self.pallets)}\n"
        summary += f"Total Cases: {sum(sum(item['quantity'] for item in pallet['contents']) for pallet in self.pallets)}\n"
        summary += "Sample Pallet (first pallet, first 5 items):\n"
        if self.pallets:
            for item in self.pallets[0]['contents'][:5]:
                summary += f"  - {item['name']} (SKU: {item['sku']}, Aisle: {item['aisle']}, Shelf: {item['shelf']}) - Qty: {item['quantity']}\n"
        self.asn_summary_label.config(text=summary)
        messagebox.showinfo("ASN Received", "EDI 856 ASN received and parsed.")
        print("\n=== Raw EDI 856 ASN Data ===")
        print(self.mock_edi_856)
        print("=== End EDI 856 ASN Data ===\n")
        self.pre_load_btn.config(state=tk.NORMAL)
    
    def pre_load_pallets(self):
        # Simulate loading into LOC SMS (e.g., DB insert)
        pre_load_log = f"Pre-loaded {len(self.pallets)} pallets into LOC SMS receiving module.\n"
        pre_load_log += "Ready for delivery scanning."
        messagebox.showinfo("Pre-Load Complete", pre_load_log)
        self.scan_pallet_btn.config(state=tk.NORMAL)
    
    def scan_pallet(self):
        # Simulate scanning all pallets (in production, loop over scans)
        self.scanned_pallets = self.pallets[:]  # Assume all match ASN
        scan_log = f"Scanned {len(self.scanned_pallets)} pallets.\n"
        scan_log += "All pallets verified against ASN.\n"
        for pallet in self.scanned_pallets[:3]:  # Show sample
            scan_log += f"Pallet {pallet['pallet_id']} scanned: {len(pallet['contents'])} items, Label: {pallet['label']}\n"
        scan_log += "... (full details in console)"
        print("Scanned Pallets:", [f"{p['pallet_id']}: {len(p['contents'])} items" for p in self.scanned_pallets])
        messagebox.showinfo("Scanning Simulated", scan_log)
        self.update_inventory_btn.config(state=tk.NORMAL)
    
    def update_inventory(self):
        # Update LOC SMS inventory
        update_count = 0
        for pallet in self.scanned_pallets:
            for item in pallet['contents']:
                sku = item['sku']
                if sku in loc_sms_inventory:
                    loc_sms_inventory[sku] += item['quantity']
                    update_count += 1
        update_log = f"Updated inventory for {update_count} items in LOC SMS.\n"
        update_log += "Sample Updates (first 5):\n"
        for sku in list(loc_sms_inventory.keys())[:5]:
            update_log += f"  - SKU {sku}: New Stock {loc_sms_inventory[sku]}\n"
        messagebox.showinfo("Inventory Updated", update_log)
        self.sync_etags_btn.config(state=tk.NORMAL)
    
    def sync_etags(self):
        # Sync e-tags with updated stock
        sync_log = f"Synced e-tags for {len(e_tags)} items.\n"
        sync_log += "Stocking Guidance: Items grouped by aisle/shelf for efficient putaway.\n"
        sync_log += "Sample E-tags (first 5):\n"
        for sku in list(e_tags.keys())[:5]:
            e_tags[sku]['stock'] = loc_sms_inventory[sku]
            sync_log += f"  - SKU {sku}: Stock {e_tags[sku]['stock']}, Price ${e_tags[sku]['price']:.2f}, Image {e_tags[sku]['image']}\n"
        messagebox.showinfo("E-tags Synced", sync_log)

def generate_edi_856(pallets, order_id):
    edi_lines = [
        "ISA*00*          *00*          *ZZ*WAREHOUSEID   *ZZ*SUPERMARKETID *250821*1902*U*00401*000000001*0*P*>",
        "GS*SH*WAREHOUSEID*SUPERMARKETID*20250821*1902*1*X*004010",
        "ST*856*0001",
        f"BSN*00*{order_id}*20250821*1902*0001"
    ]
    
    # Shipment level
    total_pallets = len(pallets)
    total_cases = sum(sum(item['quantity'] for item in pallet['contents']) for pallet in pallets)
    edi_lines.append(f"HL*1**S*1")
    edi_lines.append(f"TD1*PLT*{total_pallets}****G*{total_cases}*CS")
    edi_lines.append(f"REF*BM*SHIP-{order_id}")
    edi_lines.append("DTM*011*20250822")
    
    # Pallet and item levels
    hl_count = 2
    for pallet in pallets:
        edi_lines.append(f"HL*{hl_count}*1*P")
        edi_lines.append(f"MAN*GM*{pallet['label'].split(': ')[1]}")
        for item in pallet['contents']:
            edi_lines.append(f"LIN*{hl_count}*SK*{item['sku']}*VN*{item['name']}")
            edi_lines.append(f"SN1*{hl_count}*{item['quantity']}*{item['unit']}")
            edi_lines.append(f"REF*ZZ*{item['aisle']}*{item['shelf']}*{item['category']}")
            hl_count += 1
    
    edi_lines.append(f"SE*{len(edi_lines) - 2}*0001")
    edi_lines.append("GE*1*1")
    edi_lines.append("IEA*1*000000001")
    
    return "\n".join(edi_lines)

# Warehouse pallet packing logic (simulated for ASN generation)
def pack_pallets(items):
    items_sorted = sorted(items, key=lambda x: (x['aisle'], int(x['shelf'].split()[1])))
    pallets = []
    current_pallet = {'contents': [], 'total_cases': 0}
    pallet_count = 1
    
    for item in items_sorted:
        if current_pallet['total_cases'] + item['quantity'] > 60 and current_pallet['contents']:
            pallets.append({
                'pallet_id': f'PALLET-{pallet_count:03d}',
                'contents': current_pallet['contents'],
                'total_cases': current_pallet['total_cases'],
                'label': f'SSCC-18: 0012345678901234{pallet_count:03d}',
                'aisle': current_pallet['contents'][0]['aisle'],
                'shelf_range': f"{current_pallet['contents'][0]['shelf']}-{current_pallet['contents'][-1]['shelf']}"
            })
            pallet_count += 1
            current_pallet = {'contents': [], 'total_cases': 0}
        
        current_pallet['contents'].append(item)
        current_pallet['total_cases'] += item['quantity']
    
    if current_pallet['contents']:
        pallets.append({
            'pallet_id': f'PALLET-{pallet_count:03d}',
            'contents': current_pallet['contents'],
            'total_cases': current_pallet['total_cases'],
            'label': f'SSCC-18: 0012345678901234{pallet_count:03d}',
            'aisle': current_pallet['contents'][0]['aisle'],
            'shelf_range': f"{current_pallet['contents'][0]['shelf']}-{current_pallet['contents'][-1]['shelf']}"
        })
    
    return pallets

if __name__ == "__main__":
    root = tk.Tk()
    app = SupermarketGUI(root)
    root.mainloop()