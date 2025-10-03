"""
Test runner script for OS scheduling algorithms
Provides easy access to run different types of tests
"""

import subprocess
import sys
import os

def get_python_path():
    """Get the correct Python executable path"""
    return "C:/Users/NEW PC/OneDrive/Desktop/New folder/Labexam/.venv/Scripts/python.exe"

def run_command(cmd, description):
    """Run a command and display results"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"Command: {' '.join(cmd)}")
    print('='*60)
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        
        if result.stdout:
            print("STDOUT:")
            print(result.stdout)
        
        if result.stderr:
            print("STDERR:")
            print(result.stderr)
        
        if result.returncode == 0:
            print(f"✅ SUCCESS: {description}")
        else:
            print(f"❌ FAILED: {description} (exit code: {result.returncode})")
            
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ ERROR running command: {e}")
        return False

def main():
    """Main test runner"""
    python_exe = get_python_path()
    
    print("🧪 OS SCHEDULING ALGORITHMS - TEST RUNNER")
    print("="*60)
    
    tests = [
        ([python_exe, "-m", "pytest", "tests/", "-v"], "All Tests (Verbose)"),
        ([python_exe, "-m", "pytest", "tests/", "--cov=algorithms"], "Tests with Coverage"),
        ([python_exe, "-m", "pytest", "tests/test_algorithms.py", "-v"], "Basic Algorithm Tests"),
        ([python_exe, "-m", "pytest", "tests/test_comprehensive.py", "-v"], "Comprehensive Tests"),
        ([python_exe, "tests/test_algorithms.py"], "Manual Test Execution"),
    ]
    
    print("Available test options:")
    for i, (_, description) in enumerate(tests, 1):
        print(f"{i}. {description}")
    print("0. Exit")
    
    while True:
        try:
            choice = input(f"\nEnter choice (0-{len(tests)}): ").strip()
            
            if choice == "0":
                print("Exiting test runner...")
                break
            
            choice_idx = int(choice) - 1
            if 0 <= choice_idx < len(tests):
                cmd, description = tests[choice_idx]
                success = run_command(cmd, description)
                
                if not success:
                    cont = input("\nTest failed. Continue? (y/n): ").lower()
                    if cont != 'y':
                        break
            else:
                print(f"❌ Invalid choice. Please enter 0-{len(tests)}")
                
        except ValueError:
            print("❌ Please enter a valid number")
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break

if __name__ == "__main__":
    main()