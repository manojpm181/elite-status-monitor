from abc import ABC, abstractmethod

class StatusProvider(ABC):

    @abstractmethod
    async def check(self):
        pass