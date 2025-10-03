"""
Comprehensive pytest test suite for all scheduling algorithms
Run with: pytest tests/test_comprehensive.py -v
"""

import pytest
import sys
import os

# Add parent directory to path to import algorithms
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from algorithms.fcfs_device import FCFSDeviceScheduler
from algorithms.sstf_disk import SSTFDiskScheduler
from algorithms.fifo_paging import FIFOPaging


class TestFCFSDeviceSchedulerComprehensive:
    """Comprehensive test cases for FCFS Device Scheduler"""
    
    @pytest.fixture
    def scheduler(self):
        """Create a fresh scheduler for each test"""
        return FCFSDeviceScheduler()
    
    def test_empty_requests(self, scheduler):
        """Test with no requests"""
        results = scheduler.schedule()
        
        assert results['service_order'] == []
        assert results['waiting_times'] == []
        assert results['average_waiting_time'] == 0
    
    def test_single_request(self, scheduler):
        """Test with single request"""
        scheduler.add_request('R1', 0, 5)
        
        results = scheduler.schedule()
        
        assert len(results['service_order']) == 1
        assert results['service_order'][0]['id'] == 'R1'
        assert results['service_order'][0]['waiting_time'] == 0
        assert results['average_waiting_time'] == 0
    
    def test_multiple_requests_same_arrival(self, scheduler):
        """Test multiple requests arriving at same time"""
        scheduler.add_request('R1', 0, 3)
        scheduler.add_request('R2', 0, 2)
        scheduler.add_request('R3', 0, 4)
        
        results = scheduler.schedule()
        
        assert len(results['service_order']) == 3
        assert results['service_order'][0]['waiting_time'] == 0
        assert results['service_order'][1]['waiting_time'] == 3
        assert results['service_order'][2]['waiting_time'] == 5
    
    def test_requests_different_arrivals(self, scheduler):
        """Test requests with different arrival times"""
        scheduler.add_request('R1', 0, 4)
        scheduler.add_request('R2', 2, 3)
        scheduler.add_request('R3', 5, 2)
        
        results = scheduler.schedule()
        
        assert results['service_order'][0]['waiting_time'] == 0  # R1: arrives 0, starts 0
        assert results['service_order'][1]['waiting_time'] == 2  # R2: arrives 2, starts 4
        assert results['service_order'][2]['waiting_time'] == 2  # R3: arrives 5, starts 7
    
    @pytest.mark.parametrize("requests,expected_avg", [
        ([('R1', 0, 1)], 0.0),
        ([('R1', 0, 2), ('R2', 1, 2)], 0.5),
        ([('R1', 0, 3), ('R2', 0, 3), ('R3', 0, 3)], 3.0),
    ])
    def test_average_waiting_time_calculations(self, scheduler, requests, expected_avg):
        """Test various scenarios for average waiting time"""
        for req_id, arrival, service in requests:
            scheduler.add_request(req_id, arrival, service)
        
        results = scheduler.schedule()
        assert abs(results['average_waiting_time'] - expected_avg) < 0.001
    
    def test_clear_requests(self, scheduler):
        """Test clearing requests functionality"""
        scheduler.add_request('R1', 0, 5)
        scheduler.clear_requests()
        
        results = scheduler.schedule()
        assert results['service_order'] == []
        assert len(scheduler.requests) == 0


class TestSSTFDiskSchedulerComprehensive:
    """Comprehensive test cases for SSTF Disk Scheduler"""
    
    @pytest.fixture
    def scheduler(self):
        """Create a fresh scheduler for each test"""
        return SSTFDiskScheduler(50)
    
    def test_empty_requests(self, scheduler):
        """Test with no requests"""
        results = scheduler.schedule()
        
        assert results['service_order'] == []
        assert results['head_movements'] == []
        assert results['total_head_movement'] == 0
    
    def test_single_request(self, scheduler):
        """Test with single request"""
        scheduler.add_request(75)
        
        results = scheduler.schedule()
        
        assert results['service_order'] == [75]
        assert results['head_movements'] == [25]
        assert results['total_head_movement'] == 25
    
    @pytest.mark.parametrize("initial_pos,requests,expected_total", [
        (50, [60], 10),
        (50, [40], 10),
        (50, [60, 70], 20),  # 50->60 (10) + 60->70 (10) = 20
        (0, [10, 20, 30], 30),  # 0->10 (10) + 10->20 (10) + 20->30 (10) = 30
    ])
    def test_head_movement_calculations(self, initial_pos, requests, expected_total):
        """Test head movement calculations for various scenarios"""
        scheduler = SSTFDiskScheduler(initial_pos)
        
        for request in requests:
            scheduler.add_request(request)
        
        results = scheduler.schedule()
        assert results['total_head_movement'] == expected_total
    
    def test_sstf_ordering(self):
        """Test that SSTF chooses shortest seek time first"""
        scheduler = SSTFDiskScheduler(50)
        requests = [40, 60, 30, 70]  # Mixed distances from 50
        
        for request in requests:
            scheduler.add_request(request)
        
        results = scheduler.schedule()
        
        # Should service 40 first (closest to 50), then either 30 or 60
        assert results['service_order'][0] == 40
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
    
    def test_average_seek_time(self, scheduler):
        """Test average seek time calculation"""
        scheduler.add_request(60)
        scheduler.add_request(40)
        
        results = scheduler.schedule()
        expected_avg = results['total_head_movement'] / len(results['service_order'])
        assert results['average_seek_time'] == expected_avg


class TestFIFOPagingComprehensive:
    """Comprehensive test cases for FIFO Paging Algorithm"""
    
    @pytest.fixture
    def pager(self):
        """Create a fresh pager for each test"""
        return FIFOPaging(3)
    
    def test_empty_requests(self, pager):
        """Test with no page requests"""
        results = pager.simulate()
        
        assert results['execution_log'] == []
        assert results['page_faults'] == 0
        assert results['page_hits'] == 0
        assert results['hit_ratio'] == 0
    
    def test_single_page_request(self, pager):
        """Test with single page request"""
        pager.add_page_request(1)
        
        results = pager.simulate()
        
        assert results['page_faults'] == 1
        assert results['page_hits'] == 0
        assert results['final_frames'] == [1]
    
    def test_repeated_page_requests(self, pager):
        """Test with repeated page requests (should be hits)"""
        pager.add_page_request(1)
        pager.add_page_request(1)
        pager.add_page_request(1)
        
        results = pager.simulate()
        
        assert results['page_faults'] == 1  # Only first request causes fault
        assert results['page_hits'] == 2   # Next two are hits
        assert results['final_frames'] == [1]
    
    def test_fifo_replacement(self, pager):
        """Test FIFO replacement when frames are full"""
        pages = [1, 2, 3, 4]  # 4th page should replace 1st (oldest)
        
        for page in pages:
            pager.add_page_request(page)
        
        results = pager.simulate()
        
        assert results['page_faults'] == 4  # All pages cause faults
        assert results['page_hits'] == 0
        assert results['final_frames'] == [2, 3, 4]  # 1 was replaced
    
    @pytest.mark.parametrize("num_frames,pages,expected_faults", [
        (1, [1, 2, 3], 3),  # Every page is a fault
        (2, [1, 2, 1, 2], 2),  # 1,2 fault then hits
        (3, [1, 2, 3, 1, 2, 3], 3),  # All fit, then all hits
        (4, [1, 2, 3, 4, 5], 5),  # All fault (5 replaces 1)
    ])
    def test_various_frame_sizes(self, num_frames, pages, expected_faults):
        """Test FIFO with various frame sizes and page sequences"""
        pager = FIFOPaging(num_frames)
        
        for page in pages:
            pager.add_page_request(page)
        
        results = pager.simulate()
        assert results['page_faults'] == expected_faults
    
    def test_hit_ratio_calculation(self, pager):
        """Test hit ratio calculation"""
        pages = [1, 2, 3, 1, 2, 3]  # 3 faults, 3 hits
        
        for page in pages:
            pager.add_page_request(page)
        
        results = pager.simulate()
        
        assert results['page_faults'] == 3
        assert results['page_hits'] == 3
        assert results['hit_ratio'] == 50.0
    
    def test_frame_capacity_respected(self):
        """Test that frame capacity is never exceeded"""
        for num_frames in [1, 2, 3, 4, 5]:
            pager = FIFOPaging(num_frames)
            pages = list(range(1, 11))  # Pages 1-10
            
            for page in pages:
                pager.add_page_request(page)
            
            results = pager.simulate()
            
            # Frame count should never exceed capacity
            assert len(results['final_frames']) <= num_frames
            
            # All pages should be processed
            assert results['page_faults'] + results['page_hits'] == len(pages)
    
    def test_clear_simulation(self, pager):
        """Test clearing simulation data"""
        pager.add_page_request(1)
        pager.clear_simulation()
        
        results = pager.simulate()
        assert results['page_faults'] == 0
        assert len(pager.page_requests) == 0


# Integration tests
class TestIntegration:
    """Integration tests for all algorithms together"""
    
    @pytest.mark.slow
    def test_all_algorithms_with_same_workload_size(self):
        """Test that all algorithms handle the same number of requests"""
        # FCFS with 5 requests
        fcfs = FCFSDeviceScheduler()
        for i in range(5):
            fcfs.add_request(f'R{i}', i, 2)
        fcfs_results = fcfs.schedule()
        
        # SSTF with 5 requests
        sstf = SSTFDiskScheduler(50)
        for i in range(5):
            sstf.add_request(i * 10)
        sstf_results = sstf.schedule()
        
        # FIFO with 5 requests
        fifo = FIFOPaging(3)
        for i in range(5):
            fifo.add_page_request(i)
        fifo_results = fifo.simulate()
        
        # All should process 5 requests
        assert len(fcfs_results['service_order']) == 5
        assert len(sstf_results['service_order']) == 5
        assert len(fifo_results['execution_log']) == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])