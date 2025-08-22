import tkinter as tk
from tkinter import messagebox, Listbox, Scrollbar
import random

# Define departments and sample items with categories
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
        'notes': 'Group by aisle/shelf for mixed pallets, ~60 cases per pallet. Covers 100 categories across 10 aisles.',
        'total_cases': total_cases
    }

supermarket_order = generate_large_order()

# Warehouse inventory mapping
warehouse_mapping = {}
for item in supermarket_order['items']:
    warehouse_mapping[item['sku']] = {
        'location': f"Bin {random.choice('ABCDE')}{random.randint(1,10):02d}",
        'available': item['quantity'] + random.randint(10, 50)
    }

# Pallet packing logic: Group by aisle/shelf for ~60 cases per pallet
def pack_pallets(items):
    # Sort by aisle and shelf (extract numeric part for shelf sorting)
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
                'aisle': current_pallet['contents'][0]['aisle'],  # First item's aisle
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

# Generate mock EDI 856
def generate_edi_856(pallets, order_id):
    edi_lines = [
        "ISA*00*          *00*          *ZZ*WAREHOUSEID   *ZZ*SUPERMARKETID *250821*1902*U*00401*000000001*0*P*>",
        "GS*SH*WAREHOUSEID*SUPERMARKETID*20250821*1902*1*X*004010",
        "ST*856*0001",
        f"BSN*00*{order_id}*20250821*1902*0001"
    ]
    
    # Shipment level
    total_pallets = len(pallets)
    total_cases = sum(pallet['total_cases'] for pallet in pallets)
    edi_lines.append(f"HL*1**S*1")
    edi_lines.append(f"TD1*PLT*{total_pallets}****බ*G*{total_cases}*CS")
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

class RawDataWindow(tk.Toplevel):
    def __init__(self, parent, order):
        super().__init__(parent)
        self.title("Raw Order Data")
        self.geometry("800x600")
        
        listbox = Listbox(self, height=30, width=100)
        listbox.pack(pady=10, padx=10)
        scrollbar = Scrollbar(self)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=listbox.yview)
        
        listbox.insert(tk.END, f"Order ID: {order['order_id']}")
        listbox.insert(tk.END, f"Total Cases: {order['total_cases']}")
        listbox.insert(tk.END, f"Notes: {order['notes']}")
        listbox.insert(tk.END, "Items:")
        for item in order['items']:
            listbox.insert(tk.END, f"  - {item['name']} (SKU: {item['sku']}, Category: {item['category']}, Aisle: {item['aisle']}, Shelf: {item['shelf']}) - Qty: {item['quantity']} {item['unit']}")

class WarehouseGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Central Warehouse Demo - Shelf-Optimized Packing")
        self.root.geometry("800x600")
        
        self.raw_data_btn = tk.Button(root, text="View Raw Order Data in Another Window", command=self.view_raw_data)
        self.raw_data_btn.pack(pady=10)
        
        self.receive_btn = tk.Button(root, text="Receive Order from Supermarket", command=self.receive_order)
        self.receive_btn.pack(pady=20)
        
        self.order_label = tk.Label(root, text="")
        self.order_label.pack(pady=10)
        
        self.map_btn = tk.Button(root, text="Map to Warehouse Inventory", command=self.map_order, state=tk.DISABLED)
        self.map_btn.pack(pady=10)
        
        self.mapping_label = tk.Label(root, text="")
        self.mapping_label.pack(pady=10)
        
        self.pick_btn = tk.Button(root, text="Simulate Picking", command=self.pick_items, state=tk.DISABLED)
        self.pick_btn.pack(pady=10)
        
        self.pack_btn = tk.Button(root, text="Pack into Pallets (~60 cases each)", command=self.pack_pallets_gui, state=tk.DISABLED)
        self.pack_btn.pack(pady=10)
        
        self.ship_btn = tk.Button(root, text="Prepare for Shipping & Print EDI 856", command=self.ship_order, state=tk.DISABLED)
        self.ship_btn.pack(pady=10)
        
        self.pallets = []
    
    def view_raw_data(self):
        RawDataWindow(self.root, supermarket_order)
    
    def receive_order(self):
        summary = f"Order ID: {supermarket_order['order_id']}\n"
        summary += f"Total Items: {len(supermarket_order['items'])}\n"
        summary += f"Total Cases: {supermarket_order['total_cases']}\n"
        summary += f"Notes: {supermarket_order['notes']}\n"
        summary += "Sample Items (first 5):\n"
        for item in supermarket_order['items'][:5]:
            summary += f"  - {item['name']} (SKU: {item['sku']}, Cat: {item['category']}, Aisle: {item['aisle']}, Shelf: {item['shelf']}) - Qty: {item['quantity']}\n"
        self.order_label.config(text=summary)
        messagebox.showinfo("Order Received", "Large order received from supermarket.")
        self.map_btn.config(state=tk.NORMAL)
    
    def map_order(self):
        shortages = 0
        for item in supermarket_order['items']:
            sku = item['sku']
            if sku in warehouse_mapping:
                avail = warehouse_mapping[sku]['available']
                if avail < item['quantity']:
                    shortages += 1
        mapping_text = f"Mapping Summary: {len(supermarket_order['items'])} items mapped.\nShortages: {shortages}\nAll locations assigned."
        self.mapping_label.config(text=mapping_text)
        messagebox.showinfo("Mapping Complete", "Order mapped to warehouse locations.")
        self.pick_btn.config(state=tk.NORMAL)
    
    def pick_items(self):
        pick_log = f"Picking Summary: Processed {len(supermarket_order['items'])} items.\n"
        for item in supermarket_order['items']:
            sku = item['sku']
            if sku in warehouse_mapping:
                warehouse_mapping[sku]['available'] -= item['quantity']
        messagebox.showinfo("Picking Simulated", pick_log + "All items picked from locations.")
        self.pack_btn.config(state=tk.NORMAL)
    
    def pack_pallets_gui(self):
        self.pallets = pack_pallets(supermarket_order['items'])
        pack_log = f"Packing Summary: {len(self.pallets)} pallets created.\n"
        for pallet in self.pallets[:5]:
            pack_log += f"{pallet['pallet_id']} - Total Cases: {pallet['total_cases']}, Items: {len(pallet['contents'])} ({pallet['aisle']}, {pallet['shelf_range']})\n"
            pack_log += f"  Label: {pallet['label']}\n"
        pack_log += "... (full details in console)"
        print("Full Pallets:", [f"{p['pallet_id']}: {p['total_cases']} cases, {len(p['contents'])} items, {p['aisle']}, {p['shelf_range']}" for p in self.pallets])
        messagebox.showinfo("Packing Complete", pack_log)
        self.ship_btn.config(state=tk.NORMAL)
    
    def ship_order(self):
        edi_856 = generate_edi_856(self.pallets, supermarket_order['order_id'])
        print("\n=== Raw EDI 856 Data ===")
        print(edi_856)
        print("=== End EDI 856 Data ===\n")
        messagebox.showinfo("Shipping Prepared", "Order packed into ~60-case pallets. EDI 856 printed to console.")

if __name__ == "__main__":
    root = tk.Tk()
    app = WarehouseGUI(root)
    root.mainloop()