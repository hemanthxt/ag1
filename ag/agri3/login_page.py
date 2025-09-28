import streamlit as st
import base64
from pathlib import Path

def get_base64_image(image_path):
    """Convert image to base64 string for CSS background"""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except FileNotFoundError:
        return None

def show_login_page():
    """Display the login page with agricultural background"""
    
    # Get the background image
    bg_image = get_base64_image("agricultural_background.jpg")
    
    if bg_image:
        # CSS for background image - Modern Dark Theme
        page_bg_img = f"""
        <style>
        .stApp {{
            background-image: linear-gradient(135deg, rgba(17, 24, 39, 0.8), rgba(55, 65, 81, 0.9)), url("data:image/jpg;base64,{bg_image}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        
        .login-container {{
            background: linear-gradient(135deg, rgba(31, 41, 55, 0.95), rgba(17, 24, 39, 0.98));
            padding: 3rem;
            border-radius: 20px;
            box-shadow: 0 25px 50px rgba(0, 0, 0, 0.5), 0 0 0 1px rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(20px);
            border: 1px solid rgba(255, 255, 255, 0.1);
            max-width: 450px;
            margin: 0 auto;
            margin-top: 8vh;
            position: relative;
            overflow: hidden;
        }}
        
        .login-container::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #10B981, #3B82F6, #8B5CF6, #EF4444);
            background-size: 300% 100%;
            animation: gradient 3s ease infinite;
        }}
        
        @keyframes gradient {{
            0%, 100% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
        }}
        
        .login-title {{
            color: #F9FAFB;
            text-align: center;
            font-size: 2.8rem;
            font-weight: 800;
            margin-bottom: 1rem;
            text-shadow: 0 0 20px rgba(16, 185, 129, 0.3);
            background: linear-gradient(135deg, #10B981, #3B82F6);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }}
        
        .login-subtitle {{
            color: #D1D5DB;
            text-align: center;
            font-size: 1.3rem;
            margin-bottom: 2.5rem;
            font-weight: 300;
            letter-spacing: 0.5px;
        }}
        
        .stButton > button {{
            background: linear-gradient(135deg, #10B981, #059669);
            color: white;
            border: none;
            border-radius: 15px;
            padding: 1rem 2rem;
            font-size: 1.2rem;
            font-weight: 600;
            width: 100%;
            transition: all 0.4s ease;
            box-shadow: 0 8px 25px rgba(16, 185, 129, 0.3);
            text-transform: uppercase;
            letter-spacing: 1px;
            position: relative;
            overflow: hidden;
        }}
        
        .stButton > button::before {{
            content: '';
            position: absolute;
            top: 0;
            left: -100%;
            width: 100%;
            height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
            transition: left 0.5s;
        }}
        
        .stButton > button:hover {{
            background: linear-gradient(135deg, #059669, #047857);
            transform: translateY(-3px);
            box-shadow: 0 12px 35px rgba(16, 185, 129, 0.4);
        }}
        
        .stButton > button:hover::before {{
            left: 100%;
        }}
        
        .stTextInput > div > div > input {{
            background: rgba(17, 24, 39, 0.8);
            border-radius: 12px;
            border: 2px solid rgba(75, 85, 99, 0.5);
            padding: 1rem;
            font-size: 1.1rem;
            color: #F9FAFB;
            transition: all 0.3s ease;
        }}
        
        .stTextInput > div > div > input:focus {{
            border-color: #10B981;
            box-shadow: 0 0 20px rgba(16, 185, 129, 0.3);
            background: rgba(17, 24, 39, 0.9);
        }}
        
        .stTextInput > div > div > input::placeholder {{
            color: #9CA3AF;
        }}
        
        .welcome-message {{
            background: linear-gradient(135deg, rgba(16, 185, 129, 0.1), rgba(59, 130, 246, 0.1));
            padding: 1.5rem;
            border-radius: 15px;
            border: 1px solid rgba(16, 185, 129, 0.2);
            margin-bottom: 2rem;
            color: #D1D5DB;
            text-align: center;
            backdrop-filter: blur(10px);
        }}
        
        .feature-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1rem;
            margin-top: 1.5rem;
        }}
        
        .feature-item {{
            background: rgba(17, 24, 39, 0.6);
            padding: 1rem;
            border-radius: 10px;
            text-align: center;
            border: 1px solid rgba(75, 85, 99, 0.3);
            transition: transform 0.3s ease;
        }}
        
        .feature-item:hover {{
            transform: translateY(-5px);
            border-color: rgba(16, 185, 129, 0.5);
        }}
        </style>
        """
        st.markdown(page_bg_img, unsafe_allow_html=True)
    
    # Center the login form
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="login-container">
            <div class="login-title">🌾 Agricultural Assistant</div>
            <div class="login-subtitle">Advanced Farming Intelligence Platform</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Welcome message
        st.markdown("""
        <div class="welcome-message">
            <h3 style="color: #10B981; margin-bottom: 1rem;">🚀 Next-Generation Farm Management</h3>
            <p style="font-size: 1.1rem; line-height: 1.6;">Experience cutting-edge agricultural technology with AI-powered insights, real-time data analytics, and predictive intelligence for optimal farming decisions.</p>
            <div class="feature-grid">
                <div class="feature-item">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">🌤️</div>
                    <div style="font-size: 0.9rem; color: #10B981; font-weight: 600;">Smart Weather</div>
                </div>
                <div class="feature-item">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">🌱</div>
                    <div style="font-size: 0.9rem; color: #3B82F6; font-weight: 600;">AI Crops</div>
                </div>
                <div class="feature-item">
                    <div style="font-size: 2rem; margin-bottom: 0.5rem;">📈</div>
                    <div style="font-size: 0.9rem; color: #8B5CF6; font-weight: 600;">Price Intel</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown('<h3 style="color: #D1D5DB; text-align: center; margin-bottom: 1.5rem; font-weight: 600; letter-spacing: 1px;">🔐 SECURE ACCESS PORTAL</h3>', unsafe_allow_html=True)
        
        # Login form
        with st.form("login_form"):
            username = st.text_input("👤 Username", placeholder="Enter your username")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
            
            col_a, col_b, col_c = st.columns([1, 2, 1])
            with col_b:
                login_button = st.form_submit_button("🌾 Enter Farm Dashboard")
            
            if login_button:
                # Simple authentication (you can enhance this with real authentication)
                if username and password:
                    if username.lower() in ["farmer", "admin", "user"] and len(password) >= 4:
                        st.session_state.authenticated = True
                        st.session_state.username = username
                        st.success("🎉 Login successful! Welcome to your Agricultural Dashboard!")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("❌ Invalid credentials. Please try again.")
                        st.info("💡 Hint: Use username 'farmer' or 'user' with any password (4+ characters)")
                else:
                    st.warning("⚠️ Please enter both username and password")
        
        # Additional info
        st.markdown("""
        <div style="text-align: center; margin-top: 2rem; padding: 1.5rem; background: linear-gradient(135deg, rgba(17, 24, 39, 0.7), rgba(31, 41, 55, 0.8)); border-radius: 15px; border: 1px solid rgba(75, 85, 99, 0.3);">
            <div style="color: #10B981; font-size: 1.1rem; font-weight: 600; margin-bottom: 1rem;">
                ⚡ POWERED BY ADVANCED TECHNOLOGY
            </div>
            <div style="display: flex; justify-content: space-around; margin-bottom: 1.5rem;">
                <div style="color: #D1D5DB; font-size: 0.9rem;">
                    <div style="color: #10B981; font-weight: 600;">🌤️ REAL-TIME</div>
                    <div>Weather Analytics</div>
                </div>
                <div style="color: #D1D5DB; font-size: 0.9rem;">
                    <div style="color: #3B82F6; font-weight: 600;">🤖 AI-DRIVEN</div>
                    <div>Crop Intelligence</div>
                </div>
                <div style="color: #D1D5DB; font-size: 0.9rem;">
                    <div style="color: #8B5CF6; font-weight: 600;">📊 PREDICTIVE</div>
                    <div>Market Analysis</div>
                </div>
            </div>
            <div style="color: #9CA3AF; font-size: 0.85rem; padding: 1rem; background: rgba(17, 24, 39, 0.5); border-radius: 10px; border-left: 3px solid #10B981;">
                <div style="color: #10B981; font-weight: 600; margin-bottom: 0.5rem;">🔑 DEMO ACCESS</div>
                <div>Username: <span style="color: #D1D5DB; font-weight: 600;">'farmer'</span> | Password: <span style="color: #D1D5DB; font-weight: 600;">Any 4+ characters</span></div>
            </div>
        </div>
        """, unsafe_allow_html=True)

def check_authentication():
    """Check if user is authenticated"""
    return st.session_state.get('authenticated', False)

def logout():
    """Logout function"""
    st.session_state.authenticated = False
    if 'username' in st.session_state:
        del st.session_state.username
    st.rerun()