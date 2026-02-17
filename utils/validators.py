import re

def validate_repo_request(data):
    """
    Validates the incoming request data for repository analysis.
    
    Args:
        data (dict): The JSON payload from the request.
        
    Returns:
        tuple: (is_valid, error_message)
    """
    if not data:
        return False, "Request body is empty"
        
    repo_url = data.get('repo_url')
    if not repo_url:
        return False, "Field 'repo_url' is required"
        
    if not isinstance(repo_url, str):
        return False, "'repo_url' must be a string"
    
    # Basic URL format check
    if not repo_url.startswith(('http://', 'https://', 'git@')):
        return False, "Invalid URL format"
        
    return True, None
