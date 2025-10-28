# CI/CD Pipeline Setup

## 🚀 Overview

Complete GitHub Actions CI/CD pipeline for automatic testing, building, and deployment of the MMA Fantasy Platform.

## 📋 Pipeline Workflows

### 1. Main CI Pipeline (`.github/workflows/ci.yml`)

Runs on every push and pull request to `main` or `develop` branches.

#### Jobs:

**Lint** - Code Quality Checks
- Black formatting check
- Flake8 linting
- MyPy type checking
- Runs on Ubuntu latest

**Test** - Automated Testing  
- Runs tests on Python 3.10, 3.11, and 3.12
- Uses PostgreSQL 15 (service container)
- Uses Redis 7 (service container)
- Coverage reporting with Codecov integration
- Uploads coverage reports

**Build** - Docker Image Building
- Builds API image
- Builds Scraper image
- Pushes to GitHub Container Registry
- Only runs on push (not pull requests)
- Uses Docker BuildKit caching

**Security** - Vulnerability Scanning
- Trivy security scanning
- Scans filesystem for vulnerabilities
- Uploads results to GitHub Security tab

**Deploy** - Production Deployment
- Deploys to production on `main` branch
- Placeholder for deployment configuration
- Customize based on hosting provider

### 2. Docker Publish (`.github/workflows/docker-publish.yml`)

Separate workflow for publishing Docker images with version tags.

**Features:**
- Automatic version tagging
- Semantic versioning support
- Tagged releases
- Branch-based tags
- SHA-based tags

## 🔧 Configuration Files

### Dependabot (`.github/dependabot.yml`)

Automated dependency updates:
- Python packages: Weekly
- Docker images: Weekly  
- GitHub Actions: Monthly

### Issue Templates

- Bug Report template
- Feature Request template

### Pull Request Template

Structured PR template with checklists for:
- Type of change
- Testing requirements
- Code quality checklist
- Documentation updates

## 📊 Pipeline Stages

### 1. Code Quality Checks
```yaml
- Black: Code formatting
- Flake8: Linting
- MyPy: Type checking
```

### 2. Testing
```yaml
Matrix Strategy:
  Python: 3.10, 3.11, 3.12
  
Services:
  PostgreSQL 15
  Redis 7
  
Steps:
  Install dependencies
  Run pytest with coverage
  Upload coverage to Codecov
```

### 3. Building
```yaml
- Build API image
- Build Scraper image  
- Push to GHCR
- Cache Docker layers
```

### 4. Security
```yaml
- Trivy vulnerability scanning
- Upload security reports
```

### 5. Deployment
```yaml
- Deploy to production
- Customize based on provider
```

## 🎯 Features

### ✅ Automatic Testing
- Runs on every push/PR
- Multiple Python versions
- Full test suite coverage
- Integration with Codecov

### ✅ Docker Image Building
- Automatic image builds
- Pushed to GitHub Container Registry
- Layer caching for faster builds
- Both API and Scraper images

### ✅ Code Quality
- Black formatting checks
- Flake8 linting
- Type checking with MyPy
- Prevents merging low-quality code

### ✅ Security Scanning
- Trivy vulnerability detection
- Automatic security reports
- GitHub Security tab integration

### ✅ Dependency Updates
- Dependabot automatic updates
- Weekly security patches
- Monthly Action updates

## 🚦 Status Badge

Add to your README:

```markdown
![CI](https://github.com/yourusername/fantasy-mma/workflows/CI%2FCD%20Pipeline/badge.svg)
```

## 📦 Artifacts

### Docker Images

Available at: `ghcr.io/<username>/fantasy-mma`

**Tags:**
- `main` - Latest main branch
- `v1.0.0` - Version tags
- `abc1234` - SHA tags

**Images:**
- `mma-fantasy-api` - FastAPI application
- `mma-fantasy-scraper` - Scraper worker

### Coverage Reports

Available at: Codecov.io
- Detailed coverage reports
- Coverage trends
- Missing coverage alerts

## 🔐 Security

### Trivy Scanning
- Scans for vulnerabilities
- Reports to GitHub Security
- Blocks unsafe dependencies

### Secret Management
- Uses GitHub Secrets
- Never expose credentials
- Rotate regularly

## 📈 Monitoring

### Pipeline Metrics
- Build time tracking
- Success/failure rates
- Test execution times

### Notifications
- Email on failures
- Slack integration possible
- GitHub notifications

## 🛠️ Customization

### Adding New Jobs

Edit `.github/workflows/ci.yml`:

```yaml
jobs:
  new-job:
    name: New Job
    runs-on: ubuntu-latest
    steps:
      - name: Do something
        run: echo "Hello"
```

### Deployment Configuration

Customize deployment in `.github/workflows/ci.yml`:

```yaml
deploy:
  steps:
    - name: Deploy to Railway
      run: railway up --detach
      env:
        RAILWAY_TOKEN: ${{ secrets.RAILWAY_TOKEN }}
```

### Test Matrix

Add more Python versions:

```yaml
strategy:
  matrix:
    python-version: ['3.10', '3.11', '3.12', '3.13']
```

## 🎓 Usage

### Workflow Triggers

The pipeline runs on:
- Push to `main` or `develop`
- Pull requests to `main` or `develop`
- Tagged releases (`v*`)
- Manual workflow dispatch

### Pull Request Checks

Before merging:
1. ✅ All tests must pass
2. ✅ Code quality checks pass
3. ✅ Security scans pass
4. ✅ Coverage maintained
5. ✅ Reviews approved

### Deployment

Automatic deployment on:
- Push to `main` branch
- Only after all checks pass
- Manual approval (optional)

## 🐛 Troubleshooting

### Build Failures

```bash
# Check workflow logs
gh run list
gh run view

# Re-run failed job
gh run rerun
```

### Local Testing

```bash
# Run same checks locally
black --check src/
flake8 src/
pytest tests/
```

### Docker Build Issues

```bash
# Test Docker build locally
docker build -f docker/Dockerfile.api -t test-image .
docker run test-image
```

## 📚 Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Docker Buildx](https://docs.docker.com/buildx)
- [Trivy Security Scanner](https://aquasecurity.github.io/trivy)
- [Codecov](https://about.codecov.io)

## 🎉 Next Steps

1. **Configure Secrets**
   - Add required secrets to GitHub
   - Configure deployment tokens

2. **Customize Deployment**
   - Update deploy job for your hosting
   - Add deployment scripts

3. **Monitor Pipeline**
   - Watch first few runs
   - Adjust as needed

4. **Add Badges**
   - Add status badges to README
   - Update documentation

## 📊 Current Status

All CI/CD components configured:
- ✅ Linting and code quality
- ✅ Multi-version testing
- ✅ Docker image building
- ✅ Security scanning
- ✅ Coverage reporting
- ✅ Deployment scaffolding

The pipeline is ready to use! Just push to GitHub and watch it run. 🚀

