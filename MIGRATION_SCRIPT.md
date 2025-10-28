# Directory Restructuring Migration Script

## Automated Migration

Run these commands sequentially:

```bash
#!/bin/bash

# Backup current structure
cp -r . ../fantasy-mma-backup

# Create new structure
mkdir -p 01_backend_services/{api_service/{application/{routes,middleware},domain/{entities,use_cases},infrastructure/{database,caching,monitoring},tests/{unit,integration,fixtures}},data_collection_service/{scrapers,orchestrators,validators,transformers,tests/{unit,integration}},shared_infrastructure/{database/{models,migrations},caching,messaging}}
mkdir -p 02_user_interface_frontend/{public/src,src/{application/{routing,state_management},presentation/{pages,components},data_access,styling/{themes}},build,tests/{unit,e2e}}
mkdir -p 03_infrastructure_as_code/{containerization/{dockerfiles},continuous_integration/{github_actions},configuration_management/{environment_templates,deployment_scripts}}
mkdir -p 04_database_design/{schema_definitions,migrations/alembic/{versions},seed_data}
mkdir -p 05_testing_framework/{unit_tests/{backend_unit,frontend_unit},integration_tests/{api_integration,database_integration},end_to_end_tests/{user_workflows,smoke_tests},test_infrastructure/{fixtures,mocks,helpers}}
mkdir -p 06_documentation/{architecture_documentation,api_documentation,operational_runbooks,user_documentation}
mkdir -p 07_scripts_and_utilities/{development_tools,maintenance_scripts,migration_tools}

# Move files (add actual moves here)
echo "Structure created. Manual file migration required."

# Update .gitignore
echo "03_infrastructure_as_code/containerization/" >> .gitignore
echo "07_scripts_and_utilities/" >> .gitignore

echo "Migration structure prepared."
```

## Manual Migration Checklist

### Backend Services
- [ ] Move API routes to `api_service/application/routes/`
- [ ] Move services to `api_service/domain/use_cases/`
- [ ] Move models to `shared_infrastructure/database/models/`
- [ ] Move scrapers to `data_collection_service/scrapers/`
- [ ] Move Celery tasks to `data_collection_service/orchestrators/`

### Frontend
- [ ] Move React app to `02_user_interface_frontend/src/`
- [ ] Update import paths
- [ ] Update build configuration
- [ ] Test build process

### Infrastructure
- [ ] Move Dockerfiles to `containerization/dockerfiles/`
- [ ] Move GitHub Actions to `continuous_integration/github_actions/`
- [ ] Update docker-compose.yml paths

### Database
- [ ] Move migrations to `database_design/migrations/`
- [ ] Update Alembic config paths
- [ ] Create schema documentation

### Testing
- [ ] Organize tests by type
- [ ] Update test imports
- [ ] Verify all tests pass

### Documentation
- [ ] Move docs to appropriate folders
- [ ] Update cross-references
- [ ] Create index files

## Validation

After migration, verify:

```bash
# Run all tests
pytest 05_testing_framework/

# Build Docker images
docker-compose build

# Start services
docker-compose up

# Run frontend
cd 02_user_interface_frontend && npm run dev

# Verify imports
grep -r "from src\." 01_backend_services/
```

## Documentation Updates

Update these files after migration:

1. README.md - Update paths
2. ARCHITECTURE.md - Update structure
3. All import statements
4. Dockerfile build contexts
5. CI/CD pipeline paths

