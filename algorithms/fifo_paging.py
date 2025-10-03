"""
FIFO (First-In-First-Out) Page Replacement Algorithm

This module implements FIFO page replacement for virtual memory management.
It replaces the oldest page in memory when a page fault occurs.
"""

from collections import deque

class FIFOPaging:
    def __init__(self, num_frames):
        self.num_frames = num_frames
        self.frames = []  # Current pages in memory
        self.page_requests = []
        self.page_faults = 0
        self.page_hits = 0
        self.execution_log = []
    
    def add_page_request(self, page):
        """
        Add a page request to the sequence
        
        Args:
            page: Page number requested
        """
        self.page_requests.append(page)
    
    def simulate(self):
        """
        Simulate FIFO page replacement algorithm
        
        Returns:
            dict: Contains execution log, statistics, and final state
        """
        if not self.page_requests:
            return {
                'execution_log': [],
                'page_faults': 0,
                'page_hits': 0,
                'hit_ratio': 0
            }
        
        self.frames = []
        self.page_faults = 0
        self.page_hits = 0
        self.execution_log = []
        
        print(f"\nSimulating FIFO Page Replacement with {self.num_frames} frames")
        print(f"Page sequence: {self.page_requests}")
        print("\nExecution Log:")
        print(f"{'Step':<5} {'Page':<5} {'Action':<10} {'Frames State':<30} {'Faults':<7}")
        print("-" * 65)
        
        for step, page in enumerate(self.page_requests, 1):
            # Check if page is already in frames (page hit)
            if page in self.frames:
                self.page_hits += 1
                action = "HIT"
            else:
                # Page fault occurred
                self.page_faults += 1
                action = "FAULT"
                
                if len(self.frames) < self.num_frames:
                    # There's space available, just add the page
                    self.frames.append(page)
                else:
                    # No space available, remove oldest page (FIFO)
                    oldest_page = self.frames.pop(0)  # Remove first (oldest) page
                    self.frames.append(page)  # Add new page at the end
                    action = f"FAULT (removed {oldest_page})"
            
            # Record current state
            frames_state = self.frames.copy()
            self.execution_log.append({
                'step': step,
                'page': page,
                'action': action,
                'frames_state': frames_state.copy(),
                'page_faults_so_far': self.page_faults
            })
            
            # Display current step
            frames_display = str(frames_state) if frames_state else "[]"
            print(f"{step:<5} {page:<5} {action:<10} {frames_display:<30} {self.page_faults:<7}")
        
        hit_ratio = (self.page_hits / len(self.page_requests)) * 100 if self.page_requests else 0
        
        return {
            'execution_log': self.execution_log,
            'page_faults': self.page_faults,
            'page_hits': self.page_hits,
            'hit_ratio': hit_ratio,
            'final_frames': self.frames
        }
    
    def display_results(self, results):
        """
        Display the simulation results in a formatted summary
        """
        print("\n" + "="*80)
        print("FIFO PAGE REPLACEMENT RESULTS")
        print("="*80)
        
        print(f"Number of Frames: {self.num_frames}")
        print(f"Total Page Requests: {len(self.page_requests)}")
        print(f"Page Sequence: {self.page_requests}")
        
        print(f"\nStatistics:")
        print(f"  Total Page Faults: {results['page_faults']}")
        print(f"  Total Page Hits: {results['page_hits']}")
        print(f"  Hit Ratio: {results['hit_ratio']:.2f}%")
        print(f"  Fault Ratio: {100 - results['hit_ratio']:.2f}%")
        
        print(f"\nFinal Memory State:")
        print(f"  Frames: {results['final_frames']}")
        
        # Show step-by-step page table status
        print(f"\nStep-by-Step Page Table Status:")
        print(f"{'Step':<5} {'Page':<5} {'Frame 1':<8} {'Frame 2':<8} {'Frame 3':<8} {'Frame 4':<8} {'Status':<15}")
        print("-" * 70)
        
        for log_entry in results['execution_log']:
            step = log_entry['step']
            page = log_entry['page']
            frames = log_entry['frames_state']
            action = log_entry['action']
            
            # Pad frames list to show all frame positions
            padded_frames = frames + ['-'] * (self.num_frames - len(frames))
            
            frame_cols = [str(padded_frames[i]) if i < len(padded_frames) else '-' 
                         for i in range(min(4, self.num_frames))]  # Show up to 4 frames
            
            status = "Hit" if "HIT" in action else "Fault"
            
            print(f"{step:<5} {page:<5} {frame_cols[0]:<8} "
                  f"{frame_cols[1] if len(frame_cols) > 1 else '-':<8} "
                  f"{frame_cols[2] if len(frame_cols) > 2 else '-':<8} "
                  f"{frame_cols[3] if len(frame_cols) > 3 else '-':<8} {status:<15}")
        
        print("="*80)
    
    def clear_simulation(self):
        """Clear current simulation data"""
        self.frames = []
        self.page_requests = []
        self.page_faults = 0
        self.page_hits = 0
        self.execution_log = []


def demonstrate_fifo():
    """
    Demonstrate FIFO page replacement with sample data
    """
    # Test with 3 frames
    pager = FIFOPaging(num_frames=3)
    
    # Add sample page requests
    sample_pages = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1]
    
    print("Adding page requests to FIFO pager:")
    print(f"Page sequence: {sample_pages}")
    
    for page in sample_pages:
        pager.add_page_request(page)
    
    # Simulate and display results
    results = pager.simulate()
    pager.display_results(results)
    
    return results


def test_different_frame_sizes():
    """
    Test FIFO with different numbers of frames to show Belady's anomaly
    """
    page_sequence = [1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5]
    
    print("\n" + "="*60)
    print("TESTING DIFFERENT FRAME SIZES")
    print("="*60)
    print(f"Page sequence: {page_sequence}")
    
    for frames in [3, 4, 5]:
        pager = FIFOPaging(num_frames=frames)
        
        for page in page_sequence:
            pager.add_page_request(page)
        
        results = pager.simulate()
        
        print(f"\nWith {frames} frames:")
        print(f"  Page Faults: {results['page_faults']}")
        print(f"  Hit Ratio: {results['hit_ratio']:.2f}%")


if __name__ == "__main__":
    demonstrate_fifo()
    test_different_frame_sizes()