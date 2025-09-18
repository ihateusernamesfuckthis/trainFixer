#!/usr/bin/env python3
"""
Kører unit tests med visualisering af hver test case
"""

import unittest
from train import Train, Wagon, WagonType
from train_validator import validate_train
from train_fixer import fix_train

def run_test_with_visualization(test_name, train, expected_valid=None):
    """Helper funktion til at køre test med visualisering"""
    print(f"\n{'='*60}")
    print(f"TEST: {test_name}")
    print(f"{'='*60}")
    print(f"Tog: {train.visualize()}")
    print(f"Antal vogne: {len(list(train))}")

    is_valid = validate_train(train)
    print(f"Gyldig: {'✓' if is_valid else '✗'}")

    if expected_valid is not None:
        if is_valid == expected_valid:
            print(f"✅ Test bestået - forventet {'gyldig' if expected_valid else 'ugyldig'}")
        else:
            print(f"❌ Test fejlede - forventede {'gyldig' if expected_valid else 'ugyldig'}")

    return is_valid

class TestTrainValidatorWithVisualization(unittest.TestCase):

    def test_valid_simple_train(self):
        """Test: Simpelt gyldigt tog"""
        train = Train()
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.FREIGHT))

        is_valid = run_test_with_visualization(
            "Simpelt gyldigt tog (L-S-G)",
            train,
            expected_valid=True
        )
        self.assertTrue(is_valid)

    def test_invalid_freight_between_passengers(self):
        """Test: Ugyldig - godsvogn mellem passagervogne"""
        train = Train()
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.FREIGHT))
        train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))

        is_valid = run_test_with_visualization(
            "Godsvogn mellem passagervogne (L-S-G-S)",
            train,
            expected_valid=False
        )
        self.assertFalse(is_valid)

    def test_invalid_sleeping_wagons_not_consecutive(self):
        """Test: Ugyldig - sengevogne ikke sammenhængende"""
        train = Train()
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        train.add_wagon(Wagon(WagonType.PASSENGER_SLEEPING))
        train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.PASSENGER_SLEEPING))

        is_valid = run_test_with_visualization(
            "Sengevogne ikke sammenhængende (L-SV-S-SV)",
            train,
            expected_valid=False
        )
        self.assertFalse(is_valid)

    def test_invalid_dining_blocked_by_sleeping(self):
        """Test: Ugyldig - spisevogn blokeret af sengevogn"""
        train = Train()
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.PASSENGER_SLEEPING))
        train.add_wagon(Wagon(WagonType.PASSENGER_DINING))
        train.add_wagon(Wagon(WagonType.FREIGHT))

        is_valid = run_test_with_visualization(
            "Spisevogn blokeret af sengevogn (L-S-SV-SP-G)",
            train,
            expected_valid=False
        )
        self.assertFalse(is_valid)

    def test_long_train_with_both_locomotives(self):
        """Test: Langt tog (>10 vogne) med lokomotiv i begge ender"""
        train = Train()
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        for _ in range(8):
            train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.FREIGHT))
        train.add_wagon(Wagon(WagonType.FREIGHT))
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))

        is_valid = run_test_with_visualization(
            "Langt tog (12 vogne) med lokomotiv i begge ender",
            train,
            expected_valid=True
        )
        self.assertTrue(is_valid)

    def test_long_train_missing_second_locomotive(self):
        """Test: Langt tog (>10 vogne) mangler lokomotiv i anden ende"""
        train = Train()
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        for _ in range(9):
            train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.FREIGHT))

        is_valid = run_test_with_visualization(
            "Langt tog (11 vogne) mangler andet lokomotiv",
            train,
            expected_valid=False
        )
        self.assertFalse(is_valid)

class TestTrainFixerWithVisualization(unittest.TestCase):

    def test_fix_complex_train(self):
        """Test: Fix komplekst tog med blandet rækkefølge"""
        print(f"\n{'='*60}")
        print("TEST: Fix komplekst tog")
        print(f"{'='*60}")

        train = Train()
        train.add_wagon(Wagon(WagonType.FREIGHT))
        train.add_wagon(Wagon(WagonType.PASSENGER_SLEEPING))
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.PASSENGER_DINING))
        train.add_wagon(Wagon(WagonType.FREIGHT))
        train.add_wagon(Wagon(WagonType.PASSENGER_SLEEPING))
        train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))

        print(f"Original tog: {train.visualize()}")
        print(f"Gyldig: {'✓' if validate_train(train) else '✗'}")

        fixed = fix_train(train)
        print(f"\nFixet tog: {fixed.visualize()}")
        print(f"Gyldig efter fix: {'✓' if validate_train(fixed) else '✗'}")

        self.assertTrue(validate_train(fixed))

    def test_fix_long_train(self):
        """Test: Fix langt tog der mangler andet lokomotiv"""
        print(f"\n{'='*60}")
        print("TEST: Fix langt tog uden andet lokomotiv")
        print(f"{'='*60}")

        train = Train()
        train.add_wagon(Wagon(WagonType.LOCOMOTIVE))
        for _ in range(9):
            train.add_wagon(Wagon(WagonType.PASSENGER_SEAT))
        train.add_wagon(Wagon(WagonType.FREIGHT))

        print(f"Original tog (11 vogne): {train.visualize()}")
        print(f"Gyldig: {'✓' if validate_train(train) else '✗'}")

        fixed = fix_train(train)
        print(f"\nFixet tog ({len(list(fixed))} vogne): {fixed.visualize()}")
        print(f"Gyldig efter fix: {'✓' if validate_train(fixed) else '✗'}")

        self.assertTrue(validate_train(fixed))
        self.assertEqual(len(list(fixed)), 12)  # Skulle have tilføjet et ekstra lokomotiv

if __name__ == "__main__":
    print("\n" + "="*60)
    print("KØRER TESTS MED VISUALISERING")
    print("="*60)
    print("\nSymboler:")
    print("  [L]  = Lokomotiv")
    print("  [S]  = Siddevogn")
    print("  [SV] = Sengevogn")
    print("  [SP] = Spisevogn")
    print("  [G]  = Godsvogn")

    # Kør tests med verbose output
    unittest.main(verbosity=2)