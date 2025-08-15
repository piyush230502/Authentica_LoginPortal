# Authentica: Stunning OAuth2 Login Portal

![Authentica Banner](https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1200&q=80)

Welcome to **Authentica** – a beautifully designed, modern Flask web app that lets users log in securely with Google or Facebook using OAuth2. Enjoy a seamless, visually stunning authentication experience out of the box!

---

## ✨ Features
- Gorgeous, responsive UI/UX with gradients and modern fonts
- Secure OAuth2 login with Google and Facebook
- Session management with Flask
- Easy setup and configuration
- Clean, maintainable codebase

---

## 🚀 Quick Start

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Project_3
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up API keys**
   - Follow the step-by-step guide in [`API_KEYS_SETUP.md`](API_KEYS_SETUP.md) to create and configure your Google and Facebook OAuth credentials, and your Flask secret key.

4. **Run the app**
   ```powershell
   $env:FLASK_SECRET_KEY="your_secret_key_here"
   $env:GOOGLE_CLIENT_ID="your_google_client_id_here"
   $env:GOOGLE_CLIENT_SECRET="your_google_client_secret_here"
   $env:FACEBOOK_CLIENT_ID="your_facebook_client_id_here"
   $env:FACEBOOK_CLIENT_SECRET="your_facebook_client_secret_here"
   python app.py
   ```
   Or use a `.env` file with `python-dotenv`.

5. **Open in your browser**
   - Visit [http://localhost:5000](http://localhost:5000)

---

## 🖼️ Screenshots

| Login Page | Home Page (Logged In) |
|------------|----------------------|
| ![Login](https://i.imgur.com/8Km9tLL.png) | ![Home](https://i.imgur.com/2yaf2wb.png) |

---

## 🛠️ Project Structure
```
Project_3/
│   app.py
│   requirements.txt
│   API_KEYS_SETUP.md
│   README.md
└───templates/
    │   home.html
    │   login.html
```

---

## 📚 Resources
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Authlib OAuth Client](https://docs.authlib.org/en/latest/client/flask.html)
- [Google Cloud Console](https://console.cloud.google.com/)
- [Meta for Developers (Facebook)](https://developers.facebook.com/)

---

## 💡 License
This project is open source and free to use for learning and personal projects.

---

> Designed with ❤️ by the Authentica Team
