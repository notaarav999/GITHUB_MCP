# GitHub MCP Server

A Model Context Protocol (MCP) server that provides GitHub Pull Request review tools.

## ✅ Server Status: WORKING

Your MCP server is now running correctly! The "hanging" behavior is normal - it's waiting for an MCP client to connect.

## 🚀 How to Use

### 1. Setup GitHub Token (Optional but Recommended)

Create a `.env` file in your project directory:
```
GITHUB_TOKEN=your_github_token_here
```

To get a GitHub token:
1. Go to https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (for private repos) or `public_repo` (for public repos)
4. Copy the token and add it to your `.env` file

### 2. Available Tools

Your server provides two main tools:

#### `fetch_pr_data(owner, repo, pr_number)`
- **Purpose**: Retrieves PR diff and metadata from GitHub
- **Parameters**: 
  - `owner`: GitHub username or organization
  - `repo`: Repository name
  - `pr_number`: Pull request number
- **Returns**: PR title and diff content

#### `post_review_comment(owner, repo, pr_number, comment_body)`
- **Purpose**: Posts a review comment to a PR
- **Parameters**:
  - `owner`: GitHub username or organization
  - `repo`: Repository name
  - `pr_number`: Pull request number
  - `comment_body`: The review comment to post
- **Returns**: Success/error status

### 3. How to Connect a Client

#### Option A: Claude Desktop (Recommended)
1. Install Claude Desktop
2. Add your server to Claude's MCP configuration
3. The server will provide GitHub tools in Claude's interface

#### Option B: Custom MCP Client
```python
# Example of how to use the server programmatically
import subprocess
import json

# Start the server as a subprocess
server_process = subprocess.Popen(
    ['python', 'server.py'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)

# Send MCP requests to the server
# (This is a simplified example - real MCP clients are more complex)
```

#### Option C: Test the Functions Directly
```python
# Import and test the functions
import server

# Test fetching PR data
result = server.fetch_pr_data("microsoft", "vscode", 1)
print(result)

# Test posting a comment
result = server.post_review_comment("microsoft", "vscode", 1, "Great work!")
print(result)
```

## 🔧 Troubleshooting

### Server Won't Start
- Make sure you're in the correct directory
- Activate the virtual environment: `.\venv\Scripts\Activate.ps1`
- Run: `python server.py`

### "GITHUB_TOKEN not found" Warning
- This is normal if you haven't set up a token
- The server will still work, but GitHub API calls will fail
- Create a `.env` file with your token to fix this

### Server "Hangs" or "Freezes"
- This is **NORMAL BEHAVIOR** for MCP servers
- The server is waiting for a client to connect
- Press `Ctrl+C` to stop the server when done

## 📋 Example Usage

1. **Start the server**: `python server.py`
2. **Connect a client** (like Claude Desktop)
3. **Use the tools**:
   - "Fetch PR data for microsoft/vscode PR #12345"
   - "Post a review comment to microsoft/vscode PR #12345 saying 'Great work!'"

## 🎯 What's Working

✅ Server starts without errors  
✅ Proper error handling for missing tokens  
✅ Two GitHub tools available  
✅ Ready for MCP client connections  
✅ Robust error messages  

Your MCP server is fully functional and ready to use!

