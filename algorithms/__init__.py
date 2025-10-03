"""
Operating System Scheduling Algorithms Package

This package implements three important OS scheduling algorithms:
- FCFS Device Scheduling
- SSTF Disk Scheduling  
- FIFO Page Replacement
"""

from .fcfs_device import FCFSDeviceScheduler
from .sstf_disk import SSTFDiskScheduler
from .fifo_paging import FIFOPaging

__all__ = ['FCFSDeviceScheduler', 'SSTFDiskScheduler', 'FIFOPaging']