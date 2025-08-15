# How to Create and Set Up API Keys for OAuth2 Flask Project

This guide explains how to obtain and set up all required API keys and secrets for your Flask OAuth2 project with Google and Facebook login.

---

## 1. FLASK_SECRET_KEY
- **Purpose:** Secures session cookies in Flask.
- **How to create:**
  - Run this in Python:
    ```python
    import secrets
    print(secrets.token_hex(32))
    ```
  - Copy the output and set it as your `FLASK_SECRET_KEY` environment variable.

---

## 2. Google OAuth2 Credentials
- **Purpose:** Allow users to log in with Google.
- **How to create:**
  1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
  2. Create or select a project.
  3. Go to **APIs & Services > Credentials**.
  4. Click **Create Credentials > OAuth client ID**.
  5. Choose **Web application**.
  6. Set an appropriate name.
  7. Under **Authorized redirect URIs**, add:
     - `http://localhost:5000/authorize/google`
  8. Click **Create**.
  9. Copy the **Client ID** and **Client Secret**.
  10. Set them as environment variables:
      - `GOOGLE_CLIENT_ID`
      - `GOOGLE_CLIENT_SECRET`

---

## 3. Facebook OAuth2 Credentials
- **Purpose:** Allow users to log in with Facebook.
- **How to create:**
  1. Go to the [Meta for Developers](https://developers.facebook.com/).
  2. Click **My Apps > Create App**.
  3. Choose **Consumer** and click **Next**.
  4. Fill in the required details and create the app.
  5. In the app dashboard, go to **Facebook Login > Settings**.
  6. Set **Valid OAuth Redirect URIs** to:
     - `http://localhost:5000/authorize/facebook`
  7. Go to **Settings > Basic** to find your **App ID** and **App Secret**.
  8. Set them as environment variables:
      - `FACEBOOK_CLIENT_ID` (use App ID)
      - `FACEBOOK_CLIENT_SECRET` (use App Secret)

---

## 4. Setting Environment Variables (Windows Example)
You can set environment variables in PowerShell before running your app:
```powershell
$env:FLASK_SECRET_KEY="your_secret_key_here"
$env:GOOGLE_CLIENT_ID="your_google_client_id_here"
$env:GOOGLE_CLIENT_SECRET="your_google_client_secret_here"
$env:FACEBOOK_CLIENT_ID="your_facebook_client_id_here"
$env:FACEBOOK_CLIENT_SECRET="your_facebook_client_secret_here"
python app.py
```

Or, create a `.env` file and use `python-dotenv` to load them automatically.

---

## 5. Summary Table
| Variable                | Description                |
|-------------------------|----------------------------|
| FLASK_SECRET_KEY        | Flask session secret key   |
| GOOGLE_CLIENT_ID        | Google OAuth2 client ID    |
| GOOGLE_CLIENT_SECRET    | Google OAuth2 client secret|
| FACEBOOK_CLIENT_ID      | Facebook App ID            |
| FACEBOOK_CLIENT_SECRET  | Facebook App Secret        |

---

**Tip:** Never share your secret keys or commit them to version control.
