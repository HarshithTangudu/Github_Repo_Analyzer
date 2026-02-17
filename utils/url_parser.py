import re
from urllib.parse import urlparse

def parse_github_url(url):
    """
    Parses a GitHub repository URL and returns the owner and repo name.
    
    Args:
        url (str): The GitHub repository URL.
        
    Returns:
        tuple: (owner, repo_name) or (None, None) if invalid.
    """
    if not url:
        return None, None
        
    # Remove trailing slash
    url = url.rstrip('/')
    
    # Handle SSH urls if needed, but primarily HTTP/HTTPS for this scope
    # Standardize to https
    if url.startswith('git@github.com:'):
        url = url.replace('git@github.com:', 'https://github.com/')
    
    parsed = urlparse(url)
    if parsed.netloc != 'github.com':
        return None, None
        
    path_parts = parsed.path.strip('/').split('/')
    
    if len(path_parts) < 2:
        return None, None
        
    return path_parts[0], path_parts[1]
