"""
Shortest Seek Time First (SSTF) Disk Scheduling Algorithm

This module implements SSTF disk scheduling which services the request
with the shortest seek time from the current head position.
"""

class SSTFDiskScheduler:
    def __init__(self, initial_head_position=0):
        self.initial_head_position = initial_head_position
        self.requests = []
        self.service_order = []
        self.head_movements = []
        self.total_head_movement = 0
    
    def add_request(self, track_number):
        """
        Add a disk request to the queue
        
        Args:
            track_number: Track number requested
        """
        self.requests.append(track_number)
    
    def calculate_seek_time(self, current_position, target_position):
        """
        Calculate seek time (distance) between two positions
        """
        return abs(target_position - current_position)
    
    def schedule(self):
        """
        Schedule all requests using SSTF algorithm
        
        Returns:
            dict: Contains service order, head movements, and total movement
        """
        if not self.requests:
            return {
                'service_order': [],
                'head_movements': [],
                'total_head_movement': 0
            }
        
        # Copy requests list to avoid modifying original
        pending_requests = self.requests.copy()
        current_head = self.initial_head_position
        
        self.service_order = []
        self.head_movements = []
        self.total_head_movement = 0
        
        print(f"\nStarting SSTF scheduling from head position: {current_head}")
        print(f"Pending requests: {sorted(pending_requests)}")
        
        while pending_requests:
            # Find request with shortest seek time from current position
            min_seek_time = float('inf')
            next_request = None
            next_index = -1
            
            for i, request in enumerate(pending_requests):
                seek_time = self.calculate_seek_time(current_head, request)
                if seek_time < min_seek_time:
                    min_seek_time = seek_time
                    next_request = request
                    next_index = i
            
            # Service the selected request
            self.service_order.append(next_request)
            self.head_movements.append(min_seek_time)
            self.total_head_movement += min_seek_time
            
            print(f"Head at {current_head} -> Service {next_request} (movement: {min_seek_time})")
            
            # Update head position and remove serviced request
            current_head = next_request
            pending_requests.pop(next_index)
        
        return {
            'service_order': self.service_order,
            'head_movements': self.head_movements,
            'total_head_movement': self.total_head_movement,
            'average_seek_time': self.total_head_movement / len(self.service_order) if self.service_order else 0
        }
    
    def display_results(self, results):
        """
        Display the scheduling results in a formatted table
        """
        print("\n" + "="*80)
        print("SSTF DISK SCHEDULING RESULTS")
        print("="*80)
        
        print(f"Initial Head Position: {self.initial_head_position}")
        print(f"Original Requests: {sorted(self.requests)}")
        print("\nService Sequence:")
        print(f"{'Step':<6} {'From':<8} {'To':<8} {'Movement':<10} {'Cumulative':<12}")
        print("-" * 50)
        
        current_pos = self.initial_head_position
        cumulative_movement = 0
        
        for i, (track, movement) in enumerate(zip(results['service_order'], results['head_movements'])):
            cumulative_movement += movement
            print(f"{i+1:<6} {current_pos:<8} {track:<8} {movement:<10} {cumulative_movement:<12}")
            current_pos = track
        
        print("-" * 50)
        print(f"Total Head Movement: {results['total_head_movement']}")
        print(f"Average Seek Time: {results['average_seek_time']:.2f}")
        print(f"Number of Requests: {len(results['service_order'])}")
        print("="*80)
    
    def clear_requests(self):
        """Clear all requests for a new simulation"""
        self.requests = []
        self.service_order = []
        self.head_movements = []
        self.total_head_movement = 0


def demonstrate_sstf():
    """
    Demonstrate SSTF scheduling with sample data
    """
    # Initialize scheduler with head at position 50
    scheduler = SSTFDiskScheduler(initial_head_position=50)
    
    # Add sample disk requests
    sample_requests = [98, 183, 37, 122, 14, 124, 65, 67]
    
    print("Adding requests to SSTF scheduler:")
    for request in sample_requests:
        scheduler.add_request(request)
        print(f"Track {request}")
    
    # Schedule and display results
    results = scheduler.schedule()
    scheduler.display_results(results)
    
    return results


def compare_with_fcfs():
    """
    Compare SSTF with FCFS for the same requests
    """
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    initial_head = 50
    
    print("\n" + "="*60)
    print("COMPARISON: SSTF vs FCFS")
    print("="*60)
    
    # FCFS simulation
    fcfs_head = initial_head
    fcfs_movement = 0
    fcfs_sequence = []
    
    print(f"\nFCFS Order (serves in arrival order):")
    for i, request in enumerate(requests):
        movement = abs(request - fcfs_head)
        fcfs_movement += movement
        fcfs_sequence.append((fcfs_head, request, movement))
        print(f"Step {i+1}: {fcfs_head} -> {request} (movement: {movement})")
        fcfs_head = request
    
    # SSTF simulation
    sstf_scheduler = SSTFDiskScheduler(initial_head)
    for request in requests:
        sstf_scheduler.add_request(request)
    
    sstf_results = sstf_scheduler.schedule()
    
    print(f"\nComparison Summary:")
    print(f"FCFS Total Head Movement: {fcfs_movement}")
    print(f"SSTF Total Head Movement: {sstf_results['total_head_movement']}")
    print(f"Improvement: {fcfs_movement - sstf_results['total_head_movement']} units")
    print(f"Percentage Better: {((fcfs_movement - sstf_results['total_head_movement'])/fcfs_movement)*100:.1f}%")


if __name__ == "__main__":
    demonstrate_sstf()
    compare_with_fcfs()