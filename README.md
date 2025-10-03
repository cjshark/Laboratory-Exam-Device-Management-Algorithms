# Operating System Scheduling Algorithms

This repository implements three important operating system scheduling algorithms:
1. First-Come-First-Served (FCFS) Device Scheduling
2. Shortest Seek Time First (SSTF) Disk Scheduling
3. FIFO Page Replacement Algorithm

## Project Structure

```
os-scheduling-algorithms/
├── algorithms/
│   ├── __init__.py
│   ├── fcfs_device.py        # FCFS Device Scheduling
│   ├── sstf_disk.py          # SSTF Disk Scheduling
│   └── fifo_paging.py        # FIFO Page Replacement
├── tests/
│   ├── __init__.py
│   └── test_algorithms.py    # Test cases for all algorithms
├── main.py                   # Main execution and comparison
├── requirements.txt          # Project dependencies
├── README.md                 # This file
└── REPORT.md                 # Performance comparison report
```

## Installation and Setup

1. Clone this repository:
```bash
git clone <repository-url>
cd os-scheduling-algorithms
```

2. Create and activate virtual environment (recommended):
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

3. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Main Program
Run the main program to see all algorithms in action:
```bash
python main.py
```

### Individual Demonstrations
Run individual algorithm demos:
```bash
python demo.py
```
Or run quick demo:
```bash
python demo.py --quick
```

### Testing with pytest
Run all tests:
```bash
pytest tests/ -v
```

Run tests with coverage:
```bash
pytest tests/ --cov=algorithms --cov-report=term-missing
```

Run specific test files:
```bash
pytest tests/test_algorithms.py -v
pytest tests/test_comprehensive.py -v
```

Use the test runner for interactive testing:
```bash
python run_tests.py
```

## Algorithms Implemented

### 1. FCFS Device Scheduling
- Handles device I/O requests in the order they arrive
- Calculates average waiting time
- Simple and fair but may not be optimal

### 2. SSTF Disk Scheduling
- Services disk requests with shortest seek time first
- Minimizes total head movement
- More efficient than FCFS for disk operations

### 3. FIFO Page Replacement
- Replaces the oldest page in memory when a page fault occurs
- Shows step-by-step page table status
- Counts total page faults

## Performance Comparison

See `REPORT.md` for detailed performance analysis and comparison of all three algorithms.

## Author

Created for Operating Systems Lab Exam
Date: October 3, 2025