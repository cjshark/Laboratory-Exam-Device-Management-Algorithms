"""
Individual Algorithm Demonstrations

This script demonstrates each algorithm individually with detailed explanations.
Run this to see each algorithm in action separately.
"""

import sys
import os

# Add algorithms package to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from algorithms.fcfs_device import demonstrate_fcfs
from algorithms.sstf_disk import demonstrate_sstf, compare_with_fcfs  
from algorithms.fifo_paging import demonstrate_fifo, test_different_frame_sizes


def menu():
    """Display menu and handle user choice"""
    while True:
        print("\n" + "="*60)
        print("OPERATING SYSTEM SCHEDULING ALGORITHMS")
        print("Individual Algorithm Demonstrations")
        print("="*60)
        print("1. FCFS Device Scheduling")
        print("2. SSTF Disk Scheduling") 
        print("3. FIFO Page Replacement")
        print("4. SSTF vs FCFS Comparison")
        print("5. FIFO with Different Frame Sizes")
        print("6. Run All Demonstrations")
        print("0. Exit")
        print("-"*60)
        
        try:
            choice = input("Enter your choice (0-6): ").strip()
            
            if choice == '0':
                print("Thank you for using the OS Scheduling Algorithms demo!")
                break
            elif choice == '1':
                print("\n🔧 FCFS DEVICE SCHEDULING DEMONSTRATION")
                demonstrate_fcfs()
            elif choice == '2':
                print("\n💿 SSTF DISK SCHEDULING DEMONSTRATION")
                demonstrate_sstf()
            elif choice == '3':
                print("\n📄 FIFO PAGE REPLACEMENT DEMONSTRATION")
                demonstrate_fifo()
            elif choice == '4':
                print("\n⚖️ SSTF vs FCFS COMPARISON")
                compare_with_fcfs()
            elif choice == '5':
                print("\n🔍 FIFO WITH DIFFERENT FRAME SIZES")
                test_different_frame_sizes()
            elif choice == '6':
                print("\n🎯 RUNNING ALL DEMONSTRATIONS")
                print("\n🔧 FCFS DEVICE SCHEDULING:")
                demonstrate_fcfs()
                print("\n💿 SSTF DISK SCHEDULING:")
                demonstrate_sstf()
                print("\n📄 FIFO PAGE REPLACEMENT:")
                demonstrate_fifo()
                print("\n⚖️ ALGORITHM COMPARISONS:")
                compare_with_fcfs()
                test_different_frame_sizes()
            else:
                print("❌ Invalid choice! Please enter a number between 0-6.")
                
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")
            print("Please try again.")


def quick_demo():
    """Quick demonstration of all algorithms without menu"""
    print("="*80)
    print("QUICK DEMONSTRATION OF ALL ALGORITHMS")
    print("="*80)
    
    print("\n1️⃣ FCFS Device Scheduling:")
    demonstrate_fcfs()
    
    print("\n2️⃣ SSTF Disk Scheduling:")
    demonstrate_sstf()
    
    print("\n3️⃣ FIFO Page Replacement:")
    demonstrate_fifo()
    
    print("\n🎯 All demonstrations completed successfully!")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--quick":
        quick_demo()
    else:
        menu()