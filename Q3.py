class Package:
    def __init__(self, packageId, weightInKg):
        self.packageId = packageId
        self.weightInKg = weightInKg

    def __str__(self):
        return f"Package[{self.packageId}, {self.weightInKg}kg]"

class Drone:
    def __init__(self, droneId, maxLoadInKg):
        self.droneId = droneId
        self.maxLoadInKg = maxLoadInKg
        self.__status = 'idle'    
        self.currentPackage = None   
        self.timer = 0                

    def getStatus(self):
        return self.__status

    def setStatus(self, newStatus):
        valid_status = ['idle', 'delivering', 'charging']
        if newStatus in valid_status:
            self.__status = newStatus
        else:
            print(f"Invalid status ignored.")

    def assignPackage(self, packageObj):
        if self.__status == 'idle' and packageObj.weightInKg <= self.maxLoadInKg:
            self.currentPackage = packageObj
            self.setStatus('delivering')
            self.timer = 2  
            print(f"Drone  assigned ")
            return True
        else:
            print(f"Drone cannot take")
            return False

    def tick(self):
        if self.__status == 'delivering':
            self.timer -= 1
            if self.timer <= 0:
                print(f"Drone finished delivery, now charging.")
                self.currentPackage = None
                self.setStatus('charging')
                self.timer = 2  
        elif self.__status == 'charging':
            self.timer -= 1
            if self.timer <= 0:
                print(f"Drone is now idle.")
                self.setStatus('idle')

    def __str__(self):
        return f"Drone[{self.droneId}, Status={self.__status}]"


class FleetManager:
    def __init__(self):
        self.drones = {}             
        self.pendingPackages = []    

    def addDrone(self, droneObj):
        self.drones[droneObj.droneId] = droneObj

    def addPackage(self, packageObj):
        self.pendingPackages.append(packageObj)

    def dispatchJobs(self):
        for drone in self.drones.values():
            if drone.getStatus() == 'idle' and self.pendingPackages:
                package = self.pendingPackages.pop(0)
                drone.assignPackage(package)

    def simulationTick(self):
        print("\n Simulation Tick")
        for drone in self.drones.values():
            drone.tick()
        self.dispatchJobs() 

    def showFleetStatus(self):
        print("\nFleet Status:")
        for drone in self.drones.values():
            print(drone)
        if self.pendingPackages:
            print("Pending Packages:")
        else:
            print("No pending packages.")


if __name__ == "__main__":
    manager = FleetManager()
    d1 = Drone("D1", 10)
    d2 = Drone("D2", 5)
    manager.addDrone(d1)
    manager.addDrone(d2)

    p1 = Package("P1", 4)
    p2 = Package("P2", 8)
    p3 = Package("P3", 3)

    manager.addPackage(p1)
    manager.addPackage(p2)
    manager.addPackage(p3)

    for i in range(6):
        print(f"\nTick {i+1}:")
        manager.simulationTick()
        manager.showFleetStatus()
