from typing import List, Dict
from dataclasses import dataclass

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

@dataclass
class PrintBatch:
    """Group of models for simultaneous printing"""
    jobs: List[PrintJob]
    total_volume: float
    batch_time: int # Maximum time among models in a group

    def __init__(self):
        self.jobs = []
        self.total_volume = 0.0
        self.batch_time = 0
    
    def add_job(self, job: PrintJob) -> None:
        """ Add jobs in a group """
        self.jobs.append(job)
        self.total_volume += job.volume
        self.batch_time = max(self.batch_time, job.print_time)

    def can_add(self, job: PrintJob, constraints: PrinterConstraints) -> bool:
        """ Checking if jobs can added in a group"""
        new_volume = self.total_volume + job.volume
        new_count = len(self.jobs) + 1

        return (new_volume <= constraints.max_volume and
                new_count <= constraints.max_items)
    
    def get_job_ids(self) -> List[str]:
        """ return jobs ID list in a group"""
        return [job.id for job in self.jobs]
    
def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:
    """
    Optimizes 3D printing queue according to printer priorities and constraints

    Algorithm (greedy approach):
    1. Sort jobs by priority (1 - highest)
    2. For each priority, group models:
       - Try to add model to current group
       - If it doesn't fit - create a new group
    3. Time of each group = max(time of models in group)
    4. Total time = sum of time of all groups

    Args:
        print_jobs: List of jobs to print
        constraints: Printer constraints

    Returns:
        Dict with print order and total time
    """
    if not print_jobs:
        return {
            "print_order": [],
            "total_time": 0
        }
    
    # Convert input data into PrintJob objects
    jobs = [
        PrintJob(
            id=job["id"],
            volume=job["volume"],
            priority=job["priority"],
            print_time=job["print_time"]
        )
        for job in print_jobs
    ]

    # Creating a constraint object
    printer = PrinterConstraints(
        max_volume=constraints["max_volume"],
        max_items=constraints["max_items"]
    )

    # Sort tasks by priority (1 - highest, 3 - lowest)
    # with the same priority, we keep the original order
    jobs.sort(key=lambda x: x.priority)

    # Grouping tasks
    batches: List[PrintBatch] = []
    current_batch = PrintBatch()

    for job in jobs:
        # Checking if you can add to the current group
        if current_batch.can_add(job, printer):
            current_batch.add_job(job)
        else:
            #  Save the current group (if it is not empty)
            if current_batch.jobs:
                batches.append(current_batch)

            # Creating a new group with the current task
            current_batch = PrintBatch()
            current_batch.add_job(job)
    
    # Adding the last group
    if current_batch.jobs:
        batches.append(current_batch)

    # shaping the result
    print_order = []
    total_time = 0

    for batch in batches:
        print_order.extend(batch.get_job_ids())
        total_time += batch.batch_time

    return {
        "print_order": print_order,
        "total_time": total_time
    }

def print_detailed_results(result: Dict, test_name: str) -> None:
    """Displays detailed information about the result"""
    print(f"\n{'='*60}")
    print(f"{test_name}")
    print(f"{'='*60}")
    print(f"Print order: {result['print_order']}")
    print(f"Total time: {result['total_time']} minutes")

    if 'batches' in result:
        print(f"\nPrinting groups:")
        for i, batch in enumerate(result['batches'], 1):
            print(f" Group {i}: {batch['jobs']} - {batch['time']} minutes"
                  f"(volume: {batch['volume']} cm³)")
            
# Test
def test_printing_optimization():
    print("=" * 60)
    print("TESTING 3D PRINTING QUEUE OPTIMIZATION")
    print("=" * 60)

    # Test 1: Models of equal priority
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # test 2: Models of different priority
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120 }, # laboratory
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90}, # diploma
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150} # personal project
      
    ]

    # Test 3: Exceeding volume limits
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("\nTest 1 (equal priority):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Print order: {result1['print_order']}")
    print(f"Total time: {result1['total_time']} minutes")

    print("\nTest 2 (different priority): ")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Print order: {result2['print_order']}")
    print(f"Total time: {result2['total_time']} minutes")

    print("\nTest 3 (exceeding volume):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Print order: {result3['print_order']}")
    print(f"Total time: {result3['total_time']} minutes")

    # Additional tests
    print("\n" + "=" * 60)
    print("ADDITIONAL TEST SCENARIOS")
    print("=" * 60)
    
    # Test 4: Many small models
    test4_jobs = [
        {"id": f"S{i}", "volume": 50, "priority": 1, "print_time": 30 + i*10}
        for i in range(1, 8)
    ]
    print("\nTest 4 (many small models):")
    result4 = optimize_printing(test4_jobs,constraints)
    print(f"Print order: {result4['print_order']}")
    print(f"Total time; {result4['total_time']} minutes")

    # Test 5: Mixed priorities
    test5_jobs = [
        {"id": "P1", "volume": 80, "priority": 3, "print_time": 60},
        {"id": "L1", "volume": 100, "priority": 2, "print_time": 90},
        {"id": "D1", "volume": 120, "priority": 1, "print_time": 120},
        {"id": "P2", "volume": 90, "priority": 3, "print_time": 70},
        {"id": "D2", "volume": 110, "priority": 1, "print_time": 100},
    ]
    print("\nTest 5 (mixed priority):")
    result5 = optimize_printing(test5_jobs, constraints)
    print(f"Print order: {result5['print_order']}")
    print(f"Total time: {result5['total_time']} minutes")
    
    # Test 6: One big model
    test6_jobs = [
        {"id": "BIG", "volume": 280, "priority": 1, "print_time": 240},
        {"id": "SMALL", "volume": 50, "priority": 1, "print_time": 60},

    ]

    print("\nTest 6( big + small model):")
    result6 = optimize_printing(test6_jobs, constraints)
    print(f"Print order: {result6['print_order']}")
    print(f"Total time: {result6['total_time']} minutes")

    print("\n" + "=" * 60)
    print("All tests are complete!")
    print("=" * 60)

if __name__ == "__main__":
    test_printing_optimization()