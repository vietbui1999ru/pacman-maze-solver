from game import Agent
from game import Directions
import numpy as np
import random
import util


class RandomAgent(Agent):
    def getAction(self, state):
        possibleActions = state.getLegalActions()
        print(possibleActions)
        return random.choice(possibleActions)


class EastFavoringAgent(Agent):
    def getAction(self, state):
        possibleActions = state.getLegalActions()
        print(possibleActions)
        if "East" in possibleActions:
            print("Chances are, im 80% going to choose East")
            other_actions = len(possibleActions) - 1

            probabilities = [
                (
                    0.8
                    if action == "East"
                    else (0.2 / other_actions if other_actions > 0 else 0.0)
                )
                for action in possibleActions
            ]
            return np.random.choice(possibleActions, p=probabilities)

        else:
            return np.random.choice(
                possibleActions, p=[1 / len(possibleActions)] * len(possibleActions)
            )


class MyReflectiveAgent(Agent):
    def getAction(self, state):
        possibleActions = state.getLegalActions()
        print(possibleActions)
        if "East" in possibleActions:
            print("Chances are, im 33% going to choose East")
            other_actions = len(possibleActions) - 1

            probabilities = [
                (
                    0.15
                    if action == "East"
                    else (0.85 / other_actions if other_actions > 0 else 0.0)
                )
                for action in possibleActions
            ]
            return np.random.choice(possibleActions, p=probabilities)

        else:
            return np.random.choice(
                possibleActions, p=[1 / len(possibleActions)] * len(possibleActions)
            )


"""
Report
MyReflectiveAgent Scores: 486, 494, 461, 428, 322.
"""
