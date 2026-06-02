

from abc import abstractmethod
import os
import sys



class agent:

    @abstractmethod
    def act(input_state, *arg, **kwargs):
        raise NotImplementedError("Base Class Should be implemented")


class DTDE_agent(agent):
    pass

