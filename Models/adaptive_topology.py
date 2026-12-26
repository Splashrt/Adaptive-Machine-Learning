import numpy as np
import math


INPUT_LAYER_SIZE = 1
first_hidden_layer_size = 1
second_hidden_layer_size = 1
OUTPUT_LAYER_SIZE = 1

STAGES = {
    "build": 0,
    "clean": 1,
    "testing": 2
}


class Neuron():
    def __init__(self, bias, weight_inc, weight_out):
        pass

    def get_connection_count():
        pass

    def get_weights():
        pass

    def get_bias():
        pass


def ReLU(x):
    return np.max(x, 0)

class adaptiveTopology():
    def __init__(self):
        # built all as a 2d array for expansion if needs be
        current_stage = STAGES["build"]
        num_epochs = 0
        num_cleans = 0

        # change to hold instances of neuron once confirmation of working, work-around NEAT limitations need to be decided too
        self.hidden_one_weights = np.array([[np.random.uniform() for _ in range(INPUT_LAYER_SIZE)] for _ in range(first_hidden_layer_size)])
        self.hidden_one_bias = np.array([np.random.uniform() for _ in range(first_hidden_layer_size)])

        self.hidden_two_weights = np.array([[np.random.uniform() for _ in range(first_hidden_layer_size)] for _ in range(second_hidden_layer_size)])
        self.hidden_two_bias = np.array([np.random.uniform() for _ in range(second_hidden_layer_size)])

        self.output_weights = np.array([[np.random.uniform() for _ in range(second_hidden_layer_size)] for _ in range(OUTPUT_LAYER_SIZE)])
        self.output_bias = np.array([np.random.uniform() for _ in range(OUTPUT_LAYER_SIZE)])


    def forward_propagation(self, inputs):
        # again, assumption of multiple inputs for the time being
        
        z1 = np.dot(self.hidden_one_weights, inputs) + self.hidden_one_bias
        # activation function 1 here
        z1 = ReLU(z1) #all Relu Functions are temporary and will have actual lines 'z1' embedded in function calls
        z2 = np.dot(self.hidden_two_weights, z1) + self.hidden_two_bias
        # activation function 2 here
        z2 = ReLU(z2)
        z3 = np.dot(self.output_weights, z2) + self.output_bias
        # activation function 3 here
        z3 = ReLU(z3)

        return z3


    def clean():
        """Aims to remove unnecesary complexities within the Neural Network"""
        pass


    def add_neuron():
        """Adds a neuron into the network where the the network deems fit
        - Cannot add a neuron in the input layer nor the output layer as interpretability would need to be established too
        """
        # will require minimum:
        # one input connection
        # one output connection
        # location

        pass

    def add_connection():
        """adds a connection across two neurons"""
        pass


    def mutate_model(self, mutation_rate, mutation_strength):
        # chosen neuroevolution techniques as there wont be any structured chain for backprop realistically

        # currently gaussian perturbations
        # weights
        self.hidden_one_weights += np.random.normal(0, mutation_strength, self.hidden_one_weights.shape) * (np.random.random(self.hidden_one_weights.shape) < mutation_rate)
        self.hidden_two_weights += np.random.normal(0, mutation_strength, self.hidden_two_weights.shape) * (np.random.random(self.hidden_two_weights.shape) < mutation_rate)
        self.output_weights += np.random.normal(0, mutation_strength, self.output_weights.shape) * (np.random.random(self.output_weights.shape) < mutation_rate)

        # biases
        self.hidden_one_bias += np.random.normal(0, mutation_strength, self.hidden_one_bias.shape) * (np.random.random(self.hidden_one_bias.shape) < mutation_rate)
        self.hidden_two_bias += np.random.normal(0, mutation_strength, self.hidden_two_bias.shape) * (np.random.random(self.hidden_two_bias.shape) < mutation_rate)
        self.output_bias += np.random.normal(0, mutation_strength, self.output_bias.shape) * (np.random.random(self.output_bias.shape) < mutation_rate)
                        
        
def evolve_population(model: adaptiveTopology, n_instances):

    base_model = model # not sure about by value / reference rules in python yet, this is a reminder to check
    rate = 0.1
    strength = 0.05

    population = np.array([base_model.mutate_model(rate, strength) for _ in range(n_instances)])

    return population
