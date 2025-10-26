# server.py (Excerpt)

import os
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import requests

# Load secrets from .env file
load_dotenv()
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

# Check if token is available
if not GITHUB_TOKEN:
    print("WARNING: GITHUB_TOKEN not found in environment variables.")
    print("Please create a .env file with: GITHUB_TOKEN=your_token_here")
    print("Or set the environment variable directly.")
    GITHUB_TOKEN = ""

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}" if GITHUB_TOKEN else "",
    "Accept": "application/vnd.github.v3.diff", # Request the PR as a raw diff file
}
# Initialize the MCP Server
mcp = FastMCP("GitHubReviewAgent")

@mcp.tool()
def fetch_pr_data(owner: str, repo: str, pr_number: int) -> str:
    """
    Retrieves the raw code diff (changes) for a Pull Request from GitHub.
    Use this tool before attempting to generate a review.
    """
    if not GITHUB_TOKEN:
        return "ERROR: GITHUB_TOKEN not configured. Please set up your GitHub token first."
    
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}"
    
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status() # Raise an exception for bad status codes
        
        # GitHub returns the raw diff content because of the Accept header
        pr_diff = response.text 
        
        # CRUCIAL: Condense the massive diff for the LLM
        # For an MVP, we just return the diff, but in production, you would summarize this.
        return f"PR Title: {response.json().get('title')}\nPR Diff:\n{pr_diff[:5000]}..."
        
    except requests.exceptions.RequestException as e:
        # Return a clean error message to the AI
        return f"ERROR: Failed to fetch PR data. Check repo/PR number or token. API Response: {e}"
    
# server.py (Add to existing file)

@mcp.tool()
def post_review_comment(owner: str, repo: str, pr_number: int, comment_body: str) -> str:
    """
    Posts a review comment (the AI's output) to the specified Pull Request.
    This should be the final action taken by the agent.
    """
    if not GITHUB_TOKEN:
        return "ERROR: GITHUB_TOKEN not configured. Please set up your GitHub token first."
    
    # Note: Posting a comment uses a different endpoint and media type than fetching the diff.
    comments_url = f"https://api.github.com/repos/{owner}/{repo}/issues/{pr_number}/comments"
    
    # We re-use the GITHUB_TOKEN for authentication
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    
    payload = {"body": comment_body}
    
    try:
        response = requests.post(comments_url, headers=headers, json=payload)
        response.raise_for_status()
        return f"SUCCESS: Review posted to PR #{pr_number}. Response Status: {response.status_code}"
    except requests.exceptions.RequestException as e:
        return f"ERROR: Failed to post comment. Check token permissions or PR status. Details: {e}"

if __name__ == "__main__":
    mcp.run()