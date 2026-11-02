"""Explicit placement-only matching must not weaken default electrical matching."""
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'plugins'))
from core import (Component, LayoutError, fingerprint, match_groups,
                  plan_placement, validate_mapping)
from i18n import set_language


SOURCE = ('S1', 'R1', 'R2', 'C1')
TARGET = ('S2', 'R3', 'R4', 'C2')
EXPECTED = {'S1': 'S2', 'R1': 'R3', 'R2': 'R4', 'C1': 'C2'}


def component(ref, value, footprint, pins, x=0, y=0, angle=0, **kwargs):
    return Component(ref, ref + '-uuid', value, footprint,
                     tuple(sorted(pins.items())), x, y, angle, **kwargs)


def reset_and_boot():
    parts = [
        component('S1', 'SOU-242HST', 'Switch:SOU-242HST',
                  {'A1': 'reset-a', 'B1': 'reset-b', 'B2': 'reset-c',
                   'B3': 'NRST', 'G1': 'GND'}, 10, 20, 90),
        component('R1', '4.7K', 'Resistor:R_0402',
                  {'1': 'GND', '2': 'reset-a'}, 13, 22, 0),
        component('R2', '10K', 'Resistor:R_0402',
                  {'1': 'reset-c', '2': 'MAIN_3.3V'}, 8, 24, 180),
        component('C1', '100nF', 'Capacitor:C_0402',
                  {'1': 'reset-b', '2': 'GND'}, 14, 17, 45),
        component('S2', 'SOU-242HST', 'Switch:SOU-242HST',
                  {'A1': 'boot-a', 'B1': 'boot-b', 'B2': 'boot-c',
                   'B3': 'STM32_BOOT', 'G1': 'GND'}, 50, 70, 180),
        component('R3', '4.7K', 'Resistor:R_0402',
                  {'1': 'MAIN_3.3V', '2': 'boot-a'}, 1, 1, 0),
        component('R4', '10K', 'Resistor:R_0402',
                  {'1': 'boot-c', '2': 'GND'}, 2, 2, 0),
        component('C2', '100nF', 'Capacitor:C_0402',
                  {'1': 'boot-b', '2': 'GND'}, 3, 3, 0),
    ]
    return {part.ref: part for part in parts}


class PlacementOnlyTests(unittest.TestCase):
    def setUp(self):
        set_language('tr')
        self.components = reset_and_boot()

    def match(self, components=None, **kwargs):
        return match_groups(components or self.components, SOURCE, TARGET,
                            'S1', 'S2', **kwargs)

    def test_reset_boot_remain_rejected_by_default_and_explicit_strict_mode(self):
        for kwargs in ({}, {'connectivity': True}):
            with self.subTest(kwargs=kwargs), self.assertRaises(LayoutError):
                self.match(**kwargs)

    def test_explicit_placement_mode_matches_reset_boot_by_package_and_value(self):
        match = self.match(connectivity=False)
        self.assertFalse(match.connectivity)
        self.assertEqual(match.suggestion, EXPECTED)
        self.assertEqual(match.candidates, {s: (t,) for s, t in EXPECTED.items()})
        self.assertFalse(match.graph_a.pin_nets)
        self.assertEqual(validate_mapping(match, EXPECTED)[('c', 'R1')], ('c', 'R3'))

    def test_placement_copies_relative_positions_and_angles_without_pin_swaps(self):
        match = self.match(connectivity=False)
        poses = {p.ref: p for p in plan_placement(self.components, match, EXPECTED)}
        expected = {'S2': (50, 70, 180), 'R3': (52, 67, 90),
                    'R4': (54, 72, -90), 'C2': (47, 66, 135)}
        for ref, (x, y, angle) in expected.items():
            with self.subTest(ref=ref):
                self.assertAlmostEqual(poses[ref].x, x)
                self.assertAlmostEqual(poses[ref].y, y)
                # Normalized 180 degrees is represented as -180 degrees.
                self.assertEqual(poses[ref].angle, -180 if angle == 180 else angle)
                self.assertFalse(poses[ref].pin_swap)

    def test_nonpolar_anchor_and_kelvin_parts_do_not_get_net_based_swaps(self):
        self.components['R3'] = replace(self.components['R3'],
                                        pins=(('1', 'boot-a'), ('2', 'MAIN_3.3V')))
        match = match_groups(self.components, SOURCE, TARGET, 'R1', 'R3',
                             connectivity=False)
        poses = plan_placement(self.components, match, match.suggestion)
        self.assertTrue(all(not p.pin_swap for p in poses))
        anchor = next(p for p in poses if p.ref == 'R3')
        self.assertEqual((anchor.x, anchor.y, anchor.angle), (1, 1, 0))
        # Kelvin metadata remains a package compatibility requirement, but
        # placement-only mode must not inspect the Kelvin terminals' nets.
        kelvin = (('1', '2'), ('4', '3'))
        parts = [component('R11', 'WSK', 'Resistor:WSK',
                           {'1': 'a', '2': 'b', '3': 'c', '4': 'd'},
                           kelvin_pairs=kelvin),
                 component('R12', 'WSK', 'Resistor:WSK',
                           {'1': 'd', '2': 'c', '3': 'b', '4': 'a'},
                           20, 30, 45, kelvin_pairs=kelvin)]
        cs = {p.ref: p for p in parts}
        match = match_groups(cs, ['R11'], ['R12'], 'R11', 'R12', connectivity=False)
        pose = plan_placement(cs, match, match.suggestion)[0]
        self.assertFalse(pose.pin_swap)
        self.assertEqual((pose.x, pose.y, pose.angle), (20, 30, 45))

    def test_different_values_packages_and_pin_numbers_are_still_rejected(self):
        for field, value in (
                ('value', '22K'), ('footprint', 'Resistor:R_0603'),
                ('pins', (('A', 'MAIN_3.3V'), ('B', 'boot-a')))):
            cs = dict(self.components)
            cs['R3'] = replace(cs['R3'], **{field: value})
            with self.subTest(field=field), self.assertRaises(LayoutError):
                self.match(cs, connectivity=False)
        cs = dict(self.components)
        cs['S2'] = replace(cs['S2'], pins=tuple(
            ('A2' if pin == 'A1' else pin, net) for pin, net in cs['S2'].pins))
        with self.assertRaises(LayoutError):
            self.match(cs, connectivity=False)

    def test_identical_passives_remain_ambiguous_without_connectivity(self):
        cs = dict(self.components)
        for ref in ('R1', 'R2', 'R3', 'R4'):
            cs[ref] = replace(cs[ref], value='10K')
        match = self.match(cs, connectivity=False)
        self.assertEqual(set(match.candidates['R1']), {'R3', 'R4'})
        self.assertEqual(set(match.candidates['R2']), {'R3', 'R4'})
        swapped = dict(EXPECTED, R1='R4', R2='R3')
        self.assertIsNotNone(validate_mapping(match, swapped))
        self.assertEqual(len(plan_placement(cs, match, swapped)), 4)

    def test_mapping_anchor_bijection_and_locked_target_guards_stay_active(self):
        match = self.match(connectivity=False)
        for mapping in ({'S1': 'R3', 'R1': 'S2', 'R2': 'R4', 'C1': 'C2'},
                        {'S1': 'S2', 'R1': 'R3', 'R2': 'R3', 'C1': 'C2'},
                        dict(EXPECTED, R1='R4', R2='R3')):
            with self.subTest(mapping=mapping), self.assertRaises(LayoutError):
                validate_mapping(match, mapping)
        cs = dict(self.components)
        cs['R4'] = replace(cs['R4'], locked=True)
        with self.assertRaisesRegex(LayoutError, 'kilitli'):
            plan_placement(cs, self.match(cs, connectivity=False), EXPECTED)

    def test_group_size_overlap_and_anchor_compatibility_guards_stay_active(self):
        for source, target, source_anchor, target_anchor in (
                (SOURCE, TARGET[:-1], 'S1', 'S2'),
                (SOURCE, SOURCE, 'S1', 'S1'),
                (SOURCE, TARGET, 'S2', 'S1'),
                (SOURCE, TARGET, 'R1', 'R4')):
            with self.subTest(source=source, target=target), self.assertRaises(LayoutError):
                match_groups(self.components, source, target, source_anchor,
                             target_anchor, connectivity=False)

    def test_opting_in_does_not_change_later_strict_matching_or_any_inputs(self):
        before = dict(self.components)
        stamp = fingerprint(self.components)
        match = self.match(connectivity=False)
        plan_placement(self.components, match, match.suggestion)
        self.assertEqual(self.components, before)
        self.assertEqual(fingerprint(self.components), stamp)
        with self.assertRaises(LayoutError):
            self.match()
        # A strict match retains its strict graph when another call opts out.
        equivalent = dict(self.components)
        equivalent['R3'] = replace(equivalent['R3'],
                                    pins=(('1', 'GND'), ('2', 'boot-a')))
        equivalent['R4'] = replace(equivalent['R4'],
                                    pins=(('1', 'boot-c'), ('2', 'MAIN_3.3V')))
        strict = self.match(equivalent)
        self.assertTrue(strict.connectivity)
        self.assertTrue(strict.graph_a.pin_nets)
        self.match(connectivity=False)
        self.assertTrue(strict.connectivity)
        self.assertIsNotNone(validate_mapping(strict, EXPECTED))


if __name__ == '__main__':
    unittest.main()
