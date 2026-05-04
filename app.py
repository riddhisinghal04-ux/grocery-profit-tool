import streamlit as st
import pandas as pd
import json
import os

st.set_page_config(page_title="Grocery Delivery Profit Calculator", layout="wide")

# ─── Catalog (item: {zepto, blinkit, instamart} prices in ₹) ───────────────
DEFAULT_CATALOG = {
    "Milk (1L)":           {"zepto": 68,  "blinkit": 66,  "instamart": 67},
    "Bread (white)":       {"zepto": 45,  "blinkit": 44,  "instamart": 46},
    "Eggs (12 pcs)":       {"zepto": 90,  "blinkit": 89,  "instamart": 91},
    "Rice (1kg)":          {"zepto": 65,  "blinkit": 63,  "instamart": 64},
    "Atta (1kg)":          {"zepto": 55,  "blinkit": 54,  "instamart": 56},
    "Tomato (1kg)":        {"zepto": 40,  "blinkit": 38,  "instamart": 42},
    "Onion (1kg)":         {"zepto": 35,  "blinkit": 34,  "instamart": 36},
    "Potato (1kg)":        {"zepto": 30,  "blinkit": 29,  "instamart": 31},
    "Butter (100g)":       {"zepto": 58,  "blinkit": 57,  "instamart": 59},
    "Curd (500g)":         {"zepto": 38,  "blinkit": 37,  "instamart": 39},
    "Sugar (1kg)":         {"zepto": 48,  "blinkit": 47,  "instamart": 49},
    "Salt (1kg)":          {"zepto": 22,  "blinkit": 20,  "instamart": 21},
    "Cooking Oil (1L)":    {"zepto": 145, "blinkit": 142, "instamart": 144},
    "Dal (500g)":          {"zepto": 72,  "blinkit": 70,  "instamart": 73},
    "Maggi (70g)":         {"zepto": 14,  "blinkit": 14,  "instamart": 15},
    "Biscuits (Parle-G)":  {"zepto": 10,  "blinkit": 10,  "instamart": 10},
    "Tea (250g)":          {"zepto": 115, "blinkit": 112, "instamart": 116},
    "Coffee (50g)":        {"zepto": 95,  "blinkit": 93,  "instamart": 96},
    "Soap (100g)":         {"zepto": 35,  "blinkit": 34,  "instamart": 36},
    "Shampoo (80ml)":      {"zepto": 85,  "blinkit": 83,  "instamart": 86},
    "Toothpaste (100g)":   {"zepto": 62,  "blinkit": 60,  "instamart": 63},
    "Banana (dozen)":      {"zepto": 48,  "blinkit": 46,  "instamart": 50},
    "Apple (1kg)":         {"zepto": 160, "blinkit": 155, "instamart": 158},
    "Paneer (200g)":       {"zepto": 88,  "blinkit": 86,  "instamart": 89},
    "Chips (Lays 26g)":    {"zepto": 20,  "blinkit": 20,  "instamart": 20},
}

CATALOG_FILE = "/home/claude/grocery_tool/catalog.json"

def load_catalog():
    if os.path.exists(CATALOG_FILE):
        with open(CATALOG_FILE) as f:
            return json.load(f)
    return DEFAULT_CATALOG.copy()

def save_catalog(catalog):
    with open(CATALOG_FILE, "w") as f:
        json.dump(catalog, f, indent=2)

# ─── Session state init ────────────────────────────────────────────────────
if "catalog" not in st.session_state:
    st.session_state.catalog = load_catalog()
if "cart" not in st.session_state:
    st.session_state.cart = []  # list of dicts

catalog = st.session_state.catalog

# ─── Header ───────────────────────────────────────────────────────────────
st.title("🛵 Grocery Delivery Profit Calculator")
st.caption("For delivery riders sourcing from Rajmandir & selling on Zepto / Blinkit / Swiggy Instamart")
st.divider()

# ─── Layout: left = input, right = dashboard ──────────────────────────────
left, right = st.columns([1, 1.6], gap="large")

# ════════════════════════════════════════════════
# LEFT PANEL — Add Items
# ════════════════════════════════════════════════
with left:
    st.subheader("➕ Add Item to Order")

    item_mode = st.radio("Item type", ["From catalog", "New item"], horizontal=True)

    if item_mode == "From catalog":
        selected_item = st.selectbox("Select item", sorted(catalog.keys()))
        if selected_item:
            p = catalog[selected_item]
            st.info(
                f"**Platform prices** — "
                f"Zepto: ₹{p['zepto']} | "
                f"Blinkit: ₹{p['blinkit']} | "
                f"Instamart: ₹{p['instamart']}"
            )

        quantity  = st.number_input("Quantity", min_value=1, value=1, step=1)
        buy_price = st.number_input("Purchase price from store (₹ per unit)", min_value=0.0, value=0.0, step=0.5, format="%.2f")

        if st.button("Add to order", type="primary", use_container_width=True):
            if buy_price <= 0:
                st.error("Please enter a valid purchase price.")
            else:
                p = catalog[selected_item]
                st.session_state.cart.append({
                    "item":      selected_item,
                    "qty":       quantity,
                    "buy":       buy_price,
                    "zepto":     p["zepto"],
                    "blinkit":   p["blinkit"],
                    "instamart": p["instamart"],
                })
                st.success(f"Added {quantity}x {selected_item}")

    else:  # New item
        new_name     = st.text_input("Item name")
        col1, col2   = st.columns(2)
        new_zepto    = col1.number_input("Zepto price (₹)",     min_value=0.0, step=0.5, format="%.2f")
        new_blinkit  = col2.number_input("Blinkit price (₹)",   min_value=0.0, step=0.5, format="%.2f")
        new_insta    = col1.number_input("Instamart price (₹)", min_value=0.0, step=0.5, format="%.2f")
        quantity     = col2.number_input("Quantity",            min_value=1,   value=1,  step=1)
        buy_price    = st.number_input("Purchase price from store (₹ per unit)", min_value=0.0, value=0.0, step=0.5, format="%.2f")

        save_to_catalog = st.checkbox("Save this item to catalog for future use", value=True)

        if st.button("Add new item to order", type="primary", use_container_width=True):
            if not new_name.strip():
                st.error("Please enter an item name.")
            elif buy_price <= 0:
                st.error("Please enter a valid purchase price.")
            elif new_zepto <= 0 or new_blinkit <= 0 or new_insta <= 0:
                st.error("Please enter all platform prices.")
            else:
                if save_to_catalog:
                    catalog[new_name.strip()] = {
                        "zepto": new_zepto, "blinkit": new_blinkit, "instamart": new_insta
                    }
                    save_catalog(catalog)
                    st.session_state.catalog = catalog

                st.session_state.cart.append({
                    "item":      new_name.strip(),
                    "qty":       quantity,
                    "buy":       buy_price,
                    "zepto":     new_zepto,
                    "blinkit":   new_blinkit,
                    "instamart": new_insta,
                })
                st.success(f"Added {quantity}x {new_name.strip()}")

    st.divider()

    # Clear cart
    if st.session_state.cart:
        if st.button("🗑️ Clear entire order", use_container_width=True):
            st.session_state.cart = []
            st.rerun()

# ════════════════════════════════════════════════
# RIGHT PANEL — Dashboard
# ════════════════════════════════════════════════
with right:
    st.subheader("📊 Profit / Loss Dashboard")

    if not st.session_state.cart:
        st.info("No items added yet. Add items from the left panel to see your profit analysis.")
    else:
        cart = st.session_state.cart

        # ── Build results table ──────────────────────────────────────────
        rows = []
        for i, entry in enumerate(cart):
            qty  = entry["qty"]
            buy  = entry["buy"]
            total_cost = buy * qty

            for platform in ["zepto", "blinkit", "instamart"]:
                sell       = entry[platform]
                total_sell = sell * qty
                profit     = total_sell - total_cost
                pct        = ((profit / total_cost) * 100) if total_cost > 0 else 0
                rows.append({
                    "idx":      i,
                    "Item":     entry["item"],
                    "Qty":      qty,
                    "Buy (₹)":  buy,
                    "Platform": platform.capitalize(),
                    "Sell (₹)": sell,
                    "Cost (₹)": round(total_cost, 2),
                    "Revenue (₹)": round(total_sell, 2),
                    "P/L (₹)":  round(profit, 2),
                    "P/L %":    round(pct, 1),
                })

        df = pd.DataFrame(rows)

        # ── Summary metric cards ─────────────────────────────────────────
        # Best platform by total profit
        platform_totals = df.groupby("Platform")["P/L (₹)"].sum()
        best_platform   = platform_totals.idxmax()
        best_profit     = platform_totals.max()
        total_items     = len(cart)
        total_cost_all  = sum(e["buy"] * e["qty"] for e in cart)

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Items in order", total_items)
        m2.metric("Total purchase cost", f"₹{total_cost_all:.0f}")
        m3.metric("Best platform", best_platform)
        m4.metric("Max profit (best platform)", f"₹{best_profit:.0f}")

        st.divider()

        # ── Per-platform profit summary ───────────────────────────────────
        st.markdown("#### Platform-wise total profit")
        pcols = st.columns(3)
        colors = {"Zepto": "🟣", "Blinkit": "🟠", "Instamart": "🟢"}
        for idx, (pname, total) in enumerate(platform_totals.items()):
            icon  = colors.get(pname, "⚪")
            delta = f"{'▲' if total >= 0 else '▼'} ₹{abs(total):.2f}"
            pcols[idx].metric(f"{icon} {pname}", f"₹{total:.2f}")

        st.divider()

        # ── Item-wise table ───────────────────────────────────────────────
        st.markdown("#### Item-wise breakdown")

        platform_filter = st.selectbox(
            "Show platform",
            ["All", "Zepto", "Blinkit", "Instamart"],
            key="pf"
        )

        display_df = df if platform_filter == "All" else df[df["Platform"] == platform_filter]
        display_df = display_df.drop(columns=["idx"]).reset_index(drop=True)

        def color_pl(val):
            if isinstance(val, (int, float)):
                if val > 0:
                    return "background-color: #d4edda; color: #155724;"
                elif val < 0:
                    return "background-color: #f8d7da; color: #721c24;"
            return ""

        styled = display_df.style.applymap(color_pl, subset=["P/L (₹)", "P/L %"])
        st.dataframe(styled, use_container_width=True, hide_index=True)

        # ── Remove individual items ───────────────────────────────────────
        st.divider()
        st.markdown("#### Remove an item")
        item_labels = [f"{i+1}. {e['item']} (x{e['qty']})" for i, e in enumerate(cart)]
        to_remove   = st.selectbox("Select item to remove", item_labels, key="rm")
        if st.button("Remove selected item"):
            idx = item_labels.index(to_remove)
            st.session_state.cart.pop(idx)
            st.rerun()

        # ── Download results ──────────────────────────────────────────────
        st.divider()
        csv = df.drop(columns=["idx"]).to_csv(index=False)
        st.download_button(
            label="⬇️ Download results as CSV",
            data=csv,
            file_name="delivery_profit_report.csv",
            mime="text/csv",
            use_container_width=True,
        )
