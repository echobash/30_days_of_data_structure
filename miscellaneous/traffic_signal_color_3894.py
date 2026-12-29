class TrafficSignalManager:
    def trafficSignal(self, timer):
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 0 < timer <= 90:
            return "Red"
        else:
            return "Invalid"

obj = TrafficSignalManager()

timer = 60
print(f"timer : {timer} | Signal : {obj.trafficSignal(timer)}")

timer = 5
print(f"timer : {timer} | Signal : {obj.trafficSignal(timer)}")

timer = 600
print(f"timer : {timer} | Signal : {obj.trafficSignal(timer)}")

timer = 30
print(f"timer : {timer} | Signal : {obj.trafficSignal(timer)}")

timer = 0
print(f"timer : {timer} | Signal : {obj.trafficSignal(timer)}")