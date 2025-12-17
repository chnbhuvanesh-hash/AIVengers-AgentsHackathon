def load_theme():
    return """
    <style>
    /* Global background */
    body, .stApp {
        background-color: #fdecec;
        font-family: "Segoe UI", sans-serif;
    }
 
    /* Header text */
    h1, h2, h3 {
        color: #2b2b2b;
    }
 
    /* Buttons */
    .stButton > button {
        background-color: #b71c1c;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 8px 16px;
    }
 
    .stButton > button:hover {
        background-color: #8e0000;
        color: white;
    }
 
    /* Inputs */
    input, textarea, select {
        border-radius: 6px !important;
    }
    </style>
    """