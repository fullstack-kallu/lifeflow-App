# Blood Bank App - Deployment Guide

## Architecture Overview

This project consists of two parts:
1. **Django Backend** - Hosted on PythonAnywhere (HTTPS)
2. **Flutter Mobile App** - WebView connecting to the Django backend

---

## Part 1: Django Backend Deployment (PythonAnywhere)

### Step 1: Create PythonAnywhere Account
1. Go to [PythonAnywhere.com](https://www.pythonanywhere.com/)
2. Click "Pricing & Signup" → Create a Beginner account (free)
3. Note your username (e.g., `yourusername`)

### Step 2: Upload Your Django Project
1. Log in to PythonAnywhere dashboard
2. Go to **Files** tab
3. Navigate to `/home/yourusername/`
4. Click **Upload** and upload the following files/folders:
   - `bloodbank/` folder
   - `bloodproject/` folder
   - `manage.py`

Or use the PythonAnywhere bash console:
```
bash
cd /home/yourusername/
# Clone from Git or upload via Files tab
```

### Step 3: Create Virtual Environment
In PythonAnywhere Bash console:
```
bash
cd /home/yourusername/
python -m venv myenv
source myenv/bin/activate
pip install django whitenoise
```

### Step 4: Configure WSGI File
1. Go to **Web** tab
2. Click **Add a new web app**
3. Choose **Manual configuration**
4. Select **Python 3.9+**
5. Click **WSGI configuration file** link
6. Edit the file to look like this:

```
python
import os
import sys

# Add your project directory to the path
path = '/home/yourusername/bloodproject'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'bloodproject.settings')

from django.core.wsgi import get_wsgi_application
from whitenoise import WhiteNoise

application = get_wsgi_application()
application = WhiteNoise(application, root=os.path.join(path, 'bloodbank', 'static'))
```

### Step 5: Configure Static Files
In PythonAnywhere Web tab:
1. Under **Static files**, add:
   - URL: `/static/`
   - Directory: `/home/yourusername/bloodproject/staticfiles/`

### Step 6: Run Migrations
In PythonAnywhere Bash console:
```
bash
cd /home/yourusername/bloodproject
source ~/myenv/bin/activate
python manage.py migrate
python manage.py collectstatic
```

### Step 7: Create Superuser (Optional)
```
bash
python manage.py createsuperuser
```

### Step 8: Reload the App
1. Go to PythonAnywhere **Web** tab
2. Click **Reload** button

### Your Django Backend URL
After deployment, your app will be available at:
```
https://yourusername.pythonanywhere.com
```

**IMPORTANT:** Note this URL - you'll need it for the Flutter app!

---

## Part 2: Flutter App Configuration

### Step 1: Update the Production URL
Edit `bloodbank_mobile/lib/webview_page.dart`:
```
dart
// Change this line to your PythonAnywhere URL
static const String productionUrl = 'https://yourusername.pythonanywhere.com';
```

### Step 2: Add Whitenoise to Django requirements
Create a `requirements.txt` in your Django project:
```
django>=4.2
whitenoise>=6.0
```

Install locally:
```
bash
pip install django whitenoise
```

---

## Part 3: Android Permissions

The AndroidManifest.xml has been configured with:
- `INTERNET` - Required for WebView to load the Django backend
- `ACCESS_FINE_LOCATION` - For finding nearby blood donors
- `ACCESS_COARSE_LOCATION` - For approximate location
- `ACCESS_BACKGROUND_LOCATION` - For background location updates

### Permission Handling in Flutter
The app now includes:
- Permission rationale dialogs
- Settings redirect for permanently denied permissions
- Graceful handling of permission denial

---

## Part 4: Building the APK

### Debug Build
```
bash
cd bloodbank_mobile
flutter build apk --debug
```

### Release Build
```
bash
cd bloodbank_mobile
flutter build apk --release
```

The APK will be at: `bloodbank_mobile/build/app/outputs/flutter-apk/app-release.apk`

---

## Troubleshooting

### Issue: "This site can't be reached"
- Verify PythonAnywhere web app is reloaded
- Check ALLOWED_HOSTS in settings.py includes your domain

### Issue: Static files not loading
- Run `python manage.py collectstatic`
- Check static files configuration in PythonAnywhere Web tab

### Issue: Location permission not working
- Ensure permissions are granted in Android Settings
- Check the app has location permission in device settings

### Issue: WebView not loading
- Verify the URL is HTTPS
- Check internet connectivity on device
- Ensure INTERNET permission is in manifest

---

## Security Notes for Production

1. **Change SECRET_KEY** in settings.py to a random value
2. **Set DEBUG = False** in production
3. **Use environment variables** for sensitive data (passwords, API keys)
4. **Enable HTTPS only** in production (PythonAnywhere provides this)

---

## Files Modified

### Django Backend
- `bloodbank/bloodproject/bloodproject/settings.py` - Added Whitenoise, ALLOWED_HOSTS, CSRF settings
- `bloodbank/bloodproject/wsgi.py` - WSGI configuration

### Flutter Mobile
- `bloodbank_mobile/lib/webview_page.dart` - Production WebView with error handling
- `bloodbank_mobile/lib/server_service.dart` - Removed (not needed)
- `bloodbank_mobile/android/app/src/main/AndroidManifest.xml` - Updated permissions
- `bloodbank_mobile/android/app/src/main/res/xml/network_security_config.xml` - Network security config

---

## Summary

After completing all steps:
1. Django backend runs at `https://yourusername.pythonanywhere.com`
2. Flutter WebView connects to this HTTPS URL
3. Location permissions are properly handled
4. APK can be built and installed on Android devices
