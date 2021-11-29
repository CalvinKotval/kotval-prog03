# problem parameters
NUM_POINTS = 10         # number of points in the problem
R_FACTOR = 40           # factor used in radius mutation
T_FACTOR = 270          # factor used in angle mutation

# GA parameters
GENS = 1000            # number of generation in the run
POP_SIZE = 200          # number of individuals in the population
CXPB = 0.7              # probability that two selected individuals will recombine
MUTPB = 0.7             # probability that indiv is mutated -- NOT CURRENTLY USED
MUT_INDPB = 0.75        # proability that a point is mutated
ELITE_NUM = 2           # number of elite individual guaranteed survival in to next gen
