import threading 
from typing import List, Dict, Optional
import random

class Server:
    def __init__(self, id: str, adrs: str, weight: int = None):
        self.id = id 
        self.adrs = adrs 
        self.weight = weight
        self.healthy = True
        self.active_conenctions = 0
        self.total_requests = 0
        self.lock = threading.Lock()

    def acquire(self):
        with self.lock:
            self.active_conenctions += 1
            self.total_requests += 1 
    
    def release(self):
        with self.lock:
            if self.active_conenctions > 0:
                self.active_conenctions -= 1 
    
    def mark_healthy(self):
        with self.lock:
            self.healthy = True

    def mark_unhealthy(self):
        with self.lock:
            self.healthy = False 

    
class LoadBalancer:
    def __init__(self, algo='round-robin'):
        self.servers: Dict[str, Server] = {}
        self.algo = algo 
        self.lock = threading.Lock()
        self.idx = 0
    
    def add_server(self, server: Server):
        with self.lock:
            self.servers[server.id] = server

    def remove_server(self, server: Server):
        with self.lock:
            if server.id in self.servers:
                del self.servers[server.id]

    def select_server(self) -> Optional[Server | None]:
        with self.lock:
            if not self.servers:
                print('No servers has been added')
                return None 
        
            servers = [s for s in self.servers.values() if s.healthy]

            if not servers:
                return None

            if self.algo == 'round-robin':
                rr_index = self.idx % len(servers)
                self.idx += 1
                return servers[rr_index]
            
            elif self.algo == 'least-connection':
                return min(servers, key=lambda x: x.active_conenctions)

            else: 
                return random.choice(servers)
            

    def route_requests(self, req_id: str):
        server = self.select_server()
        if not server:
            print('No server avaialable sorry!')
            return

        server.acquire()
        print(f'Request_id: {req_id} routed on server: {server.id} connection: {server.active_conenctions}')



L = LoadBalancer()
L.add_server(Server('s1', '10.0.0.1'))
L.add_server(Server('s2', '10.0.0.1'))

L.route_requests('R123')
L.route_requests('R124')
L.route_requests('R125')




