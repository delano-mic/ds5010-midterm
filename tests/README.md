# Test Suite

This directory contains comprehensive unit tests for the `Resource` and `Warehouse` classes.

## Test Files

- **`test_resource.py`** - 14 tests for the Resource class
- **`test_warehouse.py`** - 33 tests for the Warehouse class

## Running the Tests

### Run all tests:
```bash
python -m pytest tests/ -v
```

### Run tests for a specific file:
```bash
python -m pytest tests/test_resource.py -v
python -m pytest tests/test_warehouse.py -v
```

### Run all tests with unittest:
```bash
python -m unittest discover tests/
```

### Run a specific test class:
```bash
python -m pytest tests/test_warehouse.py::TestAddResource -v
```

### Run a specific test method:
```bash
python -m pytest tests/test_warehouse.py::TestAddResource::test_add_single_resource -v
```

### Run with coverage report:
```bash
python -m pytest tests/ --cov=. --cov-report=term-missing
```

## Test Results

**Total: 47 tests pass successfully**

- **Resource tests (14)**: Initialization, inventory reduction, inventory checking
- **Warehouse tests (33)**: 
  - Initialization (2 tests)
  - Adding resources (5 tests)
  - Listing inventory (4 tests)
  - Querying by origin (5 tests)
  - String representation (3 tests)
  - Blend support checking (6 tests)
  - Max batches calculation (9 tests)
  - Integration workflows (2 tests)
