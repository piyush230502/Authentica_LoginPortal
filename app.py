from flask import Flask, redirect, url_for, session, request, render_template
from authlib.integrations.flask_client import OAuth
import os
import logging

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "your_secret_key")
app.config['SESSION_COOKIE_NAME'] = 'oauth_session'

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(name)s %(threadName)s : %(message)s',
    handlers=[
        logging.FileHandler("authentica.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# OAuth config
oauth = OAuth(app)

# Google OAuth config
app.config['GOOGLE_CLIENT_ID'] = os.environ.get("GOOGLE_CLIENT_ID", "your_google_client_id")
app.config['GOOGLE_CLIENT_SECRET'] = os.environ.get("GOOGLE_CLIENT_SECRET", "your_google_client_secret")
app.config['GOOGLE_DISCOVERY_URL'] = (
    "https://accounts.google.com/.well-known/openid-configuration"
)
google = oauth.register(
    name='google',
    client_id=app.config['GOOGLE_CLIENT_ID'],
    client_secret=app.config['GOOGLE_CLIENT_SECRET'],
    server_metadata_url=app.config['GOOGLE_DISCOVERY_URL'],
    client_kwargs={
        'scope': 'openid email profile'
    }
)

# Facebook OAuth config
app.config['FACEBOOK_CLIENT_ID'] = os.environ.get("FACEBOOK_CLIENT_ID", "your_facebook_client_id")
app.config['FACEBOOK_CLIENT_SECRET'] = os.environ.get("FACEBOOK_CLIENT_SECRET", "your_facebook_client_secret")
facebook = oauth.register(
    name='facebook',
    client_id=app.config['FACEBOOK_CLIENT_ID'],
    client_secret=app.config['FACEBOOK_CLIENT_SECRET'],
    access_token_url='https://graph.facebook.com/v10.0/oauth/access_token',
    access_token_params=None,
    authorize_url='https://www.facebook.com/v10.0/dialog/oauth',
    authorize_params=None,
    api_base_url='https://graph.facebook.com/v10.0/',
    client_kwargs={'scope': 'email public_profile'}
)

@app.route('/')
def homepage():
    try:
        user = dict(session).get('user', None)
        return render_template('home.html', user=user)
    except Exception as e:
        logger.error(f"Homepage error: {e}", exc_info=True)
        return "An error occurred.", 500

@app.route('/login')
def login():
    try:
        return render_template('login.html')
    except Exception as e:
        logger.error(f"Login page error: {e}", exc_info=True)
        return "An error occurred.", 500

@app.route('/login/google')
def login_google():
    try:
        redirect_uri = url_for('authorize_google', _external=True)
        return google.authorize_redirect(redirect_uri)
    except Exception as e:
        logger.error(f"Google login error: {e}", exc_info=True)
        return "An error occurred.", 500

@app.route('/authorize/google')
def authorize_google():
    try:
        token = google.authorize_access_token()
        user_info = google.parse_id_token(token)
        session['user'] = user_info['email']
        return redirect('/')
    except Exception as e:
        logger.error(f"Google authorize error: {e}", exc_info=True)
        return "An error occurred.", 500

@app.route('/login/facebook')
def login_facebook():
    try:
        redirect_uri = url_for('authorize_facebook', _external=True)
        return facebook.authorize_redirect(redirect_uri)
    except Exception as e:
        logger.error(f"Facebook login error: {e}", exc_info=True)
        return "An error occurred.", 500

@app.route('/authorize/facebook')
def authorize_facebook():
    try:
        token = facebook.authorize_access_token()
        resp = facebook.get('me?fields=id,name,email')
        user_info = resp.json()
        session['user'] = user_info['email']
        return redirect('/')
    except Exception as e:
        logger.error(f"Facebook authorize error: {e}", exc_info=True)
        return "An error occurred.", 500

@app.route('/logout', methods=['POST'])
def logout():
    try:
        session.pop('user', None)
        return redirect('/')
    except Exception as e:
        logger.error(f"Logout error: {e}", exc_info=True)
        return "An error occurred.", 500

if __name__ == '__main__':
    app.run(debug=True)
