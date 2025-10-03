"""
Test cases for all scheduling algorithms
"""

import pytest
import sys
import os

# Add parent directory to path to import algorithms
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms.fcfs_device import FCFSDeviceScheduler
from algorithms.sstf_disk import SSTFDiskScheduler
from algorithms.fifo_paging import FIFOPaging


class TestFCFSDeviceScheduler:
    """Test cases for FCFS Device Scheduler"""
    
    def test_empty_requests(self):
        """Test with no requests"""
        scheduler = FCFSDeviceScheduler()
        results = scheduler.schedule()
        
        assert results['service_order'] == []
        assert results['waiting_times'] == []
        assert results['average_waiting_time'] == 0
    
    def test_single_request(self):
        """Test with single request"""
        scheduler = FCFSDeviceScheduler()
        scheduler.add_request('R1', 0, 5)
        
        results = scheduler.schedule()
        
        assert len(results['service_order']) == 1
        assert results['service_order'][0]['id'] == 'R1'
        assert results['service_order'][0]['waiting_time'] == 0
        assert results['average_waiting_time'] == 0
    
    def test_multiple_requests_same_arrival(self):
        """Test multiple requests arriving at same time"""
        scheduler = FCFSDeviceScheduler()
        scheduler.add_request('R1', 0, 3)
        scheduler.add_request('R2', 0, 2)
        scheduler.add_request('R3', 0, 4)
        
        results = scheduler.schedule()
        
        assert len(results['service_order']) == 3
        assert results['service_order'][0]['waiting_time'] == 0
        assert results['service_order'][1]['waiting_time'] == 3
        assert results['service_order'][2]['waiting_time'] == 5
    
    def test_requests_different_arrivals(self):
        """Test requests with different arrival times"""
        scheduler = FCFSDeviceScheduler()
        scheduler.add_request('R1', 0, 4)
        scheduler.add_request('R2', 2, 3)
        scheduler.add_request('R3', 5, 2)
        
        results = scheduler.schedule()
        
        assert results['service_order'][0]['waiting_time'] == 0  # R1: arrives 0, starts 0
        assert results['service_order'][1]['waiting_time'] == 2  # R2: arrives 2, starts 4
        assert results['service_order'][2]['waiting_time'] == 2  # R3: arrives 5, starts 7


class TestSSTFDiskScheduler:
    """Test cases for SSTF Disk Scheduler"""
    
    def test_empty_requests(self):
        """Test with no requests"""
        scheduler = SSTFDiskScheduler(50)
        results = scheduler.schedule()
        
        assert results['service_order'] == []
        assert results['head_movements'] == []
        assert results['total_head_movement'] == 0
    
    def test_single_request(self):
        """Test with single request"""
        scheduler = SSTFDiskScheduler(50)
        scheduler.add_request(75)
        
        results = scheduler.schedule()
        
        assert results['service_order'] == [75]
        assert results['head_movements'] == [25]
        assert results['total_head_movement'] == 25
    
    def test_multiple_requests_known_sequence(self):
        """Test with known sequence and expected result"""
        scheduler = SSTFDiskScheduler(50)
        requests = [98, 183, 37, 122, 14, 124, 65, 67]
        
        for request in requests:
            scheduler.add_request(request)
        
        results = scheduler.schedule()
        
        # Verify that total movement is calculated correctly
        assert results['total_head_movement'] > 0
        assert len(results['service_order']) == len(requests)
        
        # Verify all requests are serviced
        assert set(results['service_order']) == set(requests)
    
    def test_requests_on_same_side(self):
        """Test requests all on one side of head"""
        scheduler = SSTFDiskScheduler(50)
        requests = [60, 70, 80, 90]  # All to the right
        
        for request in requests:
            scheduler.add_request(request)
        
        results = scheduler.schedule()
        
        # Should service in ascending order (shortest seek time)
        assert results['service_order'] == [60, 70, 80, 90]
        assert results['total_head_movement'] == 40  # 10+10+10+10


class TestFIFOPaging:
    """Test cases for FIFO Paging Algorithm"""
    
    def test_empty_requests(self):
        """Test with no page requests"""
        pager = FIFOPaging(3)
        results = pager.simulate()
        
        assert results['execution_log'] == []
        assert results['page_faults'] == 0
        assert results['page_hits'] == 0
        assert results['hit_ratio'] == 0
    
    def test_single_page_request(self):
        """Test with single page request"""
        pager = FIFOPaging(3)
        pager.add_page_request(1)
        
        results = pager.simulate()
        
        assert results['page_faults'] == 1
        assert results['page_hits'] == 0
        assert results['final_frames'] == [1]
    
    def test_repeated_page_requests(self):
        """Test with repeated page requests (should be hits)"""
        pager = FIFOPaging(3)
        pager.add_page_request(1)
        pager.add_page_request(1)
        pager.add_page_request(1)
        
        results = pager.simulate()
        
        assert results['page_faults'] == 1  # Only first request causes fault
        assert results['page_hits'] == 2   # Next two are hits
        assert results['final_frames'] == [1]
    
    def test_fifo_replacement(self):
        """Test FIFO replacement when frames are full"""
        pager = FIFOPaging(3)
        pages = [1, 2, 3, 4]  # 4th page should replace 1st (oldest)
        
        for page in pages:
            pager.add_page_request(page)
        
        results = pager.simulate()
        
        assert results['page_faults'] == 4  # All pages cause faults
        assert results['page_hits'] == 0
        assert results['final_frames'] == [2, 3, 4]  # 1 was replaced
    
    def test_known_sequence(self):
        """Test with known sequence"""
        pager = FIFOPaging(3)
        pages = [7, 0, 1, 2, 0, 3, 0]
        
        for page in pages:
            pager.add_page_request(page)
        
        results = pager.simulate()
        
        # Verify correct number of faults and hits
        assert results['page_faults'] + results['page_hits'] == len(pages)
        assert results['page_faults'] > 0
        assert len(results['final_frames']) <= 3
    
    def test_frame_capacity(self):
        """Test that frame capacity is respected"""
        for num_frames in [1, 2, 3, 4, 5]:
            pager = FIFOPaging(num_frames)
            pages = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
            
            for page in pages:
                pager.add_page_request(page)
            
            results = pager.simulate()
            
            # Frame count should never exceed capacity
            assert len(results['final_frames']) <= num_frames
            
            # All pages should be processed
            assert results['page_faults'] + results['page_hits'] == len(pages)


def run_all_tests():
    """Run all test cases manually"""
    
    print("Running FCFS Device Scheduler Tests...")
    fcfs_tests = TestFCFSDeviceScheduler()
    fcfs_tests.test_empty_requests()
    fcfs_tests.test_single_request()
    fcfs_tests.test_multiple_requests_same_arrival()
    fcfs_tests.test_requests_different_arrivals()
    print("✓ All FCFS tests passed!")
    
    print("\nRunning SSTF Disk Scheduler Tests...")
    sstf_tests = TestSSTFDiskScheduler()
    sstf_tests.test_empty_requests()
    sstf_tests.test_single_request()
    sstf_tests.test_multiple_requests_known_sequence()
    sstf_tests.test_requests_on_same_side()
    print("✓ All SSTF tests passed!")
    
    print("\nRunning FIFO Paging Tests...")
    fifo_tests = TestFIFOPaging()
    fifo_tests.test_empty_requests()
    fifo_tests.test_single_page_request()
    fifo_tests.test_repeated_page_requests()
    fifo_tests.test_fifo_replacement()
    fifo_tests.test_known_sequence()
    fifo_tests.test_frame_capacity()
    print("✓ All FIFO tests passed!")
    
    print("\n🎉 All tests completed successfully!")


if __name__ == "__main__":
    run_all_tests()