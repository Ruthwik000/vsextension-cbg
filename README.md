# DSA Contest Rooms - VS Code Extension

Contest-style collaborative DSA practice system with local mock judge.

## Features

- **Contest-Style Interface**: LeetCode/Codeforces-like experience inside VS Code
- **Local Code Execution**: Run Python, C++, and Java code locally
- **Mock Questions**: Pre-loaded DSA problems with test cases
- **Real-time Verdicts**: Accepted, Wrong Answer, Runtime Error, Time Limit Exceeded
- **Contest Timer**: Track remaining time
- **Room Sync Ready**: Architecture supports future backend integration

## Usage

1. **Create Contest Room**
   - Command Palette: `DSA: Create Contest Room`
   - Select questions from mock data
   - Contest starts with 1-hour timer

2. **Write Solution**
   - Write code in VS Code editor
   - Use the language specified in the question

3. **Run Code**
   - Click "Run Code" in the webview panel
   - View test results and verdict

## Requirements

- **Python**: `python` command available
- **C++**: `g++` compiler installed
- **Java**: `javac` and `java` commands available

## Installation

1. Clone this repository
2. Copy `.env.example` to `.env` and add your Ably API key:
   ```
   ABLY_API_KEY=your_ably_api_key_here
   ```
3. Run `npm install`
4. Run `npm run compile`
5. Press F5 to launch extension in debug mode

**Or install from VSIX:**
1. Download the `.vsix` file
2. In VS Code: `Extensions: Install from VSIX...`
3. Select the downloaded file
4. Reload VS Code

## Architecture

- **Client-only**: No backend required
- **Local Execution**: Uses Node.js child_process
- **Backend-ready**: Message contract supports future API integration
- **Ably Integration**: Room sync infrastructure (optional)

## Mock Questions

Includes 3 sample problems:
- Two Sum (Easy)
- Reverse String (Easy)
- Fibonacci Number (Medium)

## Future Enhancements

- Replace local execution with remote judge API
- Add more mock questions
- Implement collaborative features via Ably
- Add submission history
- Support more languages
