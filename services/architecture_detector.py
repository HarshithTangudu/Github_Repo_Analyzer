class ArchitectureDetector:
    def detect(self, file_tree):
        """
        Detects architecture patterns based on folder structure.
        
        Args:
           file_tree (list): List of file objects from GitHub API.
           
        Returns:
            str: Detected architecture pattern.
        """
        # Get directories
        dirs = set()
        for f in file_tree:
            if f['type'] == 'tree': # explicit directory
                dirs.add(f['path'])
            else: # inferred directory from file path
                parts = f['path'].split('/')
                if len(parts) > 1:
                    dirs.update(parts[:-1]) # add all parent dirs
                    
        # Check patterns
        has_controllers = any('controllers' in d for d in dirs)
        has_services = any('services' in d for d in dirs)
        has_repositories = any('repositories' in d for d in dirs)
        has_models = any('models' in d for d in dirs)
        has_views = any('views' in d for d in dirs)
        
        if has_controllers and has_services and has_repositories:
            return "Layered Architecture"
            
        if has_models and has_views and has_controllers:
            return "MVC"
            
        # Check for microservices (often multiple service folders or top level dirs with dockerfiles)
        # Simplified check:
        # If we see multiple folders that look like apps (e.g. 'users-service', 'inventory-service')
        # This is hard to detect with regex on just dirs without content, but let's try a heuristic
        
        return "Monolith (Default)"
