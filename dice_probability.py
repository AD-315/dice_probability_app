"""
Dice Probability Distribution Calculator
Author: Your Name
Date: November 2025

This program calculates and visualizes the probability distribution
when rolling M number of N-sided dice K times.

Tasks:
- Task 1: Implement dice roll function
- Task 2: Simulate multiple rolls
- Task 3: Calculate probability distribution
- Task 4: User interface for input
"""

import random
import matplotlib.pyplot as plt
from collections import Counter


class DiceProbabilityCalculator:
    """A class to calculate probability distributions for multiple dice rolls"""
    
    def __init__(self, seed=None):
        """
        Initialize the calculator with optional seed for reproducibility
        
        Args:
            seed: Random seed for reproducible results (used in testing)
        """
        if seed is not None:
            random.seed(seed)
    
    def roll_dice_once(self, num_dice, num_sides):
        """
        Task 1: Simulate rolling M number of N-sided dice once
        
        Args:
            num_dice (int): Number of dice to roll (M)
            num_sides (int): Number of sides on each die (N)
            
        Returns:
            int: Sum of all dice outcomes
            
        Raises:
            ValueError: If num_dice or num_sides is less than 1
        """
        if num_dice < 1:
            raise ValueError("Number of dice must be at least 1")
        if num_sides < 1:
            raise ValueError("Number of sides must be at least 1")
        
        # Roll each die and sum the results
        rolls = [random.randint(1, num_sides) for _ in range(num_dice)]
        return sum(rolls)
    
    def simulate_rolls(self, num_dice, num_sides, num_rolls):
        """
        Task 2: Simulate rolling M number of N-sided dice K times
        
        Args:
            num_dice (int): Number of dice to roll (M)
            num_sides (int): Number of sides on each die (N)
            num_rolls (int): Number of times to roll the dice (K)
            
        Returns:
            list: List of sums from each roll
            
        Raises:
            ValueError: If any parameter is less than 1
        """
        if num_dice < 1:
            raise ValueError("Number of dice must be at least 1")
        if num_sides < 1:
            raise ValueError("Number of sides must be at least 1")
        if num_rolls < 1:
            raise ValueError("Number of rolls must be at least 1")
        
        # Perform K rolls and collect results
        results = []
        for _ in range(num_rolls):
            roll_sum = self.roll_dice_once(num_dice, num_sides)
            results.append(roll_sum)
        
        return results
    
    def calculate_probability_distribution(self, num_dice, num_sides, num_rolls):
        """
        Task 3: Calculate probability distribution of sums
        
        Args:
            num_dice (int): Number of dice to roll (M)
            num_sides (int): Number of sides on each die (N)
            num_rolls (int): Number of simulations (K)
            
        Returns:
            dict: Dictionary with sums as keys and probabilities as values
            
        Raises:
            ValueError: If any parameter is less than 1
        """
        if num_dice < 1:
            raise ValueError("Number of dice must be at least 1")
        if num_sides < 1:
            raise ValueError("Number of sides must be at least 1")
        if num_rolls < 1:
            raise ValueError("Number of rolls must be at least 1")
        
        # Simulate the rolls
        results = self.simulate_rolls(num_dice, num_sides, num_rolls)
        
        # Count occurrences of each sum
        counts = Counter(results)
        
        # Calculate probability for each sum
        min_sum = num_dice  # Minimum possible sum (all 1s)
        max_sum = num_dice * num_sides  # Maximum possible sum (all max values)
        
        # Create probability distribution with all possible sums
        prob_distribution = {}
        for total in range(min_sum, max_sum + 1):
            prob_distribution[total] = counts.get(total, 0) / num_rolls
        
        return prob_distribution
    
    def display_distribution(self, prob_distribution, num_dice, num_sides, num_rolls):
        """
        Display the probability distribution in a formatted table
        
        Args:
            prob_distribution (dict): Probability distribution
            num_dice (int): Number of dice
            num_sides (int): Number of sides
            num_rolls (int): Number of rolls performed
        """
        print(f"\n{'='*60}")
        print(f"PROBABILITY DISTRIBUTION")
        print(f"{'='*60}")
        print(f"Configuration: {num_dice} dice, {num_sides} sides each")
        print(f"Simulations: {num_rolls:,} rolls")
        print(f"{'='*60}")
        print(f"{'Sum':<8} {'Probability':<15} {'Percentage':<12} {'Visual'}")
        print(f"{'-'*60}")
        
        for total in sorted(prob_distribution.keys()):
            probability = prob_distribution[total]
            percentage = probability * 100
            bar = '█' * int(probability * 50)  # Visual bar (max 50 chars)
            print(f"{total:<8} {probability:<15.6f} {percentage:<11.2f}% {bar}")
        
        print(f"{'='*60}\n")
    
    def plot_distribution(self, prob_distribution, num_dice, num_sides, num_rolls, save_path='dice_distribution.png'):
        """
        Create a bar chart of the probability distribution
        
        Args:
            prob_distribution (dict): Probability distribution
            num_dice (int): Number of dice
            num_sides (int): Number of sides
            num_rolls (int): Number of rolls
            save_path (str): Path to save the plot
        """
        sums = sorted(prob_distribution.keys())
        probabilities = [prob_distribution[s] for s in sums]
        
        plt.figure(figsize=(12, 6))
        plt.bar(sums, probabilities, color='steelblue', edgecolor='black', alpha=0.7)
        plt.xlabel('Sum of Dice', fontsize=12)
        plt.ylabel('Probability', fontsize=12)
        plt.title(f'Probability Distribution: {num_dice}d{num_sides} ({num_rolls:,} rolls)', fontsize=14)
        plt.grid(axis='y', alpha=0.3)
        plt.xticks(sums)
        
        # Add percentage labels on top of bars
        for i, (s, p) in enumerate(zip(sums, probabilities)):
            if p > 0.001:  # Only show label if probability is significant
                plt.text(s, p, f'{p*100:.1f}%', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300)
        print(f"Plot saved: {save_path}")
        plt.close()


def get_positive_integer(prompt):
    """
    Helper function to get a positive integer from user input
    
    Args:
        prompt (str): Prompt to display to user
        
    Returns:
        int: Valid positive integer
    """
    while True:
        try:
            value = int(input(prompt))
            if value < 1:
                print("Error: Please enter a positive integer (greater than 0)")
                continue
            return value
        except ValueError:
            print("Error: Please enter a valid integer")
        except KeyboardInterrupt:
            print("\n\nOperation cancelled by user.")
            exit(0)


def main():
    """
    Task 4: User interface for dice probability calculator
    Main function to run the interactive program
    """
    print("\n" + "="*60)
    print(" " * 15 + "DICE PROBABILITY CALCULATOR")
    print("="*60)
    print("\nThis program calculates the probability distribution")
    print("when rolling M number of N-sided dice K times.")
    print("="*60 + "\n")
    
    # Get user input
    num_sides = get_positive_integer("Enter number of sides on each die (N): ")
    num_dice = get_positive_integer("Enter number of dice to roll (M): ")
    num_rolls = get_positive_integer("Enter number of simulations (K): ")
    
    print(f"\nCalculating probability distribution...")
    print(f"Rolling {num_dice}d{num_sides} {num_rolls:,} times...\n")
    
    # Create calculator and run simulation
    calculator = DiceProbabilityCalculator()
    
    # Calculate probability distribution
    prob_distribution = calculator.calculate_probability_distribution(
        num_dice, num_sides, num_rolls
    )
    
    # Display results
    calculator.display_distribution(prob_distribution, num_dice, num_sides, num_rolls)
    
    # Create visualization
    calculator.plot_distribution(prob_distribution, num_dice, num_sides, num_rolls)
    
    # Display statistics
    min_sum = num_dice
    max_sum = num_dice * num_sides
    most_likely = max(prob_distribution.items(), key=lambda x: x[1])
    
    print(f"Statistics:")
    print(f"  Minimum possible sum: {min_sum}")
    print(f"  Maximum possible sum: {max_sum}")
    print(f"  Most likely sum: {most_likely[0]} (probability: {most_likely[1]:.4f})")
    print(f"  Expected value (theoretical): {num_dice * (num_sides + 1) / 2:.2f}")
    
    print("\n" + "="*60)
    print("Calculation complete!")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()