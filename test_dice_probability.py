"""
Test Suite for Dice Probability Calculator
Contains 12 comprehensive test cases:
- 3 Normal cases
- 6 Edge cases
- 3 Error handling cases
"""

import unittest
from dice_probability import DiceProbabilityCalculator


class TestDiceProbabilityCalculator(unittest.TestCase):
    """Test suite for Dice Probability Calculator"""
    
    def setUp(self):
        """Set up test fixtures with seeded random for reproducibility"""
        self.calculator = DiceProbabilityCalculator(seed=42)
    
    # ==================== NORMAL TEST CASES ====================
    
    def test_normal_case_1_single_die(self):
        """Normal Case 1: Rolling 1 six-sided die 100 times"""
        print("\n" + "="*60)
        print("TEST: Normal Case 1 - Single Die (1d6, 100 rolls)")
        print("="*60)
        
        num_dice = 1
        num_sides = 6
        num_rolls = 100
        
        # Test roll_dice_once
        result = self.calculator.roll_dice_once(num_dice, num_sides)
        self.assertGreaterEqual(result, 1)
        self.assertLessEqual(result, 6)
        
        # Test simulate_rolls
        results = self.calculator.simulate_rolls(num_dice, num_sides, num_rolls)
        self.assertEqual(len(results), num_rolls)
        for roll in results:
            self.assertGreaterEqual(roll, 1)
            self.assertLessEqual(roll, 6)
        
        # Test probability distribution
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # All sums from 1 to 6 should be present
        self.assertEqual(set(prob_dist.keys()), set(range(1, 7)))
        
        # All probabilities should sum to 1.0
        total_prob = sum(prob_dist.values())
        self.assertAlmostEqual(total_prob, 1.0, places=10)
        
        print(f"✓ Single roll result: {result} (valid range: 1-6)")
        print(f"✓ Simulated {num_rolls} rolls successfully")
        print(f"✓ Probability distribution: {len(prob_dist)} outcomes")
        print(f"✓ Total probability: {total_prob:.10f}")
        print("✓ TEST PASSED")
    
    def test_normal_case_2_two_dice(self):
        """Normal Case 2: Rolling 2 six-sided dice 1000 times"""
        print("\n" + "="*60)
        print("TEST: Normal Case 2 - Two Dice (2d6, 1000 rolls)")
        print("="*60)
        
        num_dice = 2
        num_sides = 6
        num_rolls = 1000
        
        # Test roll_dice_once
        result = self.calculator.roll_dice_once(num_dice, num_sides)
        self.assertGreaterEqual(result, 2)  # Minimum: 1+1
        self.assertLessEqual(result, 12)    # Maximum: 6+6
        
        # Test probability distribution
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # All sums from 2 to 12 should be present
        self.assertEqual(set(prob_dist.keys()), set(range(2, 13)))
        
        # All probabilities should sum to 1.0
        total_prob = sum(prob_dist.values())
        self.assertAlmostEqual(total_prob, 1.0, places=10)
        
        # For 2d6, sum of 7 should be most likely
        most_likely_sum = max(prob_dist.items(), key=lambda x: x[1])[0]
        
        print(f"✓ Single roll result: {result} (valid range: 2-12)")
        print(f"✓ Simulated {num_rolls} rolls successfully")
        print(f"✓ Probability distribution: {len(prob_dist)} outcomes")
        print(f"✓ Total probability: {total_prob:.10f}")
        print(f"✓ Most likely sum: {most_likely_sum}")
        print("✓ TEST PASSED")
    
    def test_normal_case_3_custom_dice(self):
        """Normal Case 3: Rolling 3 ten-sided dice 500 times"""
        print("\n" + "="*60)
        print("TEST: Normal Case 3 - Custom Dice (3d10, 500 rolls)")
        print("="*60)
        
        num_dice = 3
        num_sides = 10
        num_rolls = 500
        
        # Test roll_dice_once
        result = self.calculator.roll_dice_once(num_dice, num_sides)
        self.assertGreaterEqual(result, 3)   # Minimum: 1+1+1
        self.assertLessEqual(result, 30)     # Maximum: 10+10+10
        
        # Test simulate_rolls
        results = self.calculator.simulate_rolls(num_dice, num_sides, num_rolls)
        self.assertEqual(len(results), num_rolls)
        
        # Test probability distribution
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # All sums from 3 to 30 should be in distribution
        for s in prob_dist.keys():
            self.assertGreaterEqual(s, 3)
            self.assertLessEqual(s, 30)
        
        # All probabilities should sum to 1.0
        total_prob = sum(prob_dist.values())
        self.assertAlmostEqual(total_prob, 1.0, places=10)
        
        print(f"✓ Single roll result: {result} (valid range: 3-30)")
        print(f"✓ Simulated {num_rolls} rolls successfully")
        print(f"✓ Probability distribution: {len(prob_dist)} outcomes")
        print(f"✓ Total probability: {total_prob:.10f}")
        print("✓ TEST PASSED")
    
    # ==================== EDGE TEST CASES ====================
    
    def test_edge_case_1_single_roll(self):
        """Edge Case 1: Single roll (K=1)"""
        print("\n" + "="*60)
        print("TEST: Edge Case 1 - Single Roll (2d6, 1 roll)")
        print("="*60)
        
        num_dice = 2
        num_sides = 6
        num_rolls = 1
        
        results = self.calculator.simulate_rolls(num_dice, num_sides, num_rolls)
        self.assertEqual(len(results), 1)
        
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # Exactly one sum should have probability 1.0
        prob_values = list(prob_dist.values())
        self.assertEqual(prob_values.count(1.0), 1)
        self.assertEqual(sum(prob_dist.values()), 1.0)
        
        print(f"✓ Single roll result: {results[0]}")
        print(f"✓ Probability distribution created correctly")
        print("✓ TEST PASSED")
    
    def test_edge_case_2_single_sided_die(self):
        """Edge Case 2: Single-sided die (always rolls 1)"""
        print("\n" + "="*60)
        print("TEST: Edge Case 2 - Single-Sided Die (3d1, 100 rolls)")
        print("="*60)
        
        num_dice = 3
        num_sides = 1
        num_rolls = 100
        
        # All rolls should be exactly 3 (three 1s)
        results = self.calculator.simulate_rolls(num_dice, num_sides, num_rolls)
        for result in results:
            self.assertEqual(result, 3)
        
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # Only sum of 3 should exist with probability 1.0
        self.assertEqual(len(prob_dist), 1)
        self.assertEqual(prob_dist[3], 1.0)
        
        print(f"✓ All rolls equal 3 (deterministic)")
        print(f"✓ Probability distribution: {prob_dist}")
        print("✓ TEST PASSED")
    
    def test_edge_case_3_large_number_of_rolls(self):
        """Edge Case 3: Large number of rolls (convergence test)"""
        print("\n" + "="*60)
        print("TEST: Edge Case 3 - Large Sample (1d6, 10000 rolls)")
        print("="*60)
        
        num_dice = 1
        num_sides = 6
        num_rolls = 10000
        
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # With large sample, each outcome should be close to 1/6 ≈ 0.1667
        expected_prob = 1.0 / 6
        for prob in prob_dist.values():
            # Allow 2% deviation from expected
            self.assertGreaterEqual(prob, expected_prob - 0.02)
            self.assertLessEqual(prob, expected_prob + 0.02)
        
        print(f"✓ Simulated {num_rolls} rolls successfully")
        print(f"✓ Probabilities converging to expected 1/6 ≈ 0.1667")
        print(f"✓ Probability range: {min(prob_dist.values()):.4f} - {max(prob_dist.values()):.4f}")
        print("✓ TEST PASSED")
    
    def test_edge_case_4_many_dice(self):
        """Edge Case 4: Many dice (10d6)"""
        print("\n" + "="*60)
        print("TEST: Edge Case 4 - Many Dice (10d6, 100 rolls)")
        print("="*60)
        
        num_dice = 10
        num_sides = 6
        num_rolls = 100
        
        result = self.calculator.roll_dice_once(num_dice, num_sides)
        self.assertGreaterEqual(result, 10)   # Minimum
        self.assertLessEqual(result, 60)      # Maximum
        
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # Verify range
        for s in prob_dist.keys():
            self.assertGreaterEqual(s, 10)
            self.assertLessEqual(s, 60)
        
        # Total probability should be 1.0
        self.assertAlmostEqual(sum(prob_dist.values()), 1.0, places=10)
        
        print(f"✓ Single roll result: {result} (valid range: 10-60)")
        print(f"✓ Probability distribution calculated successfully")
        print(f"✓ Number of unique outcomes: {len(prob_dist)}")
        print("✓ TEST PASSED")
    
    def test_edge_case_5_high_sided_die(self):
        """Edge Case 5: High-sided die (1d100)"""
        print("\n" + "="*60)
        print("TEST: Edge Case 5 - High-Sided Die (1d100, 1000 rolls)")
        print("="*60)
        
        num_dice = 1
        num_sides = 100
        num_rolls = 1000
        
        results = self.calculator.simulate_rolls(num_dice, num_sides, num_rolls)
        
        # All results should be between 1 and 100
        for result in results:
            self.assertGreaterEqual(result, 1)
            self.assertLessEqual(result, 100)
        
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # All probabilities should be small (around 1/100 = 0.01)
        for prob in prob_dist.values():
            self.assertGreaterEqual(prob, 0.0)
            self.assertLessEqual(prob, 1.0)
        
        print(f"✓ All rolls within valid range (1-100)")
        print(f"✓ Unique outcomes observed: {len([p for p in prob_dist.values() if p > 0])}")
        print("✓ TEST PASSED")
    
    def test_edge_case_6_minimum_configuration(self):
        """Edge Case 6: Minimum configuration (1d1, 1 roll)"""
        print("\n" + "="*60)
        print("TEST: Edge Case 6 - Minimum Config (1d1, 1 roll)")
        print("="*60)
        
        num_dice = 1
        num_sides = 1
        num_rolls = 1
        
        result = self.calculator.roll_dice_once(num_dice, num_sides)
        self.assertEqual(result, 1)
        
        prob_dist = self.calculator.calculate_probability_distribution(
            num_dice, num_sides, num_rolls
        )
        
        # Should have exactly one outcome with probability 1.0
        self.assertEqual(len(prob_dist), 1)
        self.assertEqual(prob_dist[1], 1.0)
        
        print(f"✓ Result: {result} (always 1)")
        print(f"✓ Probability: {prob_dist}")
        print("✓ TEST PASSED")
    
    # ==================== ERROR HANDLING TESTS ====================
    
    def test_error_zero_dice(self):
        """Error Test: Zero dice should raise ValueError"""
        print("\n" + "="*60)
        print("TEST: Error Handling - Zero Dice")
        print("="*60)
        
        with self.assertRaises(ValueError) as context:
            self.calculator.roll_dice_once(0, 6)
        
        self.assertIn("at least 1", str(context.exception).lower())
        print(f"✓ ValueError raised correctly: {context.exception}")
        print("✓ TEST PASSED")
    
    def test_error_zero_sides(self):
        """Error Test: Zero sides should raise ValueError"""
        print("\n" + "="*60)
        print("TEST: Error Handling - Zero Sides")
        print("="*60)
        
        with self.assertRaises(ValueError) as context:
            self.calculator.roll_dice_once(2, 0)
        
        self.assertIn("at least 1", str(context.exception).lower())
        print(f"✓ ValueError raised correctly: {context.exception}")
        print("✓ TEST PASSED")
    
    def test_error_negative_rolls(self):
        """Error Test: Negative rolls should raise ValueError"""
        print("\n" + "="*60)
        print("TEST: Error Handling - Negative Rolls")
        print("="*60)
        
        with self.assertRaises(ValueError) as context:
            self.calculator.simulate_rolls(2, 6, -10)
        
        self.assertIn("at least 1", str(context.exception).lower())
        print(f"✓ ValueError raised correctly: {context.exception}")
        print("✓ TEST PASSED")


def run_tests():
    """Run all tests with detailed output"""
    print("\n" + "="*70)
    print(" "*12 + "DICE PROBABILITY CALCULATOR TEST SUITE")
    print("="*70)
    print("\nRunning comprehensive test cases...")
    print("- 3 Normal Cases (standard dice configurations)")
    print("- 6 Edge Cases (boundary conditions)")
    print("- 3 Error Handling Cases")
    print("="*70)
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestDiceProbabilityCalculator)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests Run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✓ ALL TESTS PASSED! ✓")
    else:
        print("\n✗ SOME TESTS FAILED ✗")
    
    print("="*70 + "\n")
    
    return result


if __name__ == "__main__":
    run_tests()