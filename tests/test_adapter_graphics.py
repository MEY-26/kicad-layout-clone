"""Graphics-only footprints must not block the electrical placement model."""
from pathlib import Path
import sys
import unittest
from unittest.mock import Mock
import uuid

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'plugins'))
from adapter import KiCadAdapter, describe
from core import LayoutError
from types import SimpleNamespace
from placement_fixture import footprint as synthetic_footprint
from kipy.board_types import FootprintInstance
from kipy.proto.common.types import KIID


def clone(fp):
    return FootprintInstance(fp.proto)
from i18n import set_language
from kipy.board_types import Group, Pad
from kipy.proto.board import board_types_pb2


class AdapterGraphicsTests(unittest.TestCase):
    def setUp(self):
        set_language('tr')
        self.board = SimpleNamespace(document=KIID(value='synthetic-graphics-board'),
                                     events=[], get_copper_layer_count=lambda: 2)
        self.template = synthetic_footprint('R1', True)

    def footprint(self, reference, identity, *, pads=True, no_connect=False):
        # Use synthetic KiCad fields, drawings and package metadata.
        fp = clone(self.template)
        fp.proto.id.value = str(uuid.uuid5(uuid.NAMESPACE_URL, identity))
        fp.reference_field.text.value = reference
        if not pads:
            fp.definition.items = [item for item in fp.definition.items
                                   if not isinstance(item, Pad)]
        elif no_connect:
            items = list(fp.definition.items)
            for item in items:
                if isinstance(item, Pad) and item.number:
                    item.proto.symbol_pin.no_connect = True
                    item.proto.net.name = f'unconnected-({reference}-Pad{item.number})'
            fp.definition.items = items
        return fp

    def group(self, name, identity, members):
        proto = board_types_pb2.Group()
        proto.id.value = str(uuid.uuid5(uuid.NAMESPACE_URL, identity))
        proto.name = name
        for item in members:
            proto.items.add().value = item.id.value
        return Group(proto)

    def snapshot(self, footprints, *, selected=(), groups=()):
        # FakeBoard normally keys by reference, which would erase duplicates
        # before the adapter can see them. Return the real wrappers directly.
        self.board.get_footprints = Mock(return_value=footprints)
        self.board.get_selection = Mock(return_value=list(selected))
        self.board.get_groups = Mock(return_value=list(groups))
        return KiCadAdapter(SimpleNamespace(get_board=lambda: self.board)).snapshot()

    def test_repeated_logo_references_do_not_block_real_components(self):
        component = self.footprint('R1', 'component')
        logos = [self.footprint('G***', f'logo-{i}', pads=False)
                 for i in range(3)]
        result = self.snapshot([logos[0], component, *logos[1:]])
        self.assertEqual(set(result.components), {'R1'})
        self.assertEqual(set(result.objects), {'R1'})
        self.assertEqual(result.components['R1'], describe(component))

    def test_repeated_empty_graphics_references_are_ignored(self):
        component = self.footprint('U1', 'component')
        graphics = [self.footprint('', f'graphic-{i}', pads=False)
                    for i in range(2)]
        result = self.snapshot([*graphics, component])
        self.assertEqual(set(result.components), {'U1'})
        self.assertNotIn('', result.objects)

    def test_graphics_only_board_produces_an_empty_component_model(self):
        logos = [self.footprint('G***', f'logo-{i}', pads=False)
                 for i in range(2)]
        result = self.snapshot(logos, selected=logos)
        self.assertEqual(result.components, {})
        self.assertEqual(result.objects, {})
        self.assertEqual(result.selected, ())

    def test_direct_and_nested_group_selection_excludes_graphics_ids(self):
        first = self.footprint('R1', 'first')
        second = self.footprint('R2', 'second')
        logos = [self.footprint('G***', f'logo-{i}', pads=False)
                 for i in range(2)]
        nested = self.group('Nested', 'nested', [second, logos[1]])
        mixed = self.group('Mixed', 'mixed', [first, logos[0], nested])
        graphics_only = self.group('Graphics', 'graphics-only', logos)
        result = self.snapshot([first, *logos, second],
                               selected=[logos[0], mixed, graphics_only],
                               groups=[mixed, nested, graphics_only])
        self.assertEqual(result.selected, ('R1', 'R2'))
        self.assertEqual(result.groups['Mixed'], {'R1', 'R2'})
        self.assertEqual(result.groups['Nested'], {'R2'})
        self.assertEqual(result.groups['Graphics'], set())

    def test_snapshot_never_changes_original_graphics_components_or_groups(self):
        component = self.footprint('R1', 'component')
        logos = [self.footprint('G***', f'logo-{i}', pads=False)
                 for i in range(2)]
        group = self.group('Mixed', 'mixed', [component, *logos])
        items = [component, *logos, group]
        before = [item.proto.SerializeToString() for item in items]
        self.snapshot([component, *logos], selected=items, groups=[group])
        self.assertEqual([item.proto.SerializeToString() for item in items], before)
        self.assertEqual(self.board.events, [])

    def test_real_pad_bearing_duplicates_still_fail_including_logo_like_names(self):
        for reference in ('R1', 'G***'):
            with self.subTest(reference=reference):
                parts = [self.footprint(reference, f'{reference}-{i}')
                         for i in range(2)]
                self.assertTrue(all(fp.definition.pads for fp in parts))
                with self.assertRaisesRegex(LayoutError, 'yinelenen referanslar'):
                    self.snapshot(parts)

    def test_unique_pad_bearing_and_no_connect_footprints_are_retained(self):
        normal = self.footprint('R1', 'normal')
        open_pins = self.footprint('U1', 'open-pins', no_connect=True)
        logo_like = self.footprint('G***', 'real-pad-bearing-logo-like-name')
        graphics = self.footprint('G***', 'graphic-with-same-name', pads=False)
        parts = [normal, open_pins, logo_like, graphics]
        before = [fp.proto.SerializeToString() for fp in parts]
        result = self.snapshot(parts, selected=parts)
        self.assertEqual(set(result.components), {'R1', 'U1', 'G***'})
        self.assertEqual(set(result.selected), {'R1', 'U1', 'G***'})
        self.assertEqual(result.components['R1'].pins, describe(normal).pins)
        self.assertTrue(result.components['U1'].pins)
        self.assertTrue(all(net == '' for _, net in result.components['U1'].pins))
        self.assertIs(result.objects['G***'], logo_like)
        self.assertEqual([fp.proto.SerializeToString() for fp in parts], before)

    def test_unnumbered_mechanical_pads_are_not_classified_as_graphics(self):
        mechanical = self.footprint('H1', 'mechanical')
        items = list(mechanical.definition.items)
        for item in items:
            if isinstance(item, Pad):
                item.number = ''
                item.proto.net.Clear()
        mechanical.definition.items = items
        before = mechanical.proto.SerializeToString()
        result = self.snapshot([mechanical], selected=[mechanical])
        self.assertEqual(set(result.components), {'H1'})
        self.assertEqual(result.components['H1'].pins, ())
        self.assertEqual(result.selected, ('H1',))
        self.assertEqual(mechanical.proto.SerializeToString(), before)


if __name__ == '__main__':
    unittest.main()
