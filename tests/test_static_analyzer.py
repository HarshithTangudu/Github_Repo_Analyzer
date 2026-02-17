import unittest
from services.static_analyzer import StaticAnalyzer

class TestStaticAnalyzer(unittest.TestCase):
    def setUp(self):
        self.analyzer = StaticAnalyzer()

    def test_detect_python_stack(self):
        files = [
            "requirements.txt",
            "app.py",
            "utils/helper.py"
        ]
        # tech_stack is expected to use keys: languages, frameworks, tools
        # The analyzer takes a list of file paths (strings) in its helper methods, 
        # but the main analyze() method expects a list of dicts (from GitHub API).
        # We need to test the helper methods directly or mock the API response format.
        
        # Testing helper method _detect_tech_stack directly
        stack = self.analyzer._detect_tech_stack(files)
        self.assertIn("Python", stack["languages"])
        self.assertIn("Flask", stack["frameworks"]) # app.py + python -> Flask heuristic

    def test_detect_node_stack(self):
        files = [
            "package.json",
            "src/index.js",
            "Dockerfile"
        ]
        stack = self.analyzer._detect_tech_stack(files)
        self.assertIn("Node.js", stack["languages"])
        self.assertIn("JavaScript", stack["languages"])
        self.assertIn("Docker", stack["tools"])

    def test_detect_django(self):
        files = ["manage.py", "requirements.txt"]
        stack = self.analyzer._detect_tech_stack(files)
        self.assertIn("Django", stack["frameworks"])

    def test_project_type_backend(self):
        files = ["app.py", "routes/api.py"]
        ptype = self.analyzer._detect_project_type(files)
        self.assertEqual(ptype, "Backend API")

    def test_project_type_datascience(self):
        files = ["notebooks/analysis.ipynb", "data/cleaned.csv"]
        ptype = self.analyzer._detect_project_type(files)
        self.assertEqual(ptype, "Data Science")

if __name__ == '__main__':
    unittest.main()
