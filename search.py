# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
#
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util


class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions

    s = Directions.SOUTH
    w = Directions.WEST
    return [s, s, w, s, w, w, s, w]


def depthFirstSearch(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    util.raiseNotDefined()


def breadthFirstSearch(problem):
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
    util.raiseNotDefined()


def uniformCostSearch(problem):
    """Search the node of least total cost first."""
    # from game import Directions

    """ getSuccessors: return successor, action, stepcost
    # successor: next state
    # action: move taken
    # stepcost : cost of move
    """

    """ getStartState
    """
    """ getCostOfActions
    """
    """isGoalState
    """

    start = problem.getStartState()  # get initial state of the maze problem?
    # print(start)  # start position of pacman (x, y)
    # (successor_of_curr_state, action_required_to_get_there) = problem.getSuccessors(
    #    start
    # )

    # list_of_possible_paths = problem.getSuccessors(problem.getStartState())
    # print("print this : ", list_of_possible_paths)
    # list_of_poss_dir = [b for _, b, _ in list_of_possible_paths]
    # print(
    #     " print this but different : ",
    #     problem.getCostOfActions(list_of_poss_dir),
    # )  # return list action cost of actions
    # print(incr_cost)
    # rows = len(graph)
    # cols = len(graph[0])

    fringe = util.PriorityQueue()
    path = []
    visited = set()
    fringe.push((start, path), 0)  # priorty low = 0 means pop first
    # fringe = [(0, startRow, startCol, [])]  # (cost, startR, startC, path) )

    while not fringe.isEmpty():
        # pop top of frineg for cur state
        cur_state, path = fringe.pop()
        if problem.isGoalState(cur_state):
            return path

        print(cur_state)
        # what are the next possible states from the cur state
        if cur_state in visited:
            continue
        visited.add(cur_state)
        successors = problem.getSuccessors(cur_state)

        # returns cost of sequqence of actions
        #  list_of_states = [a for a, _, _ in successors]
        #  print(list_of_states)
        #  list_of_costs = [b for _, b, _ in successors]
        #  print(list_of_costs)

        for successor, action, stepCost in successors:
            new_path = path + [action]
            newCost = problem.getCostOfActions(new_path)
            print(newCost)

            fringe.push((successor, new_path), newCost)

        # moves = [(0, -1), (1, 0), (0, 1), (-1, 0)]

        # for dr, dc in moves:
        #     nextRow, nextCol = row + dr, col + dc
        #     if isMovable(nextRow, nextCol) and (nextRow, nextCol) not in visited:
        #         newCost = cost + cost_matrix[nextRow][nextCol]
        #         heapq.heappush(
        #             fringe,
        #             (newCost, nextRow, nextCol, path + [((nextRow, nextCol))]),
        #         )
    return []


def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0


def aStarSearch(problem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    util.raiseNotDefined()


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
