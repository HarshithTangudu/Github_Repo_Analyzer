from flask import Blueprint, request, jsonify, current_app
from services.github_service import GithubService
from services.static_analyzer import StaticAnalyzer
from services.architecture_detector import ArchitectureDetector
from utils.url_parser import parse_github_url
from utils.validators import validate_repo_request

analyze_bp = Blueprint('analyze', __name__)

@analyze_bp.route('/analyze', methods=['POST'])
def analyze_repo():
    """
    Endpoint to analyze a GitHub repository.
    Expected JSON: { "repo_url": "https://github.com/owner/repo" }
    """
    data = request.get_json()
    
    # 1. Validation
    is_valid, error = validate_repo_request(data)
    if not is_valid:
        return jsonify({"error": error}), 400
        
    repo_url = data['repo_url']
    owner, repo_name = parse_github_url(repo_url)
    
    if not owner or not repo_name:
         return jsonify({"error": "Invalid GitHub URL. Must be a valid repo URL."}), 400

    github_service = GithubService()
    static_analyzer = StaticAnalyzer()
    arch_detector = ArchitectureDetector()

    try:
        current_app.logger.info(f"Starting analysis for {owner}/{repo_name}")
        
        # 2. Fetch Data
        # Verify repo exists first
        metadata = github_service.get_repo_metadata(owner, repo_name)
        if not metadata:
             return jsonify({"error": f"Repository {owner}/{repo_name} not found on GitHub"}), 404
             
        file_tree = github_service.get_repo_contents(owner, repo_name)
        if not file_tree:
             return jsonify({"error": "Could not fetch file tree or repository is empty"}), 400
        
        # 3. Static Analysis
        analysis_results = static_analyzer.analyze(file_tree)
        
        # 4. Architecture Detection
        architecture = arch_detector.detect(file_tree)
        
        # 5. Construct Response
        response = {
            "repository": f"{owner}/{repo_name}",
            "tech_stack": analysis_results["tech_stack"],
            "project_type": analysis_results["project_type"],
            "architecture": architecture,
            "quality_signals": analysis_results["quality_signals"],
            "summary": f"{analysis_results['project_type']} project using {', '.join(analysis_results['tech_stack']['languages'])}",
            "strengths": [],
            "improvements": []
        }
        
        # 6. Heuristic Improvements/Strengths (Simple Logic)
        qualities = analysis_results['quality_signals']
        
        if qualities['has_tests']:
            response['strengths'].append("Includes automated tests")
        else:
            response['improvements'].append("Add automated tests (e.g. pytest, jest)")
            
        if qualities['has_ci']:
            response['strengths'].append("Has CI/CD configuration")
        else:
            response['improvements'].append("Setup CI/CD pipeline (GitHub Actions)")
            
        if qualities['has_readme']:
             response['strengths'].append("Has documentation (README)")
        else:
             response['improvements'].append("Add a README.md to document the project")
             
        if qualities['has_docker']:
            response['strengths'].append("Containerized with Docker")

        if qualities['has_env_sample']:
            response['strengths'].append("Uses environment configuration examples")

        current_app.logger.info(f"Analysis complete for {owner}/{repo_name}")
        return jsonify(response), 200

    except Exception as e:
        current_app.logger.error(f"Analysis failed for {repo_url}: {str(e)}", exc_info=True)
        return jsonify({"error": "Internal Server Error", "details": str(e)}), 500
