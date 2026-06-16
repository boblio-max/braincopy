import psutil
import time
import threading

class Myelencephalon:
    """
    The Myelencephalon handles autonomic, unconscious functions necessary for survival.
    In this AI, it monitors system health (CPU, Memory) and ensures the system remains stable.
    """
    def __init__(self):
        self.running = False
        self.health_stats = {"cpu_percent": 0, "memory_percent": 0}
        self.monitor_thread = None

    def start_autonomic_functions(self):
        self.running = True
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
        print("[Myelencephalon] Autonomic functions started. Monitoring vital signs...")

    def stop_autonomic_functions(self):
        self.running = False
        if self.monitor_thread:
            self.monitor_thread.join()
        print("[Myelencephalon] Autonomic functions stopped.")

    def _monitor_loop(self):
        while self.running:
            self.health_stats["cpu_percent"] = psutil.cpu_percent(interval=1)
            self.health_stats["memory_percent"] = psutil.virtual_memory().percent
            
            # Simple reflex: if CPU is too high, we could trigger a warning
            if self.health_stats["cpu_percent"] > 90:
                print("[Myelencephalon] WARNING: High CPU usage! System stressed.")
                
            time.sleep(2)

    def get_vital_signs(self):
        return self.health_stats
