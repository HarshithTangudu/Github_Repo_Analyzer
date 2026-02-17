import re

class StaticAnalyzer:
    def analyze(self, file_tree):
        """
        Analyzes the file tree to detect tech stack, frameworks, and project type.
        
        Args:
            file_tree (list): List of file objects from GitHub API.
            
        Returns:
            dict: Analysis results.
        """
        files = [f['path'] for f in file_tree if f['type'] == 'blob']
        
        return {
            "tech_stack": self._detect_tech_stack(files),
            "project_type": self._detect_project_type(files),
            "quality_signals": self._detect_quality_signals(files)
        }

    def _detect_tech_stack(self, files):
        stack = {
            "languages": set(),
            "frameworks": set(),
            "tools": set()
        }
        
        # Language & Tool Detection Rules
        for f in files:
            lower_f = f.lower()
            if lower_f.endswith('requirements.txt'):
                stack["languages"].add("Python")
            elif lower_f.endswith('package.json'):
                stack["languages"].add("Node.js")
            elif lower_f.endswith('pom.xml'):
                stack["languages"].add("Java")
            elif lower_f.endswith('build.gradle'):
                stack["languages"].add("Java (Gradle)")
            elif lower_f.endswith('dockerfile'):
                stack["tools"].add("Docker")
            elif lower_f.endswith('.py'):
                stack["languages"].add("Python")
            elif lower_f.endswith('.js'):
                stack["languages"].add("JavaScript")
            elif lower_f.endswith('.ts'):
                stack["languages"].add("TypeScript")
            elif lower_f.endswith('.go'):
                stack["languages"].add("Go")
            elif lower_f.endswith('.rs'):
                stack["languages"].add("Rust")
                
        # Framework Detection (Simplified based on file presence for now)
        # Deep framework detection requires reading file content which we skip for speed in MVP
        # unless we specifically fetch manifest files.
        # But we can infer some from file names or paths.
        if "manage.py" in files:
            stack["frameworks"].add("Django")
        if "app.py" in files and "Python" in stack["languages"]:
            # Weak signal for Flask, but common
            stack["frameworks"].add("Flask") 
        
        return {k: list(v) for k, v in stack.items()}

    def _detect_project_type(self, files):
        # Heuristic classification
        if any('src/components' in f for f in files):
            return "Frontend React" # Simplified
        
        if 'notebooks' in [f.split('/')[0] for f in files] or any(f.endswith('.ipynb') for f in files):
             return "Data Science"
             
        if 'app.py' in files or 'wsgi.py' in files:
            return "Backend API"
            
        # Default
        return "General"

    def _detect_quality_signals(self, files):
        return {
            "has_tests": any('test' in f.lower() for f in files),
            "has_readme": any(f.lower().startswith('readme') for f in files),
            "has_ci": any('.github/workflows' in f for f in files),
            "has_docker": any('dockerfile' in f.lower() for f in files),
            "has_env_sample": any('.env.example' in f or '.env.sample' in f for f in files)
        }
