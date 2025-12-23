# Cipher Encryption/Decryption Web App

This is a Flask-based web application that provides various cipher encryption and decryption tools, including Caesar, Vigenere, Playfair, and Hill ciphers.

## Features

- Caesar Cipher: Encrypt and decrypt text with a shift key.
- Vigenere Cipher: Encrypt and decrypt text with a keyword.
- Playfair Cipher: Encrypt text using a key matrix.
- Hill Cipher: Encrypt text using a 2x2 matrix key.

## Local Development

1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the app:
   ```
   python app.py
   ```

3. Open your browser to `http://localhost:5000`

## Deployment on Render

This app is configured for free deployment on Render.

### Steps:

1. **Push to GitHub:**
   - Create a new repository on GitHub (e.g., `cipher-app`).
   - Initialize git in your project folder:
     ```
     git init
     git add .
     git commit -m "Initial commit"
     git branch -M main
     git remote add origin https://github.com/kirosa3d/cipher-app.git
     git push -u origin main
     ```

2. **Deploy on Render:**
   - Go to [Render](https://render.com) and sign up/login.
   - Click "New" > "Web Service".
   - Connect your GitHub account and select the repository you just created.
   - Configure the service:
     - **Name:** cipher-app (or your choice)
     - **Environment:** Python
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn app:app`
   - Click "Create Web Service".

3. **Access your app:**
   - Once deployed, Render will provide a URL (e.g., `https://cipher-app.onrender.com`).
   - Your app is now live!

## Requirements

- Python 3.7+
- Flask
- Gunicorn (for production)

## License

This project is open source. Feel free to use and modify.
