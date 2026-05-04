# 🛵 Grocery Delivery Profit Calculator

A simple web tool for delivery riders to calculate profit/loss when sourcing groceries from a local store (like Rajmandir) and comparing with platform prices on Zepto, Blinkit, and Swiggy Instamart.

---

## Features
- 25 pre-loaded grocery items with real platform prices
- Add items from catalog or create new items on the fly
- Auto profit/loss calculation per item, per platform
- Color-coded dashboard (green = profit, red = loss)
- Filter by platform
- Download results as CSV
- Save new items to catalog for future use

---

## How to Run

### Step 1 — Install dependencies
Open your terminal and run:
```
pip install streamlit pandas
```

### Step 2 — Run the app
```
streamlit run app.py
```

### Step 3 — Open in browser
Streamlit will auto-open at: http://localhost:8501

---

## How to Use

1. **Select an item** from the catalog dropdown (or choose "New item" to add one not in the list)
2. **Enter quantity** and **purchase price** from Rajmandir
3. Click **"Add to order"**
4. View the profit/loss dashboard on the right
5. Filter by platform (Zepto / Blinkit / Instamart) to compare
6. Download the CSV for your records

---

## File Structure
```
grocery_tool/
├── app.py              ← Main Streamlit application
├── requirements.txt    ← Python dependencies
├── README.md           ← This file
└── catalog.json        ← Auto-created when you save new items
```
