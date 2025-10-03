"""
First-Come-First-Served (FCFS) Device Scheduling Algorithm

This module implements FCFS device scheduling which processes I/O requests
in the order they arrive (FIFO order).
"""

class FCFSDeviceScheduler:
    def __init__(self):
        self.requests = []
        self.service_order = []
        self.waiting_times = []
    
    def add_request(self, request_id, arrival_time, service_time):
        """
        Add a device I/O request to the queue
        
        Args:
            request_id: Unique identifier for the request
            arrival_time: Time when request arrives
            service_time: Time required to service the request
        """
        self.requests.append({
            'id': request_id,
            'arrival_time': arrival_time,
            'service_time': service_time
        })
    
    def schedule(self):
        """
        Schedule all requests using FCFS algorithm
        
        Returns:
            dict: Contains service order, waiting times, and average waiting time
        """
        if not self.requests:
            return {
                'service_order': [],
                'waiting_times': [],
                'average_waiting_time': 0
            }
        
        # Sort requests by arrival time (FCFS)
        sorted_requests = sorted(self.requests, key=lambda x: x['arrival_time'])
        
        current_time = 0
        self.service_order = []
        self.waiting_times = []
        
        for request in sorted_requests:
            # If device is idle, start immediately when request arrives
            if current_time < request['arrival_time']:
                current_time = request['arrival_time']
            
            # Calculate waiting time (time from arrival to start of service)
            waiting_time = current_time - request['arrival_time']
            
            # Record service order and waiting time
            self.service_order.append({
                'id': request['id'],
                'start_time': current_time,
                'waiting_time': waiting_time,
                'completion_time': current_time + request['service_time']
            })
            
            self.waiting_times.append(waiting_time)
            
            # Update current time (when this request finishes)
            current_time += request['service_time']
        
        # Calculate average waiting time
        avg_waiting_time = sum(self.waiting_times) / len(self.waiting_times)
        
        return {
            'service_order': self.service_order,
            'waiting_times': self.waiting_times,
            'average_waiting_time': avg_waiting_time
        }
    
    def display_results(self, results):
        """
        Display the scheduling results in a formatted table
        """
        print("\n" + "="*80)
        print("FCFS DEVICE SCHEDULING RESULTS")
        print("="*80)
        
        print(f"{'Request ID':<12} {'Arrival':<10} {'Start':<10} {'Completion':<12} {'Waiting Time':<12}")
        print("-" * 80)
        
        for i, service in enumerate(results['service_order']):
            original_request = next(r for r in self.requests if r['id'] == service['id'])
            print(f"{service['id']:<12} {original_request['arrival_time']:<10} "
                  f"{service['start_time']:<10} {service['completion_time']:<12} "
                  f"{service['waiting_time']:<12}")
        
        print("-" * 80)
        print(f"Average Waiting Time: {results['average_waiting_time']:.2f}")
        print(f"Total Requests Processed: {len(results['service_order'])}")
        print("="*80)
    
    def clear_requests(self):
        """Clear all requests for a new simulation"""
        self.requests = []
        self.service_order = []
        self.waiting_times = []


def demonstrate_fcfs():
    """
    Demonstrate FCFS scheduling with sample data
    """
    scheduler = FCFSDeviceScheduler()
    
    # Add sample requests (id, arrival_time, service_time)
    sample_requests = [
        ('R1', 0, 3),
        ('R2', 1, 6),
        ('R3', 2, 4),
        ('R4', 3, 5),
        ('R5', 4, 2)
    ]
    
    print("Adding requests to FCFS scheduler:")
    for req_id, arrival, service in sample_requests:
        scheduler.add_request(req_id, arrival, service)
        print(f"Request {req_id}: arrives at {arrival}, needs {service} time units")
    
    # Schedule and display results
    results = scheduler.schedule()
    scheduler.display_results(results)
    
    return results


if __name__ == "__main__":
    demonstrate_fcfs()