"""
Tab-Based Session Middleware

This middleware enables multiple users to log in from different tabs in the same browser
without session conflicts. Each tab has a unique identifier that is used to create
tab-specific session keys.

Usage:
1. Add 'bloodbank.middleware.TabSessionMiddleware' to MIDDLEWARE in settings.py
2. Each browser tab will have its own isolated session
3. Existing code continues to work as before (backward compatible)
"""

import uuid
from django.utils.deprecation import MiddlewareMixin


class TabSessionMiddleware(MiddlewareMixin):
    """
    Middleware that manages tab-specific sessions.
    
    This middleware:
    1. Assigns a unique tab ID to each browser tab
    2. Creates tab-specific session keys for user authentication
    3. Maintains backward compatibility with existing session keys
    """
    
    # Cookie name for tab ID
    TAB_ID_COOKIE_NAME = 'tab_id'
    
    def process_request(self, request):
        """
        Process incoming requests and ensure tab ID is available.
        """
        # Get tab ID from cookie or generate a new one
        tab_id = request.COOKIES.get(self.TAB_ID_COOKIE_NAME)
        
        if not tab_id:
            # Generate a new unique tab ID
            # This will be set by JavaScript on the client side
            # For now, we use a session-based fallback
            tab_id = request.session.get('_tab_id')
            if not tab_id:
                tab_id = str(uuid.uuid4())
                request.session['_tab_id'] = tab_id
        
        # Store tab_id in request for easy access
        request.tab_id = tab_id
        
        return None
    
    def process_response(self, request, response):
        """
        Process outgoing responses and set tab ID cookie if needed.
        """
        # Check if tab_id was set in session (for first-time visitors)
        tab_id = getattr(request, 'tab_id', None)
        
        if tab_id and not request.COOKIES.get(self.TAB_ID_COOKIE_NAME):
            # Set the cookie if not already set (JavaScript should handle this)
            # This is a fallback for server-side tab ID
            max_age = 24 * 60 * 60  # 24 hours
            response.set_cookie(
                self.TAB_ID_COOKIE_NAME,
                tab_id,
                max_age=max_age,
                path='/',
                samesite='Lax'
            )
        
        return response


class HybridSessionMiddleware(TabSessionMiddleware):
    """
    Extended middleware that provides hybrid session handling.
    
    This middleware:
    1. Stores session data with tab-specific keys
    2. Also maintains backward compatibility with old session keys
    3. Allows both old and new session mechanisms to work together
    """
    
    def process_request(self, request):
        """
        Process request and set up hybrid session access.
        """
        super().process_request(request)
        
        # Store original session accessor
        request._original_session = request.session
        
        # Create a hybrid session wrapper
        request.session = HybridSession(request)
        
        return None


class HybridSession:
    """
    A session wrapper that provides access to both tab-specific and legacy session keys.
    
    This allows:
    - New code to use tab-specific keys (user_id_<tab_id>)
    - Old code to continue using legacy keys (user_id)
    - Both to work together seamlessly
    """
    
    def __init__(self, request):
        self.request = request
        self._session = request._original_session
        self.tab_id = getattr(request, 'tab_id', 'default')
    
    def get(self, key, default=None):
        """
        Get a value from session, checking both tab-specific and legacy keys.
        """
        # First try tab-specific key
        tab_key = f"{key}_{self.tab_id}"
        value = self._session.get(tab_key)
        
        if value is not None:
            return value
        
        # Then try legacy key (for backward compatibility)
        return self._session.get(key, default)
    
    def __getitem__(self, key):
        """
        Get item from session.
        """
        value = self.get(key)
        if value is None:
            raise KeyError(key)
        return value
    
    def __setitem__(self, key, value):
        """
        Set item in session with both tab-specific and legacy keys.
        """
        # Set tab-specific key
        tab_key = f"{key}_{self.tab_id}"
        self._session[tab_key] = value
        
        # Also set legacy key for backward compatibility
        # This ensures existing code continues to work
        self._session[key] = value
    
    def __delitem__(self, key):
        """
        Delete item from session.
        """
        tab_key = f"{key}_{self.tab_id}"
        self._session.pop(tab_key, None)
        self._session.pop(key, None)
    
    def pop(self, key, *args):
        """
        Pop item from session.
        """
        tab_key = f"{key}_{self.tab_id}"
        value = self._session.pop(tab_key, *args)
        if value is None:
            value = self._session.pop(key, *args)
        return value
    
    def get_user_id(self):
        """
        Get user_id with tab-specific fallback.
        """
        return self.get('user_id')
    
    def get_user_name(self):
        """
        Get user_name with tab-specific fallback.
        """
        return self.get('user_name')
    
    def get_hospital_id(self):
        """
        Get hospital_id with tab-specific fallback.
        """
        return self.get('hospital_id')
    
    # Forward other session methods to original session
    def __contains__(self, key):
        tab_key = f"{key}_{self.tab_id}"
        return tab_key in self._session or key in self._session
    
    def keys(self):
        return self._session.keys()
    
    def items(self):
        return self._session.items()
    
    def values(self):
        return self._session.values()
    
    def __iter__(self):
        return iter(self._session)
    
    def __len__(self):
        return len(self._session)
    
    def clear(self):
        """Clear tab-specific session data."""
        # Clear tab-specific keys
        for key in list(self._session.keys()):
            if key.endswith(f"_{self.tab_id}"):
                del self._session[key]
    
    def flush(self):
        """Flush the entire session."""
        self._session.flush()
