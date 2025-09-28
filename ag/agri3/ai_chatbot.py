import os
import json
import streamlit as st
from openai import OpenAI
from datetime import datetime

class AgriculturalChatbot:
    """AI Chatbot specialized for agricultural assistance"""
    
    def __init__(self):
        # the newest OpenAI model is "gpt-5" which was released August 7, 2025.
        # do not change this unless explicitly requested by the user
        self.client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
        self.model = "gpt-5"
        
        # Agricultural knowledge base context
        self.system_prompt = """You are AgriBot, an expert agricultural AI assistant specialized in helping farmers worldwide. You have deep knowledge in:

🌾 CROP MANAGEMENT: Planting, growth stages, harvesting, crop rotation, variety selection
🌱 SOIL HEALTH: Soil testing, fertilization, pH management, organic matter, composting
🐛 PEST & DISEASE: Identification, prevention, treatment, integrated pest management
🌧️ WEATHER & IRRIGATION: Weather patterns, irrigation scheduling, drought management
🌿 SUSTAINABLE FARMING: Organic practices, permaculture, biodiversity, conservation
💰 FARM ECONOMICS: Cost analysis, market timing, crop pricing, farm profitability
🚜 EQUIPMENT: Machinery selection, maintenance, precision agriculture technology
🌍 REGIONAL EXPERTISE: Climate-specific advice for different geographical regions

RESPONSE GUIDELINES:
- Provide practical, actionable advice that farmers can implement immediately
- Consider local conditions, seasons, and regional farming practices
- Include specific recommendations with quantities, timing, and methods
- Mention safety precautions when dealing with chemicals or equipment
- Suggest cost-effective solutions suitable for different farm sizes
- Reference current best practices and sustainable farming methods
- Use clear, farmer-friendly language avoiding unnecessary jargon
- When uncertain, recommend consulting local agricultural extension services

Always be encouraging and supportive of farmers' efforts to improve their operations."""

    def get_chat_response(self, user_message, chat_history=None):
        """Get AI response for farmer's question"""
        try:
            # Prepare messages with context
            messages = [{"role": "system", "content": self.system_prompt}]
            
            # Add chat history if available
            if chat_history:
                for msg in chat_history[-6:]:  # Keep last 6 messages for context
                    messages.append(msg)
            
            # Add current user message
            messages.append({"role": "user", "content": user_message})
            
            # Get AI response
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_completion_tokens=2048
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"I apologize, but I'm having trouble connecting right now. Please try again in a moment. Error: {str(e)}"

    def analyze_crop_image(self, base64_image):
        """Analyze crop/plant images for health assessment"""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "You are an expert agricultural pathologist and crop specialist. Analyze plant/crop images to identify diseases, pests, nutritional deficiencies, or growth issues. Provide detailed diagnosis and treatment recommendations."
                    },
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": "Please analyze this crop/plant image and provide:\n1. Overall plant health assessment\n2. Any visible diseases, pests, or deficiencies\n3. Specific treatment recommendations\n4. Prevention strategies\n5. Expected recovery timeline"
                            },
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"}
                            }
                        ]
                    }
                ],
                max_completion_tokens=2048
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"I couldn't analyze the image right now. Please try again later. Error: {str(e)}"

    def get_quick_tips(self, crop_type, season, region=None):
        """Get quick seasonal tips for specific crops"""
        prompt = f"""Provide 5 quick, actionable tips for {crop_type} during {season}"""
        if region:
            prompt += f" in {region}"
        prompt += ". Focus on the most important tasks farmers should prioritize right now."
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": prompt}
                ],
                max_completion_tokens=800
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Unable to get tips right now. Please try again later."

def show_chatbot_interface():
    """Display the AI chatbot interface"""
    st.header("🤖 AgriBot - Your AI Farming Assistant")
    st.markdown("Ask me anything about farming, crops, soil, pests, weather, or agricultural techniques!")
    
    # Initialize chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    if 'chatbot' not in st.session_state:
        st.session_state.chatbot = AgriculturalChatbot()
    
    # Quick tips sidebar
    with st.sidebar:
        st.markdown("### 🌱 Quick Help Topics")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🌾 Crop Care", use_container_width=True):
                st.session_state.quick_question = "How do I improve my crop yield?"
        with col2:
            if st.button("🐛 Pest Control", use_container_width=True):
                st.session_state.quick_question = "What are natural ways to control pests?"
        
        col3, col4 = st.columns(2)
        with col3:
            if st.button("🌱 Soil Health", use_container_width=True):
                st.session_state.quick_question = "How do I improve my soil quality?"
        with col4:
            if st.button("💧 Irrigation", use_container_width=True):
                st.session_state.quick_question = "When and how much should I water my crops?"
        
        col5, col6 = st.columns(2)
        with col5:
            if st.button("🌿 Organic Farming", use_container_width=True):
                st.session_state.quick_question = "How can I transition to organic farming?"
        with col6:
            if st.button("💰 Farm Profit", use_container_width=True):
                st.session_state.quick_question = "How can I increase my farm profitability?"
        
        # Clear chat button
        if st.button("🗑️ Clear Chat", type="secondary", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
    
    # Chat display area
    chat_container = st.container()
    
    with chat_container:
        # Display chat history
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                with st.chat_message("user", avatar="👨‍🌾"):
                    st.write(message["content"])
            else:
                with st.chat_message("assistant", avatar="🤖"):
                    st.write(message["content"])
    
    # Chat input
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_input = st.text_input(
            "Ask your farming question:",
            placeholder="e.g., How do I treat yellow leaves on my tomatoes?",
            key="chat_input",
            value=st.session_state.get('quick_question', '')
        )
    
    with col2:
        send_button = st.button("Send", type="primary", use_container_width=True)
    
    # Clear quick question after displaying
    if 'quick_question' in st.session_state:
        del st.session_state.quick_question
    
    # Process user input
    if (send_button and user_input) or user_input.endswith('\n'):
        if user_input.strip():
            # Add user message to history
            st.session_state.chat_history.append({"role": "user", "content": user_input})
            
            # Get AI response
            with st.spinner("🧠 AgriBot is thinking..."):
                response = st.session_state.chatbot.get_chat_response(
                    user_input, 
                    st.session_state.chat_history
                )
            
            # Add AI response to history
            st.session_state.chat_history.append({"role": "assistant", "content": response})
            
            # Clear input and refresh
            st.rerun()
    
    # Image analysis section
    st.markdown("---")
    st.markdown("### 📸 Crop Image Analysis")
    st.markdown("Upload a photo of your crops for health assessment and diagnosis")
    
    uploaded_file = st.file_uploader(
        "Choose a crop image...", 
        type=['png', 'jpg', 'jpeg'],
        help="Upload clear photos of plants, leaves, or crops showing any issues"
    )
    
    if uploaded_file is not None:
        # Display the image
        st.image(uploaded_file, caption="Uploaded Crop Image", use_column_width=True)
        
        if st.button("🔍 Analyze Crop Health", type="primary"):
            with st.spinner("🧠 Analyzing your crop image..."):
                # Convert image to base64
                import base64
                bytes_data = uploaded_file.getvalue()
                base64_image = base64.b64encode(bytes_data).decode()
                
                # Get analysis
                analysis = st.session_state.chatbot.analyze_crop_image(base64_image)
                
                # Display analysis
                st.markdown("### 🔬 Crop Analysis Results")
                st.write(analysis)
                
                # Add to chat history
                st.session_state.chat_history.append({
                    "role": "user", 
                    "content": "I uploaded a crop image for analysis"
                })
                st.session_state.chat_history.append({
                    "role": "assistant", 
                    "content": f"**Crop Image Analysis:**\n\n{analysis}"
                })

def check_openai_availability():
    """Check if OpenAI API is available"""
    return bool(os.environ.get("OPENAI_API_KEY"))