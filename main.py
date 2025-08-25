# Main application entry point
import streamlit as st
from core.app import initialize_app
from modules.linux.commands import linux_commands_menu, linux_network_tools
from modules.linux.advanced_commands import advanced_linux_commands_menu
from modules.python.communication import communication_menu
from modules.python.file_tools import file_tools_menu
from modules.python.web_tools import web_tools_menu
from modules.python.advanced_tools import advanced_python_tools_menu
from modules.machine_learning.calculators import machine_learning_menu
from modules.projects.utility_tools import utility_projects_menu
from modules.projects.hand_gesture_tools import hand_gesture_projects_menu
from modules.devops.docker_tools import docker_tools_menu
from modules.devops.aws_tools import aws_tools_menu
from modules.javascript.demos import javascript_demos_menu
# import user

def main():
    """Main application function"""
    # Initialize the app
    initialize_app()

    # Apply global styles (new theme)
    st.markdown("""
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
    <style>
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }
    .stButton button {
        background: linear-gradient(135deg, #00c6ff, #0072ff);
        color: white;
        border-radius: 10px;
        font-weight: 600;
        padding: 8px 16px;
        border: none;
        transition: all 0.3s ease;
    }
    .stButton button:hover {
        background: linear-gradient(135deg, #0094d4, #005ac0);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 114, 255, 0.4);
    }
    </style>
    """, unsafe_allow_html=True)
        # Fix tooltip background (make it readable instead of black)
    st.markdown("""
    <style>
    [data-baseweb="tooltip"],
    [role="tooltip"],
    div[data-testid="stTooltipContent"] {
        background: #ffffff !important;
        color: #111 !important;
        border: 1px solid rgba(0,0,0,.12) !important;
        border-radius: 8px !important;
        padding: 6px 10px !important;
        box-shadow: 0 4px 12px rgba(0,0,0,.15) !important;
        font-size: 0.85rem !important;
    }
    [data-baseweb="tooltip"] * {
        color: #111 !important;
        fill: #111 !important;
    }
    </style>
    """, unsafe_allow_html=True)



    # Get query parameters to handle navigation
    query_params = st.query_params
    category = query_params.get("category", ["dashboard"])[0]

    if st.session_state.get("category"):
        category = st.session_state.get("category")

    # JavaScript for handling button clicks
    st.markdown("""
    <script>
    document.addEventListener('DOMContentLoaded', function() {
        const navButtons = document.querySelectorAll('.nav-button');
        navButtons.forEach(button => {
            button.addEventListener('click', function() {
                const category = this.getAttribute('data-category');
                if (category) {
                    window.location.search = `?category=${category}`;
                }
            });
        });
    });
    </script>
    """, unsafe_allow_html=True)

    if category == "linux":
        show_linux_tools()
    elif category == "python":
        show_python_utilities()
    elif category == "ml":
        show_machine_learning()
    elif category == "devops":
        show_devops_tools()
    elif category == "projects":
        show_projects()
    elif category == "javascript":
        show_javascript_demos()
    elif category == "user":
        user.user_page()
    else:
        show_dashboard()

def show_dashboard():
    """Show the main dashboard"""
    st.markdown("""
    <div style="text-align: center; padding: 20px; background: linear-gradient(135deg, #00c6ff, #0072ff); 
                border-radius: 15px; margin-bottom: 30px; box-shadow: 0 4px 15px rgba(0, 114, 255, 0.3); color: white;">
        <h2 style="font-size: 1.8rem; margin-bottom: 20px;">Menu Based Project</h2>
        <p style="font-size: 1.3rem; margin-bottom: 5px;">Made by <b>Kuldeep</b></p>
        <p style="font-size: 1.1rem; margin-bottom: 20px;">Summer Internship Project</p>
        <p style="font-size: 1.1rem; margin-bottom: 25px;">Under Guidance of <b>Mr. Vimal Daga</b></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="display: flex; justify-content: center; gap: 20px; margin-top: 15px; margin-bottom: 30px;">
        <a href="https://www.linkedin.com/in/kuldeep-sen-364b35290/" target="_blank" style="text-decoration: none;">
            <div style="background: linear-gradient(135deg, #00c6ff, #0072ff); color: white; padding: 8px 15px; 
                        border-radius: 8px; display: flex; align-items: center; 
                        box-shadow: 0 2px 5px rgba(0,0,0,0.1); transition: transform 0.3s, box-shadow 0.3s;">
                📱 LinkedIn
            </div>
        </a>
        <a href="https://github.com/kuldeep1222?tab=repositories" target="_blank" style="text-decoration: none;">
            <div style="background: linear-gradient(135deg, #00c6ff, #0072ff); color: white; padding: 8px 15px; 
                        border-radius: 8px; display: flex; align-items: center; 
                        box-shadow: 0 2px 5px rgba(0,0,0,0.1); transition: transform 0.3s, box-shadow 0.3s;">
                💻 GitHub
            </div>
        </a>
        <a href="https://kuldeepsen22.netlify.app/" target="_blank" style="text-decoration: none;">
            <div style="background: linear-gradient(135deg, #00c6ff, #0072ff); color: white; padding: 8px 15px; 
                        border-radius: 8px; display: flex; align-items: center; 
                        box-shadow: 0 2px 5px rgba(0,0,0,0.1); transition: transform 0.3s, box-shadow 0.3s;">
                🌐 Portfolio
            </div>
        </a>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="background-color: white; padding: 25px; border-radius: 10px; 
                margin-bottom: 30px; box-shadow: 0 4px 24px rgba(0, 114, 255, 0.2);">
        <h3 style="color: #0072ff; margin-bottom: 15px; text-align: center; font-weight: 600;">Project Overview</h3>
        <p style="color: #000; font-size: 1.1rem; line-height: 1.6; text-align: center;">
            This project is a comprehensive menu-based application providing tools for Linux, Python, Machine Learning, DevOps, and JavaScript.
            Built with Streamlit, it offers a clean, modular design for easy navigation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <style>
    .feature-card {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        width: 280px;
        box-shadow: 0 4px 24px rgba(0, 114, 255, 0.2);
        transition: all 0.3s ease;
        cursor: pointer;
    }
    .feature-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 8px 30px rgba(0, 114, 255, 0.3);
        background-color: #f0f9ff;
    }
    .feature-icon {
        font-size: 2.2rem;
        color: #0072ff;
        margin-bottom: 15px;
        text-align: center;
    }
    .feature-title {
        color: #0072ff;
        margin-bottom: 10px;
        text-align: center;
        font-weight: 600;
    }
    .feature-desc {
        color: #000;
        font-size: 1rem;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h3 style="color: #0072ff; margin-bottom: 20px; text-align: center; font-weight: 600;">Key Features</h3>
    <div style="display: flex; flex-wrap: wrap; justify-content: center; gap: 20px; margin-bottom: 30px;">
        <div class="feature-card">
            <div class="feature-icon">🐧</div>
            <h4 class="feature-title">Linux Tools</h4>
            <p class="feature-desc">Access common Linux commands and utilities with ease.</p>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🐍</div>
            <h4 class="feature-title">Python Tools</h4>
            <p class="feature-desc">Handy Python utilities, code generators, and debuggers.</p>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🤖</div>
            <h4 class="feature-title">ML Tools</h4>
            <p class="feature-desc">Model builders, data visualizations, and ML utilities.</p>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🐳</div>
            <h4 class="feature-title">DevOps Tools</h4>
            <p class="feature-desc">Docker, CI/CD, and cloud automation tools.</p>
        </div>
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <h4 class="feature-title">Projects</h4>
            <p class="feature-desc">Sample projects and starter templates.</p>
        </div>
        <div class="feature-card">
            <div class="feature-icon">🟨</div>
            <h4 class="feature-title">JavaScript Tools</h4>
            <p class="feature-desc">Frontend utilities and demos for web developers.</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

def show_linux_tools():
    st.title("🔧 Linux Tools")
    linux_commands_menu()

def show_python_utilities():
    st.title("🐍 Python Utilities")
    t1, t2, t3, t4 = st.tabs(["Communication", "File Processing", "Web Tools", "Advanced Tools"])
    with t1: communication_menu()
    with t2: file_tools_menu()
    with t3: web_tools_menu()
    with t4: advanced_python_tools_menu()

def show_machine_learning():
    st.title("🤖 Machine Learning Tools")
    machine_learning_menu()

def show_devops_tools():
    st.title("🐳 DevOps Tools")
    t1, t2 = st.tabs(["🐳 Docker Tools", "☁️ AWS Tools"])
    with t1: docker_tools_menu()
    with t2: aws_tools_menu()

def show_projects():
    st.title("🚀 Projects")
    t1, t2 = st.tabs(["🛠️ Utility Projects", "✋ Hand Gesture Projects"])
    with t1: utility_projects_menu()
    with t2: hand_gesture_projects_menu()

def show_javascript_demos():
    st.title("🟨 JavaScript Demos")
    javascript_demos_menu()

if __name__ == "__main__":
    main()
