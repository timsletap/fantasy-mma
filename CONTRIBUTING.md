# Contributing to MMA Fantasy Platform

Thank you for your interest in contributing to the MMA Fantasy Platform! This document provides guidelines and instructions for contributing.

## Getting Started

### Prerequisites

- Python 3.11+
- Docker & Docker Compose
- Git

### Development Setup

1. **Fork and Clone**
   ```bash
   git clone https://github.com/yourusername/fantasy-mma.git
   cd fantasy-mma
   ```

2. **Create Virtual Environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start Services**
   ```bash
   docker-compose up -d db redis
   ```

5. **Run Migrations**
   ```bash
   alembic upgrade head
   ```

6. **Run Tests**
   ```bash
   pytest
   ```

## Development Workflow

### 1. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### 2. Make Changes

- Write clean, readable code
- Follow PEP 8 style guide
- Add docstrings to functions and classes
- Include type hints

### 3. Write Tests

- Add tests for new features
- Ensure all tests pass
- Maintain or improve test coverage

### 4. Run Code Quality Checks

```bash
# Format code
black src/ tests/

# Lint code
flake8 src/ tests/ --max-line-length=100

# Type checking
mypy src/

# Run tests
pytest
```

### 5. Commit Changes

Follow conventional commits:

```bash
git commit -m "feat: add fighter ranking endpoint"
git commit -m "fix: resolve caching issue"
git commit -m "docs: update API documentation"
```

### 6. Push and Create Pull Request

```bash
git push origin feature/your-feature-name
```

Then create a pull request on GitHub.

## Code Style

### Python

- Use Black for code formatting
- Maximum line length: 100 characters
- Use type hints for function parameters and returns
- Add docstrings to public functions and classes

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Code style changes (formatting)
- `refactor:` Code refactoring
- `test:` Adding or updating tests
- `chore:` Maintenance tasks

## Testing Guidelines

### Writing Tests

1. **Unit Tests**: Test individual functions and methods
2. **Integration Tests**: Test interactions between components
3. **API Tests**: Test HTTP endpoints

### Running Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=src --cov-report=html

# Specific test file
pytest tests/test_api.py

# Specific test
pytest tests/test_api.py::TestFighterEndpoints::test_list_fighters
```

### Test Coverage

- Maintain test coverage above 80%
- Write tests for all new features
- Include edge cases and error scenarios

## Pull Request Process

1. **Update Documentation**
   - Update README if needed
   - Add docstrings to new code
   - Update API documentation

2. **Run Tests**
   - Ensure all tests pass
   - Check test coverage
   - Fix any failing tests

3. **Code Review**
   - Request review from maintainers
   - Address feedback
   - Make requested changes

4. **CI/CD Checks**
   - All CI checks must pass
   - Code quality checks pass
   - Security scans pass

5. **Merge**
   - Maintainers will merge when ready
   - PR will be squashed and merged
   - Commit message will be used for merge

## Project Structure

```
fantasy-mma/
├── src/
│   ├── api/          # FastAPI application
│   ├── models/       # Database models
│   ├── extractors/   # Scrapers
│   ├── services/     # Business logic
│   ├── orchestrator/ # Celery tasks
│   └── utils/        # Utilities
├── tests/            # Test suite
├── migrations/       # Database migrations
├── config/          # Configuration
└── docker/          # Dockerfiles
```

## Adding New Features

### API Endpoints

1. Create endpoint in `src/api/v1/`
2. Add caching if applicable
3. Write tests in `tests/test_api.py`
4. Update API documentation

### Database Models

1. Create model in `src/models/`
2. Add to `__init__.py`
3. Create migration: `alembic revision --autogenerate`
4. Write tests in `tests/test_models.py`

### Scrapers

1. Create scraper in `src/extractors/`
2. Use resilient HTTP client
3. Add error handling
4. Write tests in `tests/test_scraper.py`

## Reporting Issues

- Use GitHub Issues to report bugs
- Provide detailed information about the issue
- Include steps to reproduce
- Add logs and error messages

## Questions?

Feel free to:
- Open a GitHub Issue
- Contact maintainers
- Ask in discussions

Thank you for contributing! 🥊

