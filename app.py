import streamlit as st

# Page setup
st.set_page_config(page_title="Car Collection Hub", page_icon="🚗", layout="wide")

# Header
st.title("🚗 Car Collection Hub")
st.markdown("*Discover your dream car collection*")
st.markdown("---")

# Sidebar navigation
with st.sidebar:
    page = st.radio("Go to", ["🚘 Car Gallery", "📝 Feedback Form"])

# All car data in one place
cars = {
    "Ferrari": {"emoji": "🏎️", "hp": "986 HP", "speed": "2.5 sec", "price": "$400,000+", 
                "fact": "Logo came from a WWI fighter pilot!",
                "img": "https://images.unsplash.com/photo-1584345604476-8ec5e12e42dd?w=400"},
    "Lamborghini": {"emoji": "🐂", "hp": "769 HP", "speed": "2.9 sec", "price": "$300,000+",
                    "fact": "Started making tractors before supercars!",
                    "img": "https://images.unsplash.com/photo-1621135802920-133df287f89c?w=400"},
    "Tesla": {"emoji": "⚡", "hp": "1,020 HP", "speed": "1.99 sec", "price": "$100,000+",
              "fact": "Plaid mode named after Spaceballs movie!",
              "img": "https://images.unsplash.com/photo-1536700503339-1e4b06520771?w=400"},
    "Porsche": {"emoji": "🏁", "hp": "640 HP", "speed": "2.6 sec", "price": "$200,000+",
                "fact": "911 design unchanged for 60 years!",
                "img": "https://images.unsplash.com/photo-1503376780353-7e6692767b70?w=400"},
    "Mustang": {"emoji": "🐎", "hp": "760 HP", "speed": "3.5 sec", "price": "$60,000+",
                "fact": "Only car with its own airport!",
                "img": "https://images.unsplash.com/photo-1580273916550-e323be2ae537?w=400"},
    "BMW": {"emoji": "🎯", "hp": "617 HP", "speed": "3.1 sec", "price": "$150,000+",
            "fact": "Logo represents spinning propeller!",
            "img": "https://images.unsplash.com/photo-1617814076367-b759c7d7e738?w=400"}
}

# ========== CAR GALLERY PAGE ==========
if page == "🚘 Car Gallery":
    st.header("🎯 Browse Our Collection")
    
    # Display cars in 3 columns
    car_names = list(cars.keys())
    for i in range(0, len(car_names), 3):
        cols = st.columns(3)
        for j in range(3):
            if i + j < len(car_names):
                name = car_names[i + j]
                car = cars[name]
                with cols[j]:
                    st.subheader(f"{car['emoji']} {name}")
                    st.image(car['img'], use_container_width=True)
                    if st.button(f"View Details →", key=name):
                        st.session_state.selected = name
                        st.rerun()
    
    # Show selected car details
    if 'selected' in st.session_state:
        car = cars[st.session_state.selected]
        st.markdown("---")
        st.header(f"✨ {st.session_state.selected} Details")
        st.info(f"💡 {car['fact']}")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Horsepower", car['hp'])
        col2.metric("0-60 mph", car['speed'])
        col3.metric("Price", car['price'])

# ========== FEEDBACK FORM PAGE ==========
else:
    st.header("📝 We'd Love Your Feedback!")
    
    # Feedback form
    with st.form("feedback"):
        name = st.text_input("Name*")
        email = st.text_input("Email*")
        car = st.selectbox("Favorite car?", list(cars.keys()))
        rating = st.slider("Rating (1-5)", 1, 5, 3)
        feedback = st.text_area("Your feedback*")
        
        if st.form_submit_button("Submit", use_container_width=True):
            if name and email and feedback:
                st.success(f"Thanks {name}! You rated {car} {rating}/5 ⭐")
                st.balloons()
            else:
                st.error("Please fill all required fields (*)")
    
    # Quick stats
    st.markdown("---")
    st.subheader("📊 Community Stats")
    a, b, c = st.columns(3)
    a.metric("Total Feedback", "147", "+12")
    b.metric("Avg Rating", "4.7/5", "⭐")
    c.metric("Most Popular", "Ferrari", "🏎️")