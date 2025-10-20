# Contributing to CLII

Thank you for considering contributing to CLII! This document outlines the process for contributing to the project.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/CLII.git
   cd CLII
   ```

3. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -e .
   pip install -r requirements-dev.txt
   ```

## Development Workflow

1. Create a new branch for your feature or bug fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and ensure tests pass:
   ```bash
   pytest tests/
   ```

3. Add tests for new functionality

4. Update documentation as needed

5. Commit your changes with a descriptive message:
   ```bash
   git commit -m "Add feature: description of your changes"
   ```

6. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

7. Open a Pull Request on GitHub

## Code Style

- Follow PEP 8 guidelines for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and small

## Testing

- Write tests for all new features
- Ensure all tests pass before submitting a PR
- Aim for high test coverage

Run tests with:
```bash
pytest tests/ -v
```

## Pull Request Process

1. Update the README.md with details of changes if applicable
2. Update the CHANGELOG.md (if it exists)
3. The PR will be merged once you have the sign-off of a maintainer

## Questions?

If you have questions, feel free to open an issue on GitHub.

## Code of Conduct

Be respectful and constructive in all interactions with the community.
