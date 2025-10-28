# Restructuring Guide - MMA Fantasy Platform

## Executive Summary

This document outlines the reorganization of the MMA Fantasy Platform project into a professional, enterprise-grade directory structure suitable for experienced software managers.

## Current Issues

1. **Mixed Concerns**: Backend API and scrapers in same `src/` directory
2. **Unclear Boundaries**: Frontend and backend mixing
3. **Hard to Navigate**: Deep nesting, unclear naming
4. **Not Scalable**: Difficult to add new services

## Proposed Solution

Reorganize into 7 major categories with numeric prefixes for ordering:

1. **01_backend_services** - All backend code
2. **02_user_interface_frontend** - Frontend application
3. **03_infrastructure_as_code** - Docker, CI/CD
4. **04_database_design** - Database schemas
5. **05_testing_framework** - All tests
6. **06_documentation** - Project docs
7. **07_scripts_and_utilities** - Helper scripts

## Migration Steps

### Phase 1: Create New Structure

```bash
# Create main directories
mkdir -p 01_backend_services/{api_service,data_collection_service,shared_infrastructure}
mkdir -p 02_user_interface_frontend
mkdir -p 03_infrastructure_as_code/{containerization,continuous_integration}
mkdir -p 04_database_design/{schema_definitions,migrations,seed_data}
mkdir -p 05_testing_framework/{unit_tests,integration_tests,end_to_end_tests}
mkdir -p 06_documentation/{architecture,api,operational_runbooks}
mkdir -p 07_scripts_and_utilities/{development_tools,maintenance_scripts}
```

### Phase 2: Move Existing Code

```bash
# API Service
mv src/api/* → 01_backend_services/api_service/application/routes/
mv src/services/* → 01_backend_services/api_service/domain/use_cases/
mv src/utils/cache.py → 01_backend_services/api_service/infrastructure/caching/
mv src/utils/metrics.py → 01_backend_services/api_service/infrastructure/monitoring/

# Data Collection Service
mv src/extractors/* → 01_backend_services/data_collection_service/scrapers/
mv src/orchestrator/* → 01_backend_services/data_collection_service/orchestrators/
mv src/validators/* → 01_backend_services/data_collection_service/validators/

# Shared Infrastructure
mv src/models/* → 01_backend_services/shared_infrastructure/database/models/
mv src/utils/database.py → 01_backend_services/shared_infrastructure/database/
mv src/utils/cache.py → 01_backend_services/shared_infrastructure/caching/

# Frontend
mv frontend/* → 02_user_interface_frontend/

# Infrastructure
mv docker/* → 03_infrastructure_as_code/containerization/dockerfiles/
mv .github/* → 03_infrastructure_as_code/continuous_integration/github_actions/

# Database
mv migrations/* → 04_database_design/migrations/alembic/

# Tests
mv tests/* → 05_testing_framework/

# Documentation
mv docs/* → 06_documentation/
```

### Phase 3: Update Import Paths

Update all Python imports:

```python
# Old
from src.api.v1 import fighters

# New
from api_service.application.routes import fighters_route
```

Update frontend imports:

```javascript
// Old
import api from '../services/api'

// New
import api from '../data_access/api_client'
```

### Phase 4: Update Configuration Files

```bash
# Update docker-compose.yml
# Update import paths in all Python files
# Update API routes
# Update frontend build config
```

## Benefits

### Immediate Benefits
- Clear structure visible to managers
- Easy to onboard new developers
- Predictable file locations

### Long-term Benefits
- Scalable to multiple services
- Easy to split into microservices
- Clear separation of concerns
- Professional appearance

## Timeline

- **Phase 1**: Create structure (1 day)
- **Phase 2**: Move files (2 days)
- **Phase 3**: Update imports (3 days)
- **Phase 4**: Test & validate (2 days)
- **Total**: ~1 week

## Risk Mitigation

1. **Keep backup**: Copy entire project before restructuring
2. **Incremental**: Move one module at a time
3. **Test frequently**: Run tests after each migration
4. **Update documentation**: Keep READMEs updated

## Rollback Plan

If issues arise:
1. Restore from backup
2. Review what went wrong
3. Adjust plan
4. Retry with lessons learned

## Success Criteria

✅ All code compiles without errors
✅ All tests pass
✅ Frontend works with new structure
✅ Docker containers build successfully
✅ Documentation is updated
✅ Team can navigate easily

