import streamlit as st
import requests

# ==========================================
# 1. PAGE CONFIGURATION & STYLING
# ==========================================
st.set_page_config(
    page_title="Jamzee AI Assistant",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a modern, clean look
st.markdown("""
<style>
    /* Hide the default Streamlit top-right menu and footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* 
       We removed "header {visibility: hidden;}" from here 
       so the sidebar toggle button remains visible! 
    */
    
    /* Style the chat input box */
    .stChatInputContainer {
        padding-bottom: 20px;
    }
    
    /* Make the subheaders look like glowing tags */
    .css-10trblm {
        color: #4CAF50;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. SIDEBAR - CAPABILITIES & CONTROLS
# ==========================================
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/8649/8649603.png", width=100) # Cool AI Avatar
    st.title("Jamzee AI")
    st.caption("Powered by OpenRouter & n8n")
    
    st.divider()
    
    st.subheader("🛠️ Active Integrations")
    # Using expanders to make the sidebar neat
    with st.expander("✉️ Gmail Actions", expanded=True):
        st.markdown("- Read recent emails\n- Summarize threads\n- Draft & send replies")
        
    with st.expander("📅 Google Calendar"):
        st.markdown("- Check schedule\n- Create new events\n- Find free time")
        
    with st.expander("💰 Finance & Web"):
        st.markdown("- **Sheets:** Log & read expenses\n- **SerpAPI:** Live web search\n- **Calculator:** Math logic")
        
    st.divider()
    
    # Add a clear chat button
    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ==========================================
# 3. MAIN CHAT INTERFACE
# ==========================================
st.title("✨ Welcome back, Jamzee")
st.markdown("Your personal executive assistant is online. What are we tackling today?")

# Initialize chat history with a greeting
if "messages" not in st.session_state or len(st.session_state.messages) == 0:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I'm ready. Should I check your calendar, read your emails, or log an expense?"}
    ]

# Display chat messages from history
for message in st.session_state.messages:
    # Assign custom avatars
    avatar = "🧑‍💻" if message["role"] == "user" else "🤖"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# ==========================================
# 4. USER INPUT & N8N WEBHOOK LOGIC
# ==========================================
# Chat input at the bottom
if prompt := st.chat_input("E.g., What meetings do I have tomorrow? or Log $15 for lunch..."):
    
    # 1. Display user message in chat message container
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)
    # 2. Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # 3. Display assistant response with a loading spinner
    with st.chat_message("assistant", avatar="🤖"):
        # The spinner shows the user that the AI is working in the background
        with st.spinner("Consulting my tools... 💭"):
            try:
                # IMPORTANT: Replace with your actual n8n webhook URL.
                # Note: When deploying, you usually use the Production webhook (without '-test')
                WEBHOOK_URL = "http://localhost:5678/webhook-test/b1fd22e6-ca14-40a2-a801-12d965a4a835"
                
                response = requests.post(WEBHOOK_URL, json={"message": prompt})
                response.raise_for_status() # Raise an error for bad status codes (404, 500)
                
                # Parse the JSON safely
                response_data = response.json()
                
                # Check how n8n returned the data (handles both list and dict returns)
                if isinstance(response_data, list) and len(response_data) > 0 and "output" in response_data[0]:
                    ai_response = response_data[0]["output"]
                elif isinstance(response_data, dict) and "output" in response_data:
                    ai_response = response_data["output"]
                else:
                    ai_response = str(response_data) # Fallback if structure changes

                # Display and save response
                st.markdown(ai_response)
                st.session_state.messages.append({"role": "assistant", "content": ai_response})

            except requests.exceptions.ConnectionError:
                error_msg = "⚠️ **Connection Error:** Could not reach the n8n webhook. Please make sure your n8n workflow is running and Listening for test events."
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})
                
            except Exception as e:
                error_msg = f"⚠️ **An error occurred:** `{str(e)}`"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})