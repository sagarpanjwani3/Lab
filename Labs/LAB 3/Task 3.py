from abc import ABC, abstractmethod

class Subject(ABC):
    def __init__(self):
        self._observers = set()

    def attach(self, observer):
        self._observers.add(observer)

    def detach(self, observer):
        self._observers.discard(observer)

    def notify(self):
        for observer in self._observers:
            observer.update(self)

    @abstractmethod
    def get_state(self):
        pass

class Observer(ABC):
    @abstractmethod
    def update(self, subject):
        pass

class ClockTimer(Subject):
    def __init__(self):
        super().__init__()
        self._hour = 0
        self._minute = 0
        self._second = 0

    @property
    def hour(self):
        return self._hour

    @property
    def minute(self):
        return self._minute

    @property
    def second(self):
        return self._second

    def get_state(self):
        return {"hour": self._hour, "minute": self._minute, "second": self._second}

    def tick(self):
        self._second += 1
        if self._second >= 60:
            self._second = 0
            self._minute += 1
            if self._minute >= 60:
                self._minute = 0
                self._hour += 1
                if self._hour >= 24:
                    self._hour = 0
        self.notify()

class AnalogClock(Observer):
    def update(self, subject):
        if isinstance(subject, ClockTimer):
            self.draw(subject.get_state())

    def draw(self, time_data):
        print(f"AnalogClock: Drawing hands for H:{time_data['hour']:02d} M:{time_data['minute']:02d} S:{time_data['second']:02d}")

class DigitalClock(Observer):
    def update(self, subject):
        if isinstance(subject, ClockTimer):
            self.draw(subject.get_state())

    def draw(self, time_data):
        print(f"DigitalClock: Displaying time {time_data['hour']:02d}:{time_data['minute']:02d}:{time_data['second']:02d}")

if __name__ == '__main__':
    timer = ClockTimer()
    analog_clock = AnalogClock()
    digital_clock = DigitalClock()

    timer.attach(analog_clock)
    timer.attach(digital_clock)

    timer.tick()
    timer.tick()

    timer.detach(analog_clock)

    timer.tick()

    timer.attach(analog_clock)

    timer.tick()