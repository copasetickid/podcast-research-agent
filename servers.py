import heapq
from collections import defaultdict

class ServerAllocator:
    def __init__(self):
        # Track available server numbers for each server type
        self.available_numbers = defaultdict(list)  # type -> min heap of available numbers
        self.next_new_number = defaultdict(int)      # type -> next unused number
        self.allocated = defaultdict(set)            # type -> set of allocated numbers
    
    def allocate(self, server_type: str) -> int:
        """
        Allocate a server number for the given server type.
        Returns the smallest available number.
        
        Time Complexity: O(log n) due to heap operations
        """
        # Check if there are any previously deallocated numbers available
        if self.available_numbers[server_type]:
            # Reuse the smallest available number
            server_num = heapq.heappop(self.available_numbers[server_type])
        else:
            # No recycled numbers, use the next new number
            server_num = self.next_new_number[server_type]
            self.next_new_number[server_type] += 1
        
        # Track this allocation
        self.allocated[server_type].add(server_num)
        return server_num
    
    def deallocate(self, server_type: str, server_num: int) -> bool:
        """
        Deallocate a server number, making it available for reuse.
        Returns True if successful, False if the number wasn't allocated.
        
        Time Complexity: O(log n) due to heap operations
        """
        # Verify the server was actually allocated
        if server_num not in self.allocated[server_type]:
            return False
        
        # Remove from allocated set
        self.allocated[server_type].remove(server_num)
        
        # Add to available numbers for reuse
        heapq.heappush(self.available_numbers[server_type], server_num)
        return True
    
    def get_allocated_servers(self, server_type: str) -> list[int]:
        """
        Get all currently allocated server numbers for a given type.
        Returns sorted list.
        """
        return sorted(self.allocated[server_type])
    
    def get_stats(self, server_type: str) -> dict:
        """
        Get statistics for a server type.
        """
        return {
            'allocated_count': len(self.allocated[server_type]),
            'available_for_reuse': len(self.available_numbers[server_type]),
            'next_new_number': self.next_new_number[server_type]
        }


# Example Usage and Testing
if __name__ == "__main__":
    allocator = ServerAllocator()
    
    print("=== Allocating servers ===")
    # Allocate web servers
    web1 = allocator.allocate("web")
    web2 = allocator.allocate("web")
    web3 = allocator.allocate("web")
    print(f"Web servers: {web1}, {web2}, {web3}")  # 0, 1, 2
    
    # Allocate database servers
    db1 = allocator.allocate("database")
    db2 = allocator.allocate("database")
    print(f"Database servers: {db1}, {db2}")  # 0, 1
    
    print("\n=== Deallocating servers ===")
    # Deallocate web server 1
    allocator.deallocate("web", web2)
    print(f"Deallocated web server {web2}")
    
    print("\n=== Allocating more servers (reuses numbers) ===")
    # This should reuse server number 1
    web4 = allocator.allocate("web")
    print(f"New web server: {web4}")  # 1 (reused)
    
    # This should get number 3
    web5 = allocator.allocate("web")
    print(f"New web server: {web5}")  # 3
    
    print("\n=== Current state ===")
    print(f"Web servers allocated: {allocator.get_allocated_servers('web')}")
    print(f"Database servers allocated: {allocator.get_allocated_servers('database')}")
    
    print("\n=== Statistics ===")
    print(f"Web stats: {allocator.get_stats('web')}")
    print(f"Database stats: {allocator.get_stats('database')}")
    
    print("\n=== Complex deallocation scenario ===")
    # Deallocate several servers
    allocator.deallocate("web", 0)
    allocator.deallocate("web", 3)
    print(f"Available for reuse: {sorted(allocator.available_numbers['web'])}")
    
    # Allocate again - should get smallest available (0)
    web6 = allocator.allocate("web")
    print(f"Next allocation gets: {web6}")  # 0
