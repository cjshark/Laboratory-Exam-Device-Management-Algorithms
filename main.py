"""
Main program to demonstrate and compare all three scheduling algorithms

This program runs all algorithms with the same dataset and compares their performance.
"""

import sys
import os
import time
from tabulate import tabulate

# Add algorithms package to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from algorithms.fcfs_device import FCFSDeviceScheduler
from algorithms.sstf_disk import SSTFDiskScheduler
from algorithms.fifo_paging import FIFOPaging


def run_fcfs_comparison():
    """Run FCFS with standardized dataset"""
    print("\n" + "="*100)
    print("TASK 1: FIRST-COME-FIRST-SERVED (FCFS) DEVICE SCHEDULING")
    print("="*100)
    
    scheduler = FCFSDeviceScheduler()
    
    # Standard dataset for comparison
    requests = [
        ('R1', 0, 5),   # arrives at 0, needs 5 time units
        ('R2', 2, 3),   # arrives at 2, needs 3 time units  
        ('R3', 4, 7),   # arrives at 4, needs 7 time units
        ('R4', 6, 2),   # arrives at 6, needs 2 time units
        ('R5', 8, 4),   # arrives at 8, needs 4 time units
    ]
    
    print("Dataset: Device I/O Requests")
    print("Request | Arrival Time | Service Time")
    print("--------|-------------|-------------")
    for req_id, arrival, service in requests:
        print(f"{req_id:>7} | {arrival:>11} | {service:>11}")
        scheduler.add_request(req_id, arrival, service)
    
    results = scheduler.schedule()
    scheduler.display_results(results)
    
    return {
        'algorithm': 'FCFS',
        'metric': 'Average Waiting Time',
        'value': results['average_waiting_time'],
        'total_requests': len(requests),
        'details': results
    }


def run_sstf_comparison():
    """Run SSTF with standardized dataset"""
    print("\n" + "="*100)
    print("TASK 2: SHORTEST SEEK TIME FIRST (SSTF) DISK SCHEDULING")
    print("="*100)
    
    scheduler = SSTFDiskScheduler(initial_head_position=53)
    
    # Standard dataset for comparison
    track_requests = [98, 183, 37, 122, 14, 124, 65, 67]
    
    print("Dataset: Disk Track Requests")
    print(f"Initial Head Position: {scheduler.initial_head_position}")
    print(f"Track Requests: {track_requests}")
    
    for track in track_requests:
        scheduler.add_request(track)
    
    results = scheduler.schedule()
    scheduler.display_results(results)
    
    return {
        'algorithm': 'SSTF',
        'metric': 'Total Head Movement',
        'value': results['total_head_movement'],
        'total_requests': len(track_requests),
        'details': results
    }


def run_fifo_comparison():
    """Run FIFO paging with standardized dataset"""
    print("\n" + "="*100)
    print("TASK 3: FIFO PAGE REPLACEMENT")
    print("="*100)
    
    pager = FIFOPaging(num_frames=4)
    
    # Standard dataset for comparison
    page_requests = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    
    print("Dataset: Page Reference String")
    print(f"Number of Frames: {pager.num_frames}")
    print(f"Page Requests: {page_requests}")
    
    for page in page_requests:
        pager.add_page_request(page)
    
    results = pager.simulate()
    pager.display_results(results)
    
    return {
        'algorithm': 'FIFO Paging',
        'metric': 'Total Page Faults',
        'value': results['page_faults'],
        'total_requests': len(page_requests),
        'details': results
    }


def compare_algorithms():
    """Compare all three algorithms and generate summary"""
    print("\n" + "="*100)
    print("TASK 4: PERFORMANCE COMPARISON")
    print("="*100)
    
    # Run all algorithms
    fcfs_result = run_fcfs_comparison()
    sstf_result = run_sstf_comparison()
    fifo_result = run_fifo_comparison()
    
    # Generate comparison table
    print("\n" + "="*80)
    print("ALGORITHM COMPARISON SUMMARY")
    print("="*80)
    
    comparison_data = [
        ['FCFS Device Scheduling', 'Average Waiting Time', f"{fcfs_result['value']:.2f} time units", fcfs_result['total_requests']],
        ['SSTF Disk Scheduling', 'Total Head Movement', f"{sstf_result['value']} tracks", sstf_result['total_requests']],
        ['FIFO Page Replacement', 'Total Page Faults', f"{fifo_result['value']} faults", fifo_result['total_requests']]
    ]
    
    headers = ['Algorithm', 'Performance Metric', 'Result', 'Total Requests']
    print(tabulate(comparison_data, headers=headers, tablefmt='grid'))
    
    # Additional insights
    print("\n" + "="*80)
    print("ALGORITHM INSIGHTS")
    print("="*80)
    
    print("\n1. FCFS Device Scheduling:")
    print("   - Simple and fair algorithm")
    print("   - May not minimize waiting time")
    print(f"   - Average waiting time: {fcfs_result['value']:.2f} time units")
    print("   - Good for predictable workloads")
    
    print("\n2. SSTF Disk Scheduling:")
    print("   - Minimizes seek time compared to FCFS")
    print(f"   - Total head movement: {sstf_result['value']} tracks")
    print("   - May cause starvation for distant requests")
    print("   - Better performance than FCFS for disk I/O")
    
    print("\n3. FIFO Page Replacement:")
    print("   - Simple implementation")
    print(f"   - Page faults: {fifo_result['value']} out of {fifo_result['total_requests']} requests")
    print(f"   - Hit ratio: {fifo_result['details']['hit_ratio']:.2f}%")
    print("   - May suffer from Belady's anomaly")
    print("   - Not optimal but easy to implement")
    
    return {
        'fcfs': fcfs_result,
        'sstf': sstf_result,
        'fifo': fifo_result
    }


def demonstrate_extended_scenarios():
    """Demonstrate algorithms with additional test scenarios"""
    print("\n" + "="*100)
    print("EXTENDED DEMONSTRATIONS")
    print("="*100)
    
    # Extended FCFS scenario
    print("\nExtended FCFS Scenario - Burst workload:")
    fcfs_ext = FCFSDeviceScheduler()
    burst_requests = [('B1', 0, 2), ('B2', 0, 8), ('B3', 0, 1), ('B4', 0, 6), ('B5', 0, 3)]
    
    for req_id, arrival, service in burst_requests:
        fcfs_ext.add_request(req_id, arrival, service)
    
    fcfs_ext_results = fcfs_ext.schedule()
    print(f"Burst scenario average waiting time: {fcfs_ext_results['average_waiting_time']:.2f}")
    
    # Extended SSTF scenario  
    print("\nExtended SSTF Scenario - Scattered requests:")
    sstf_ext = SSTFDiskScheduler(100)
    scattered_tracks = [50, 150, 25, 175, 75, 125]
    
    for track in scattered_tracks:
        sstf_ext.add_request(track)
    
    sstf_ext_results = sstf_ext.schedule()
    print(f"Scattered requests total movement: {sstf_ext_results['total_head_movement']}")
    
    # Extended FIFO scenario
    print("\nExtended FIFO Scenario - Different frame sizes:")
    for frames in [2, 3, 4]:
        fifo_ext = FIFOPaging(frames)
        test_pages = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
        
        for page in test_pages:
            fifo_ext.add_page_request(page)
        
        fifo_ext_results = fifo_ext.simulate()
        print(f"  {frames} frames: {fifo_ext_results['page_faults']} page faults")


def generate_report_data(results):
    """Generate data for the report"""
    report_data = {
        'timestamp': time.strftime('%Y-%m-%d %H:%M:%S'),
        'algorithms': {
            'fcfs': {
                'name': 'First-Come-First-Served Device Scheduling',
                'metric': 'Average Waiting Time',
                'value': results['fcfs']['value'],
                'unit': 'time units',
                'requests_processed': results['fcfs']['total_requests']
            },
            'sstf': {
                'name': 'Shortest Seek Time First Disk Scheduling', 
                'metric': 'Total Head Movement',
                'value': results['sstf']['value'],
                'unit': 'tracks',
                'requests_processed': results['sstf']['total_requests']
            },
            'fifo': {
                'name': 'FIFO Page Replacement',
                'metric': 'Total Page Faults', 
                'value': results['fifo']['value'],
                'unit': 'page faults',
                'requests_processed': results['fifo']['total_requests'],
                'hit_ratio': results['fifo']['details']['hit_ratio']
            }
        }
    }
    return report_data


def main():
    """Main execution function"""
    print("="*100)
    print("OPERATING SYSTEM SCHEDULING ALGORITHMS DEMONSTRATION")
    print("Lab Exam - October 3, 2025")
    print("="*100)
    print("\nThis program demonstrates three important OS scheduling algorithms:")
    print("1. FCFS Device Scheduling")
    print("2. SSTF Disk Scheduling") 
    print("3. FIFO Page Replacement")
    print("\nEach algorithm will be run with standardized datasets for comparison.")
    
    try:
        # Run comparison of all algorithms
        results = compare_algorithms()
        
        # Generate report data
        report_data = generate_report_data(results)
        
        # Show extended demonstrations
        demonstrate_extended_scenarios()
        
        print("\n" + "="*100)
        print("EXECUTION COMPLETED SUCCESSFULLY")
        print("="*100)
        print("All algorithms have been demonstrated and compared.")
        print("See REPORT.md for detailed analysis and conclusions.")
        
        return report_data
        
    except Exception as e:
        print(f"\nError during execution: {e}")
        return None


if __name__ == "__main__":
    main()