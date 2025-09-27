# Contributing to CollegeBuddy 🎓

Thank you for your interest in contributing to CollegeBuddy! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/collegebuddy.git
   cd collegebuddy
   ```

2. **Environment Setup**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # or
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Install Dependencies**
   ```bash
   pip install -e .
   pip install -r requirements-dev.txt  # Development dependencies
   ```

4. **Environment Configuration**
   ```bash
   cp .env.example .env
   # Add your GROQ_API_KEY to .env
   ```

## 🎯 Ways to Contribute

### 🐛 Bug Reports
- Use the [Bug Report Template](.github/ISSUE_TEMPLATE/bug_report.md)
- Include steps to reproduce, expected vs actual behavior
- Provide system information (OS, Python version, etc.)

### ✨ Feature Requests  
- Use the [Feature Request Template](.github/ISSUE_TEMPLATE/feature_request.md)
- Describe the problem and proposed solution
- Consider backwards compatibility

### 🔧 Code Contributions

#### Branch Naming
- `feature/description` - New features
- `fix/description` - Bug fixes  
- `docs/description` - Documentation updates
- `refactor/description` - Code improvements

#### Commit Messages
Follow [Conventional Commits](https://conventionalcommits.org/):
```
feat: add voice interface support
fix: resolve FAISS indexing issue  
docs: update API documentation
style: improve mobile responsiveness
```

### 📝 Code Standards

#### Python (Backend)
```python
# Use type hints
def process_query(message: str, session_id: Optional[str] = None) -> ChatResponse:
    """Process a chat message and return formatted response."""
    pass

# Follow PEP 8
# Max line length: 88 characters
# Use black for formatting: black src/
```

#### JavaScript (Frontend)
```javascript
// Use modern ES6+ syntax
class CollegeBuddy {
    constructor() {
        // Use descriptive variable names
        this.chatContainer = document.getElementById('chatMessages');
    }
    
    // Use async/await for promises
    async sendMessage() {
        try {
            const response = await fetch('/chat', options);
        } catch (error) {
            this.handleError(error);
        }
    }
}
```

#### CSS
```css
/* Use CSS custom properties for theming */
:root {
    --primary-color: #6366f1;
    --text-color: #ffffff;
}

/* Use BEM naming convention */
.chat-message__content {
    color: var(--text-color);
}
```

## 🧪 Testing

### Running Tests
```bash
# Backend tests
python -m pytest tests/

# Frontend tests (if using a test framework)
npm test

# Integration tests
python -m pytest tests/integration/
```

### Adding Tests
- Write tests for new features
- Maintain or improve code coverage
- Test edge cases and error conditions

## 📋 Pull Request Process

1. **Pre-submission Checklist**
   - [ ] Code follows style guidelines
   - [ ] Tests pass locally
   - [ ] Documentation updated if needed
   - [ ] No merge conflicts with main branch

2. **PR Description**
   - Clear title and description
   - Link related issues: "Fixes #123"
   - Include screenshots for UI changes
   - List breaking changes if any

3. **Review Process**
   - At least one maintainer approval required
   - Address feedback promptly
   - Keep PR focused and atomic

## 🏗️ Development Guidelines

### Adding New Features

#### Backend Features
1. Create new endpoints in `src/main.py`
2. Add proper error handling and logging
3. Update API documentation
4. Add tests in `tests/`

#### Frontend Features  
1. Update HTML structure if needed
2. Add CSS styles following design system
3. Implement JavaScript functionality
4. Test responsive design

#### Document Processing
1. Add new parsers in `src/parsers/`
2. Update indexing logic in `scripts/build_index.py`
3. Test with various document types
4. Update supported formats documentation

### Performance Considerations
- Profile code changes for performance impact
- Optimize database queries and vector searches  
- Consider memory usage for large documents
- Test with realistic data volumes

## 📚 Documentation

### Code Documentation
- Use docstrings for all functions and classes
- Include parameter types and return values
- Add usage examples for complex functions

### User Documentation
- Update README.md for new features
- Create tutorials for complex workflows
- Include screenshots and examples
- Keep documentation current with code changes

## 🎨 Design Guidelines

### UI/UX Principles
- Mobile-first responsive design
- Consistent with existing design system
- Accessible (ARIA labels, keyboard navigation)
- Fast loading and smooth animations

### Color Scheme
```css
/* Dark theme palette */
--primary-bg: #0f0f23;
--secondary-bg: #1a1a2e;  
--accent-color: #6366f1;
--text-primary: #ffffff;
--text-secondary: #a1a1aa;
```

## 🔒 Security Guidelines

- Never commit API keys or sensitive data
- Use environment variables for configuration
- Validate all user inputs
- Follow OWASP security guidelines
- Report security issues privately

## 📞 Getting Help

- **Discord**: [Join our community](https://discord.gg/your_invite)
- **GitHub Discussions**: For questions and ideas
- **Email**: dev@collegebuddy.com for private matters

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes for significant contributions  
- Special badges for major contributions

## 📄 Code of Conduct

Please read and follow our [Code of Conduct](CODE_OF_CONDUCT.md) to ensure a welcoming environment for all contributors.

---

**Thank you for contributing to CollegeBuddy! Together we're making education more accessible through AI.** 🚀