import numpy as np
import math


INPUT_LAYER_SIZE = 1
first_hidden_layer_size = 1
second_hidden_layer_size = 1
OUTPUT_LAYER_SIZE = 1


class Neuron():
    def __init__(self, bias, weight_inc, weight_out):
        pass

    def get_connection_count():
        pass

    def get_weights():
        pass

    def get_bias():
        pass


class adaptiveTopology():
    def __init__(self):
        # built all as a 2d array for expansion if needs be

        # change to hold instances of neuron once confirmation of working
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

        z2 = np.dot(self.hidden_two_weights, z1) + self.hidden_two_bias

        # activation function 2 here

        z3 = np.dot(self.output_weights, z2) + self.output_bias

        # activation function 3 here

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


    def back_propagation():
        # chosen neuroevolution techniques as there wont be any structured chain for backprop realistically
        
        pass


