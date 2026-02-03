import time

class RateLimiter:
    def __init__(self, max_requests=3, window_seconds=5) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}

    def allow_request(self, user:str) -> bool:
        now = time.time()
        if user not in self.requests:
            self.requests[user] = {'count': 1, 'window_start': now}

        data = self.requests[user]
        elapsed_time = now - data['window_start']
        if elapsed_time > self.window_seconds:
            data['count'] = 1 
            data['window_start'] = now 
            return True
        
        else:
            if data['count'] <= self.max_requests:
                data['count'] += 1
                return True 
            
            else:
                return False
            

r = RateLimiter(max_requests=3, window_seconds=5)

for i in range(6):
    print(r.allow_request('ABC'))
    time.sleep(1)


        

